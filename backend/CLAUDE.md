# CLAUDE.md - Backend

## Module Structure

```
app/
├── main.py              # FastAPI app assembly, CORS, 12 routers mounted (无额外前缀)
├── api/v1/              # Route handlers (thin layer, delegates to services)
│   ├── customer.py      # /api/v1/customers CRUD + follow-ups
│   ├── product.py       # /api/v1/products CRUD + categories
│   ├── quoting.py       # /api/v1/quotes CRUD + workflow (submit/approve/reject/send/accept/decline) + PDF + share + versioning
│   ├── order.py         # /api/v1/orders CRUD + workflow (confirm→approve→process→ship→deliver→complete) + payments
│   ├── finance.py       # /api/v1/finance receivables + collections + aging + dashboard
│   ├── risk.py          # /api/v1/risk health scores + alerts + rules + detection
│   ├── analytics.py     # /api/v1/analytics sales/customer/product metrics + reports + executive insights
│   ├── opportunity.py   # /api/v1/opportunities CRUD + stage advance + mark lost
│   └── funnel.py        # /api/v1/funnel overview + predictions + reminders
├── api/routes.py        # Protected RBAC test routes (/api/v1/me, /api/v1/admin/dashboard)
├── services/            # Business logic (class-based, takes AsyncSession)
│   ├── customer_service.py
│   ├── product_service.py
│   ├── quote_service.py
│   ├── order_service.py
│   ├── opportunity_service.py
│   ├── funnel_service.py
│   ├── pricing_engine.py
│   ├── quote_pdf_service.py
│   ├── finance/              # receivable_service.py, collection_service.py
│   ├── risk/                 # alert_service.py, health_score_service.py
│   └── analytics/            # sales_funnel.py, customer_analytics.py, product_analytics.py, executive_insights.py, reports.py
├── models/              # SQLAlchemy ORM, each in subdirectory with models.py + __init__.py
│   ├── customer/        # Customer (status: potential/following/quoted/negotiating/signed/lost), FollowUpRecord
│   ├── product/         # Product, ProductCategory (materialized path), ProductVersion
│   ├── quoting/         # Quote, QuoteItem, QuoteTemplate, QuoteApproval (QuoteStatus: 9 states)
│   ├── order/           # Order, OrderItem, Payment (OrderStatus enum)
│   ├── finance/         # ReceivableAging, CollectionTask, CollectionReminder
│   ├── risk/            # CustomerHealthScore, RiskAlert, RiskRule
│   └── opportunity.py   # Opportunity (stage: lead→needs_confirmation→proposal→quote→negotiation→won/lost)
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
├── middleware/
│   └── logging.py       # Request/response logging with sensitive data redaction, X-Request-ID tracking
└── integration/
    └── routes.py        # Integration endpoints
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
- Customer → Order (one-to-many, via customer_id)
- Customer → CustomerHealthScore (one-to-many)
- Customer → RiskAlert (one-to-many)
- Customer → Opportunity (one-to-many, via customer_id)
- Quote → QuoteItem (one-to-many, cascade delete)
- Quote → QuoteApproval (one-to-many)
- Quote → Order (one-to-one, via quote_id)
- Quote → Quote (self-ref, parent_quote_id for versioning)
- Order → OrderItem (one-to-many, cascade delete)
- Order → Payment (one-to-many)
- Order → ReceivableAging (one-to-many)
- Order → CollectionTask (one-to-many)
- Product → ProductCategory (many-to-one)
- Product → ProductVersion (one-to-many)
- CollectionTask → CollectionReminder (one-to-many)

## Logging & Observability

- `logs/api.log` — 全部 API 请求/响应，含 X-Request-ID、IP、延迟
- `logs/error.log` — 仅 ERROR 级别（后端异常 + 前端上报的 error 级别日志）
- `logs/database.log` — 数据库操作日志
- `logs/frontend.log` — 前端 warn/error 上报日志（`/api/v1/logs/frontend`）
- **X-Request-ID 贯穿前后端**：前端 axios interceptor 生成 → 请求头传递 → 后端 middleware 记录。同一 ID 可跨前后端关联同一请求

## Remaining Issues

- **测试数据库** — tests 和 dev 共用 `crm_dev`，应分离
- **Auth in-memory store** — SMS codes、users、tokens 存内存，重启丢失（dev 可接受）
- **Redis** — 已配置但未实际使用（auth 和 cache 都未接入）

## Database

- 连接: `postgresql+asyncpg://crm_user:crm_password@localhost:5432/crm_dev`
- Schema 管理: `alembic upgrade head`（Alembic migration，当前 head = `002`）
- Seed scripts: `scripts/seed_data.py seed|clean|reset`（主力），`scripts/seed_enhanced.py`（最全），`scripts/seed_complete.py`（幂等）
- 诊断: `scripts/diagnose_system.py`
- ⚠️ `scripts/create_tables.py` / `create_tables_sync.py` 已废弃，仅保留兼容

