# CLAUDE.md - Backend

## Module Structure

```
app/
├── main.py              # FastAPI app assembly, CORS, router mounting (无额外前缀)
├── api/v1/              # Route handlers (thin layer, delegates to services)
│   ├── customer.py      # /api/v1/customers CRUD + follow-ups
│   ├── product.py       # /api/v1/products CRUD + categories
│   ├── quoting.py       # /api/v1/quotes CRUD + workflow (submit/approve/reject/send/accept/decline)
│   ├── order.py         # /api/v1/orders CRUD + workflow (confirm→approve→process→ship→deliver→complete)
│   ├── finance.py       # /api/v1/finance receivables + collections
│   ├── risk.py          # /api/v1/risk health scores + alerts
│   └── analytics.py     # /api/v1/analytics sales/customer/product metrics + reports
├── api/routes.py        # Protected RBAC test routes (/api/v1/me, /api/v1/admin/dashboard)
├── services/            # Business logic (class-based, takes AsyncSession)
│   ├── customer_service.py
│   ├── product_service.py
│   ├── quote_service.py
│   ├── order_service.py
│   ├── finance/              # receivable_service.py, collection_service.py
│   ├── risk/                 # alert_service.py, health_score_service.py
│   └── analytics/            # sales_funnel.py, customer_analytics.py, product_analytics.py, reports.py
├── models/              # SQLAlchemy ORM, each in subdirectory with models.py + __init__.py
│   ├── customer/        # Customer (status: potential/following/quoted/negotiating/signed/lost), FollowUpRecord
│   ├── product/         # Product, ProductCategory (materialized path), ProductVersion
│   ├── quoting/         # Quote, QuoteItem, QuoteTemplate, QuoteApproval (QuoteStatus: 9 states)
│   ├── order/           # Order, OrderItem, Payment (OrderStatus enum)
│   ├── finance/         # ReceivableAging, CollectionTask, CollectionReminder
│   └── risk/            # CustomerHealthScore, RiskAlert, RiskRule
├── auth/
│   ├── models.py        # User (Pydantic model, NOT ORM), UserRole enum, Permission
│   ├── service.py       # SMS code gen/verify, JWT create/decode, in-memory user store
│   ├── dependencies.py  # get_current_user → dict, require_role, require_permissions
│   └── routes.py        # /api/v1/auth/login/sms/send, verify, refresh
├── core/
│   ├── config.py        # Settings from .env (DATABASE_URL, REDIS_URL, JWT_SECRET, SKIP_AUTH)
│   ├── database.py      # async engine (asyncpg), AsyncSessionLocal, get_db(), init_db()
│   ├── security.py      # phone/password validation, audit logging (NOT JWT — JWT is in auth/service.py)
│   └── logging_config.py # rotating file handlers (api.log, error.log, database.log)
└── middleware/
    └── logging.py       # Request/response logging with sensitive data redaction
```

## Router Prefix Convention

每个 router 自带完整前缀 `/api/v1/xxx`，`main.py` 中 `app.include_router(router)` 不再加前缀。

## Service Layer Pattern

所有 service 都是 class，构造函数接收 `AsyncSession`：
```python
class CustomerService:
    def __init__(self, db: AsyncSession):
        self.db = db
```

Route handler 中通过 `Depends(get_db)` 注入 session，然后实例化 service。

## Auth User Dict

`get_current_user` 返回 `dict`，不是 ORM model：
```python
{
    "sub": "user-id",        # 用户 ID
    "phone": "13800138000",
    "role": "admin",         # admin / sales_manager / sales_rep
    "team_id": "team-001",
    "permissions": ["*"],    # 权限列表，"*" 表示全部
    "name": "用户名"
}
```

权限检查用 `require_permissions(["finance_view", "admin"])` 或 `require_role([UserRole.ADMIN])`，不要在 route handler 里手动检查。

## Model Relationships

- Customer → FollowUpRecord (one-to-many)
- Customer → Quote (one-to-many, via customer_id)
- Quote → QuoteItem (one-to-many, cascade delete)
- Quote → QuoteApproval (one-to-many)
- Order → OrderItem (one-to-many, cascade delete)
- Order → Payment (one-to-many)
- Product → ProductCategory (many-to-one)
- Customer → CustomerHealthScore (one-to-many)
- Customer → RiskAlert (one-to-many)

## Remaining Issues

- **Alembic migrations** — `alembic/versions/` 为空，schema 靠 `Base.metadata.create_all()` 创建
- **测试数据库** — tests 和 dev 共用 `crm_dev`，应分离
- **Auth in-memory store** — SMS codes、users、tokens 存内存，重启丢失（dev 可接受）
- **Redis** — 已配置但未实际使用（auth 和 cache 都未接入）

## Database

- 连接: `postgresql+asyncpg://crm_user:crm_password@localhost:5432/crm_dev`
- Seed scripts: `scripts/seed_enhanced.py`（最全）, `scripts/seed_complete.py`（幂等）
- 建表: `scripts/create_tables.py`（async）, `scripts/create_tables_sync.py`（sync, 用于权限问题）
- 诊断: `scripts/diagnose_system.py`

## Testing

- pytest + pytest-asyncio, `asyncio_mode = auto`
- conftest.py 提供 `db_session`, `client`, `auth_headers` fixtures
- Coverage: `--cov=app --cov-report=term-missing`

## Auth Flow

1. POST `/api/v1/auth/login/sms/send` → 生成 6 位验证码（dev 模式固定 `123456`）
2. POST `/api/v1/auth/login/sms/verify` → 验证码正确则返回 JWT access_token + refresh_token
3. 请求头 `Authorization: Bearer <token>` → `get_current_user` 解码 JWT 返回 dict
4. `SKIP_AUTH=true` 环境变量可跳过所有认证，返回 admin 模拟用户
