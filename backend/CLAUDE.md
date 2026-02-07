# CLAUDE.md - Backend

## Module Structure

```
app/
├── main.py              # FastAPI app assembly, CORS, router mounting, init_db()
├── api/v1/              # Route handlers (thin layer, delegates to services)
│   ├── customer.py      # /customers CRUD + follow-ups
│   ├── product.py       # /products CRUD + categories
│   ├── quoting.py       # /quotes CRUD + workflow (submit/approve/reject/send/accept/decline)
│   ├── order.py         # /orders CRUD + workflow (confirm→approve→process→ship→deliver→complete)
│   ├── finance.py       # /finance receivables + collections  ⚠️ User model bug
│   ├── risk.py          # /risk health scores + alerts  ⚠️ User model bug
│   └── analytics.py     # /analytics sales/customer/product metrics + reports
├── api/routes.py        # Protected RBAC test routes (/me, /admin/dashboard)
├── services/            # Business logic (class-based, takes AsyncSession)
│   ├── customer_service.py   # ⚠️ missing timezone import
│   ├── product_service.py
│   ├── quote_service.py
│   ├── order_service.py
│   ├── finance/              # receivable_service.py, collection_service.py
│   ├── risk/                 # alert_service.py, health_score_service.py
│   └── analytics/            # sales_funnel.py, customer_analytics.py, product_analytics.py, reports.py ⚠️ missing select import
├── models/              # SQLAlchemy ORM, each in subdirectory with models.py + __init__.py
│   ├── customer/        # Customer, FollowUpRecord
│   ├── product/         # Product, ProductCategory, ProductVersion
│   ├── quoting/         # Quote, QuoteItem, QuoteTemplate, QuoteApproval (QuoteStatus enum)
│   ├── order/           # Order, OrderItem, Payment (OrderStatus enum)
│   ├── finance/         # ReceivableAging, CollectionTask, CollectionReminder
│   └── risk/            # CustomerHealthScore, RiskAlert, RiskRule
├── auth/
│   ├── models.py        # User (Pydantic model, NOT ORM), UserRole enum, Permission
│   ├── service.py       # SMS code gen/verify, JWT create/decode, user lookup
│   ├── dependencies.py  # get_current_user, require_role, require_permissions (FastAPI Depends)
│   └── routes.py        # /auth/login/sms/send, /auth/login/sms/verify, /auth/refresh
├── core/
│   ├── config.py        # Settings from .env (DATABASE_URL, REDIS_URL, JWT_SECRET, SKIP_AUTH)
│   ├── database.py      # async engine, AsyncSessionLocal, get_db(), init_db()
│   ├── security.py      # password hashing, JWT utilities
│   └── logging_config.py # structlog setup
└── middleware/
    └── logging.py       # Request/response logging with sensitive data redaction
```

## Service Layer Pattern

所有 service 都是 class，构造函数接收 `AsyncSession`：
```python
class CustomerService:
    def __init__(self, db: AsyncSession):
        self.db = db
```

Route handler 中通过 `Depends(get_db)` 注入 session，然后实例化 service。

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

## Known Bugs (需修复)

### 1. Finance/Risk User model mismatch
`api/v1/finance.py` 和 `api/v1/risk.py` 中：
```python
from app.auth.models import User  # 这是 Pydantic model
current_user.has_permission()     # 不存在
current_user.is_admin             # 不存在
```
`auth/models.py` 的 User 是 Pydantic BaseModel，没有这些方法。需要改为用 `dependencies.py` 中的 `require_permissions` 或 `require_role`。

### 2. customer_service.py missing import
Line ~229 用了 `datetime.now(timezone.utc)` 但没有 `from datetime import timezone`。

### 3. reports.py missing import
`analytics/reports.py` 用了 `select()` 但没有从 sqlalchemy import。

### 4. Customer status enum mismatch
Backend model 定义 status 包含 `lead`，但 frontend 期望 `potential`。需要统一。

## Database

- 连接: `postgresql+asyncpg://crm_user:crm_password@localhost:5432/crm_dev`
- Alembic 已配置但 `versions/` 为空，当前靠 `init_db()` → `Base.metadata.create_all()`
- Seed scripts: `scripts/seed_enhanced.py`（最全）, `scripts/seed_complete.py`（幂等）

## Testing

- pytest + pytest-asyncio, `asyncio_mode = auto`
- conftest.py 提供 `db_session`, `client`, `auth_headers` fixtures
- 测试数据库和开发数据库相同（`crm_dev`）⚠️ 应分离
- Coverage: `--cov=app --cov-report=term-missing`

## Auth Flow

1. POST `/auth/login/sms/send` → 生成 6 位验证码（dev 模式固定 `123456`）
2. POST `/auth/login/sms/verify` → 验证码正确则返回 JWT access_token + refresh_token
3. 请求头 `Authorization: Bearer <token>` → `get_current_user` 解码 JWT
4. `SKIP_AUTH=true` 环境变量可跳过所有认证（dev 用）