## Testing

- pytest + pytest-asyncio, `asyncio_mode = auto`
- conftest.py 提供 `db_session`, `client`, `auth_headers` fixtures
- Coverage: `--cov=app --cov-report=term-missing`

## Auth Flow

1. POST `/api/v1/auth/login/sms/send` → 生成 6 位验证码（dev 模式固定 `123456`）
2. POST `/api/v1/auth/login/sms/verify` → 验证码正确则返回 JWT access_token + refresh_token
3. 请求头 `Authorization: Bearer <token>` → `get_current_user` 解码 JWT 返回 dict
4. `SKIP_AUTH=true` 环境变量可跳过所有认证，返回 admin 模拟用户

## Data Model (19 tables, Alembic head = 002)

> ORM 源码在 `app/models/{module}/models.py`，此处为快速参考。
> 每次新增 migration 时同步更新本节。

### Customer 模块

**customers** — 客户主表
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| name | String(100) | NOT NULL | 客户名称 |
| contact_name | String(50) | | 联系人 |
| phone | String(20) | idx | 电话 |
| email | String(100) | | 邮箱 |
| industry | String(50) | | 行业 |
| scale | String(20) | | 规模 |
| annual_revenue | String(20) | | 年营收 |
| region | String(50) | | 地区 |
| address | Text | | 详细地址 |
| status | String(20) | idx, default="potential" | potential/following/quoted/negotiating/signed/lost |
| source | String(50) | | 客户来源 |
| score | Float | default=0 | 综合评分 0-100 |
| tier | String(5) | idx, default="C" | S/A/B/C |
| rfm_recency | Float | default=0 | RFM 最近交易 |
| rfm_frequency | Float | default=0 | RFM 交易频率 |
| rfm_monetary | Float | default=0 | RFM 交易金额 |
| tags | Text | | 标签 JSON |
| owner_id | String(36) | idx | 负责销售 |
| team_id | String(36) | idx | 所属团队 |
| created_at | DateTime | | |
| updated_at | DateTime | | |
| last_contact_at | DateTime | | 最后联系时间 |

关系: → FollowUpRecord (1:N cascade), → Quote (1:N), → Order (1:N)

**follow_up_records** — 跟进记录
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| follow_up_type | String(20) | | phone/visit/email/wechat |
| content | Text | | 跟进内容 |
| next_follow_up_at | DateTime | | 下次跟进时间 |
| next_follow_up_type | String(20) | | 下次跟进方式 |
| sales_id | String(36) | | 跟进销售 |
| created_at | DateTime | | |

### Product 模块

**product_categories** — 产品分类 (物化路径树)
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| name | String(100) | NOT NULL | 分类名称 |
| code | String(50) | UNIQUE, NOT NULL | 分类编码 |
| path | String(500) | NOT NULL, idx | 物化路径 e.g. "/SOFTWARE/CRM/" |
| level | Integer | idx, default=0 | 层级深度 |
| parent_id | String(36) | FK→self | 父分类 |
| sort_order | Integer | default=0 | 排序 |
| icon | String(200) | | 图标 URL |
| description | Text | | |
| is_active | Boolean | default=True | |
| created_at | DateTime | | |
| updated_at | DateTime | | |

**products** — 产品
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| name | String(200) | NOT NULL | 产品名称 |
| code | String(50) | UNIQUE | 产品编码 |
| description | Text | | |
| short_description | String(500) | | |
| category_id | String(36) | FK→product_categories, idx | |
| product_type | String(50) | idx | software/hardware/service/custom |
| pricing_model | String(20) | default="one_time" | one_time/subscription/usage_based |
| base_price | Float | default=0 | 基础价格 |
| currency | String(3) | default="CNY" | |
| attributes | Text | | 产品属性 JSON |
| version | String(20) | default="1.0.0" | |
| status | String(20) | idx, default="draft" | active/inactive/draft |
| is_featured | Boolean | default=False | |
| display_order | Integer | default=0 | |
| image_url | String(500) | | |
| documentation_url | String(500) | | |
| created_by | String(36) | | |
| updated_by | String(36) | | |
| created_at | DateTime | | |
| updated_at | DateTime | | |

关系: → ProductVersion (1:N cascade)

**product_versions** — 产品版本
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| product_id | String(36) | FK→products, NOT NULL | |
| version | String(20) | NOT NULL | 版本号 |
| change_log | Text | | 变更说明 |
| snapshot | Text | | 产品快照 JSON |
| is_current | Boolean | default=False | |
| created_by | String(36) | | |
| created_at | DateTime | | |

### Quoting 模块

**quote_templates** — 报价模板
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| name | String(100) | NOT NULL | 模板名称 |
| code | String(50) | UNIQUE | 模板编码 |
| description | Text | | |
| title_template | String(200) | | 标题模板 |
| description_template | Text | | 描述模板 |
| terms_template | Text | | 条款模板 |
| default_valid_days | Integer | default=30 | |
| default_tax_rate | Float | default=6.0 | |
| items_template | JSON | | 模板项目 |
| is_active | Boolean | idx, default=True | |
| category | String(50) | idx | 模板分类 |
| created_at | DateTime | | |
| updated_at | DateTime | | |
| created_by | String(36) | | |

**quotes** — 报价单
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| quote_number | String(50) | UNIQUE, NOT NULL, idx | 报价单编号 |
| version | Integer | default=1 | 版本号 |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| customer_name | String(100) | | 快照 |
| customer_contact | String(50) | | 快照 |
| customer_phone | String(20) | | 快照 |
| customer_email | String(100) | | 快照 |
| sales_id | String(36) | idx | 负责销售 |
| sales_name | String(50) | | 快照 |
| template_id | String(36) | FK→quote_templates | |
| title | String(200) | | 报价标题 |
| description | Text | | |
| terms | Text | | 商务条款 |
| valid_until | DateTime | idx | 有效期 |
| subtotal | Float | default=0 | 小计 |
| discount_amount | Float | default=0 | 折扣 |
| tax_rate | Float | default=0 | 税率% |
| tax_amount | Float | default=0 | 税费 |
| total_amount | Float | default=0 | 总计 |
| currency | String(3) | default="CNY" | |
| status | String(20) | idx, default="draft" | draft/pending/approved/rejected/sent/accepted/declined/expired/converted |
| requires_approval | Boolean | default=False | |
| approved_by | String(36) | | |
| approved_at | DateTime | | |
| approval_notes | Text | | |
| customer_response_at | DateTime | | |
| customer_notes | Text | | |
| order_id | String(36) | | 转订单后的订单 ID |
| converted_at | DateTime | | |
| share_token | String(64) | UNIQUE, idx | 分享链接 token (migration 002) |
| parent_quote_id | String(36) | FK→quotes | 父版本报价 (migration 002) |
| created_at | DateTime | | |
| updated_at | DateTime | | |
| created_by | String(36) | | |
| updated_by | String(36) | | |

关系: → QuoteItem (1:N cascade), → QuoteApproval (1:N cascade)

**quote_items** — 报价行项
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| quote_id | String(36) | FK→quotes, NOT NULL, idx | |
| product_id | String(36) | FK→products | |
| item_type | String(20) | default="product" | product/service/custom/discount/tax |
| name | String(200) | NOT NULL | |
| description | Text | | |
| quantity | Float | default=1 | |
| unit | String(20) | default="个" | |
| unit_price | Float | default=0 | |
| discount_percent | Float | default=0 | |
| discount_amount | Float | default=0 | |
| subtotal | Float | default=0 | |
| total | Float | default=0 | |
| sort_order | Integer | default=0 | |
| product_snapshot | JSON | | 产品快照 |
| created_at | DateTime | | |

**quote_approvals** — 报价审批
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| quote_id | String(36) | FK→quotes, NOT NULL, idx | |
| approver_id | String(36) | NOT NULL, idx | 审批人 |
| approver_name | String(50) | | |
| approver_role | String(50) | | |
| status | String(20) | idx, default="pending" | pending/approved/rejected |
| comments | Text | | 审批意见 |
| requested_at | DateTime | default=utcnow | |
| responded_at | DateTime | | |
| sequence | Integer | default=0 | 审批顺序 |

### Order 模块

**orders** — 订单
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| order_number | String(50) | UNIQUE, NOT NULL, idx | |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| customer_name | String(100) | | 快照 |
| customer_contact | String(50) | | 快照 |
| customer_phone | String(20) | | 快照 |
| customer_email | String(100) | | 快照 |
| sales_id | String(36) | idx | |
| sales_name | String(50) | | 快照 |
| quote_id | String(36) | FK→quotes | 来源报价 |
| title | String(200) | | |
| description | Text | | |
| terms | Text | | 交付条款 |
| delivery_address | Text | | |
| expected_delivery_date | DateTime | | |
| subtotal | Float | default=0 | |
| discount_amount | Float | default=0 | |
| tax_rate | Float | default=0 | |
| tax_amount | Float | default=0 | |
| shipping_amount | Float | default=0 | |
| total_amount | Float | default=0 | |
| currency | String(3) | default="CNY" | |
| payment_status | String(20) | idx, default="pending" | pending/partial/paid/overdue/refunded |
| paid_amount | Float | default=0 | |
| remaining_amount | Float | default=0 | |
| status | String(20) | idx, default="draft" | draft/pending/confirmed/processing/shipped/delivered/completed/cancelled/refunded |
| contract_number | String(50) | | |
| contract_signed_at | DateTime | | |
| contract_file_url | String(500) | | |
| shipped_at | DateTime | | |
| delivered_at | DateTime | | |
| tracking_number | String(100) | | |
| created_at | DateTime | idx | |
| updated_at | DateTime | | |
| created_by | String(36) | | |
| updated_by | String(36) | | |

关系: → OrderItem (1:N cascade), → Payment (1:N cascade)

**order_items** — 订单行项
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| order_id | String(36) | FK→orders, NOT NULL, idx | |
| product_id | String(36) | FK→products | |
| name | String(200) | NOT NULL | |
| description | Text | | |
| quantity | Float | default=1 | |
| unit | String(20) | default="个" | |
| unit_price | Float | default=0 | |
| discount_percent | Float | default=0 | |
| discount_amount | Float | default=0 | |
| subtotal | Float | default=0 | |
| total | Float | default=0 | |
| delivered_quantity | Float | default=0 | 已交付数量 |
| sort_order | Integer | default=0 | |
| product_snapshot | Text | | 产品快照 JSON |
| created_at | DateTime | | |

**payments** — 支付记录
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| order_id | String(36) | FK→orders, NOT NULL, idx | |
| payment_number | String(50) | UNIQUE | 支付单号 |
| amount | Float | default=0 | |
| method | String(20) | | bank_transfer/alipay/wechat_pay/cash/check/credit |
| status | String(20) | idx, default="pending" | pending/partial/paid/overdue/refunded |
| is_deposit | Boolean | default=False | 定金 |
| is_final | Boolean | default=False | 尾款 |
| scheduled_date | DateTime | idx | 计划支付日期 |
| paid_at | DateTime | | 实际支付时间 |
| transaction_id | String(100) | | 第三方流水号 |
| bank_account | String(100) | | |
| bank_name | String(100) | | |
| payer_name | String(100) | | |
| notes | Text | | |
| created_at | DateTime | | |
| created_by | String(36) | | |

### Finance 模块

**receivable_aging** — 应收账龄
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| order_id | String(36) | FK→orders, NOT NULL, idx | |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| current_amount | Float | default=0 | 当前金额 |
| days_1_30 | Float | default=0 | |
| days_31_60 | Float | default=0 | |
| days_61_90 | Float | default=0 | |
| days_91_180 | Float | default=0 | |
| days_over_180 | Float | default=0 | |
| total_outstanding | Float | default=0 | 总欠款 |
| due_date | DateTime | idx | 到期日 |
| days_overdue | Integer | default=0 | 逾期天数 |
| risk_level | String(20) | idx, default="low" | |
| calculated_at | DateTime | idx | |

**collection_tasks** — 催收任务
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| order_id | String(36) | FK→orders, NOT NULL, idx | |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| assigned_to | String(36) | NOT NULL, idx | 负责人 |
| escalated_to | String(36) | | 升级给主管 |
| amount_due | Float | default=0 | 应收 |
| amount_collected | Float | default=0 | 已收 |
| status | String(20) | idx, default="pending" | pending/in_progress/promised/disputed/refused/completed/escalated |
| priority | String(20) | idx, default="medium" | low/medium/high/critical |
| due_date | DateTime | idx | |
| promised_date | DateTime | | 承诺付款日 |
| completed_at | DateTime | | |
| next_follow_up_date | DateTime | idx | |
| follow_up_count | Integer | default=0 | |
| notes | Text | | |
| refusal_reason | Text | | |
| created_at | DateTime | | |
| updated_at | DateTime | | |
| created_by | String(36) | | |

**collection_reminders** — 催收提醒
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| task_id | String(36) | FK→collection_tasks, NOT NULL, idx | |
| user_id | String(36) | NOT NULL, idx | 接收人 |
| reminder_type | String(20) | | due_soon/overdue/escalation |
| days_until_due | Integer | | |
| message | Text | | |
| is_read | Boolean | default=False | |
| read_at | DateTime | | |
| created_at | DateTime | | |

复合索引: (user_id, is_read)

### Risk 模块

**customer_health_scores** — 客户健康度
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| overall_score | Integer | default=100 | 综合评分 |
| payment_score | Integer | default=100 | 付款健康度 |
| interaction_score | Integer | default=100 | 互动健康度 |
| growth_score | Integer | default=100 | 增长健康度 |
| satisfaction_score | Integer | default=100 | 满意度 |
| health_level | String(20) | idx, default="healthy" | healthy/attention/risk/high_risk |
| risk_factors | JSON | default=[] | |
| positive_factors | JSON | default=[] | |
| previous_score | Integer | | 上次评分 |
| score_change | Integer | default=0 | |
| calculated_at | DateTime | idx | |
| next_calculation | DateTime | | |

**risk_alerts** — 风险预警
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| customer_id | String(36) | FK→customers, NOT NULL, idx | |
| alert_type | String(50) | | 预警类型 |
| alert_level | String(20) | idx, default="low" | low/medium/high/critical |
| signal_type | String(50) | | 信号类型 |
| title | String(200) | | |
| description | Text | | |
| suggested_action | Text | | 建议操作 |
| status | String(20) | idx, default="active" | active/acknowledged/resolved/dismissed |
| assigned_to | String(36) | idx | |
| acknowledged_at | DateTime | | |
| resolved_at | DateTime | | |
| related_order_id | String(36) | | |
| related_payment_id | String(36) | | |
| created_at | DateTime | idx | |
| created_by | String(36) | | |

**risk_rules** — 风险规则
| 列 | 类型 | 约束 | 说明 |
|----|------|------|------|
| id | String(36) | PK | |
| name | String(100) | NOT NULL | 规则名称 |
| description | Text | | |
| rule_type | String(50) | idx | 规则类型 |
| conditions | JSON | | 触发条件 |
| alert_level | String(20) | default="low" | |
| alert_template | Text | | 预警模板 |
| auto_assign_to | String(36) | | 自动分配 |
| auto_action | String(50) | | 自动操作 |
| is_active | Boolean | idx, default=True | |
| priority | Integer | default=0 | |
| created_at | DateTime | | |
| updated_at | DateTime | | |
| created_by | String(36) | | |
