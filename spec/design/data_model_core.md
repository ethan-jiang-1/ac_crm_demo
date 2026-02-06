---
id: DM-ENTITY-001
sn: CORE
source_us: US-CUST-001
related_us: US-PROD-001, US-QUOT-001, US-SALE-001, US-FIN-001
---

# 数据模型设计 (Data Model Design)

> 📝 **文档状态**: INITIAL_DRAFT  
> **主 Artifact**: DM-ENTITY-001

---

## DM-ENTITY-001: 核心实体关系

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    User     │────<│   Customer  │────<│Opportunity  │
│   (用户)     │     │   (客户)     │     │  (商机)      │
└─────────────┘     └─────────────┘     └──────┬──────┘
                                                │
                       ┌────────────────────────┘
                       ▼
              ┌─────────────────┐
              │   Quotation     │
              │   (报价单)       │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │    Contract     │
              │   (合同/订单)    │
              └────────┬────────┘
                       │
         ┌─────────────┼─────────────┐
         ▼             ▼             ▼
   ┌──────────┐ ┌──────────┐ ┌──────────┐
   │Receivable│ │ Payment  │ │  Product │
   │ (应收)    │ │ (回款)   │ │ (产品)   │
   └──────────┘ └──────────┘ └──────────┘
```

---

## DM-TABLE-001: 用户表 (users)

```python
class User(Base):
    __tablename__ = "users"
    
    id: UUID (PK)
    phone: str (unique, index)
    email: str (unique, nullable)
    password_hash: str
    name: str
    avatar: str (nullable)
    
    # 角色权限
    role: Enum [sales, supervisor, finance, admin, executive]
    department_id: UUID (FK)
    
    # 微信集成
    wechat_openid: str (nullable)
    
    # 状态
    status: Enum [active, inactive, suspended]
    last_login_at: datetime
    
    # 审计
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-002: 客户表 (customers)

```python
class Customer(Base):
    __tablename__ = "customers"
    
    id: UUID (PK)
    name: str (index)
    industry: str (行业)
    scale: Enum [small, medium, large] (规模)
    
    # 联系人
    contact_name: str
    contact_phone: str
    contact_email: str
    
    # 地址
    province: str
    city: str
    address: str
    
    # 归属
    owner_id: UUID (FK -> users, 归属销售)
    
    # AI评分
    score: int (0-100, 客户价值分)
    score_factors: JSON (评分因子)
    
    # 标签分级
    level: Enum [S, A, B, C]
    tags: JSON
    
    # 状态
    status: Enum [prospect, active, inactive, churned]
    
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-003: 商机表 (opportunities)

```python
class Opportunity(Base):
    __tablename__ = "opportunities"
    
    id: UUID (PK)
    customer_id: UUID (FK)
    owner_id: UUID (FK -> users)
    
    # 商机信息
    name: str (商机名称)
    amount: Decimal (预计金额)
    expected_close_date: date
    
    # 销售阶段
    stage: Enum [
        lead,              # 线索
        qualification,     # 需求确认
        proposal,          # 方案
        quotation,         # 报价
        negotiation,       # 商务谈判
        closed_won,        # 签约
        closed_lost,       # 丢单
        delivered          # 交付
    ]
    
    # 丢单原因
    lost_reason: str (nullable)
    
    # AI预测
    win_probability: int (0-100, 赢单概率)
    
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-004: 产品表 (products)

```python
class Product(Base):
    __tablename__ = "products"
    
    id: UUID (PK)
    code: str (unique, 产品编码)
    name: str
    category_id: UUID (FK)
    
    # 产品类型
    type: Enum [software, hardware, service, custom]
    
    # 基础价格
    base_price: Decimal
    unit: str (计量单位)
    
    # 收费模型支持
    billing_modes: JSON [
        "onetime",      # 一次性
        "subscription", # 订阅
        "usage"         # 用量
    ]
    
    # 版本管理
    version: str
    specs: JSON (规格参数)
    
    # 状态
    status: Enum [active, inactive, discontinued]
    
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-005: 报价表 (quotations)

```python
class Quotation(Base):
    __tablename__ = "quotations"
    
    id: UUID (PK)
    quotation_no: str (unique, 报价单号)
    customer_id: UUID (FK)
    opportunity_id: UUID (FK, nullable)
    owner_id: UUID (FK -> users)
    
    # 报价明细
    items: JSON [{
        product_id: UUID,
        quantity: int,
        unit_price: Decimal,
        billing_mode: str,
        discount: Decimal,
        amount: Decimal
    }]
    
    # 金额汇总
    subtotal: Decimal
    discount_amount: Decimal
    tax_amount: Decimal
    total_amount: Decimal
    
    # 有效期
    valid_until: date
    
    # 审批状态
    status: Enum [draft, pending, approved, rejected, expired]
    approved_by: UUID (FK, nullable)
    approved_at: datetime (nullable)
    
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-006: 合同/订单表 (contracts)

```python
class Contract(Base):
    __tablename__ = "contracts"
    
    id: UUID (PK)
    contract_no: str (unique, 合同编号)
    customer_id: UUID (FK)
    quotation_id: UUID (FK, nullable)
    
    # 金额
    total_amount: Decimal
    paid_amount: Decimal (已付)
    remaining_amount: Decimal (剩余)
    
    # 付款条款
    payment_terms: JSON [{
        phase: str,
        percentage: int,
        due_date: date,
        amount: Decimal,
        status: Enum [pending, paid, overdue]
    }]
    
    # 账期
    credit_days: int
    
    # 状态
    status: Enum [draft, signed, executing, completed, terminated]
    signed_date: date
    
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-007: 应收账款表 (receivables)

```python
class Receivable(Base):
    __tablename__ = "receivables"
    
    id: UUID (PK)
    contract_id: UUID (FK)
    customer_id: UUID (FK)
    
    # 应收信息
    phase: str (期次)
    amount: Decimal
    due_date: date (到期日)
    
    # 回款状态
    paid_amount: Decimal
    status: Enum [pending, partial, paid, overdue]
    
    # 逾期
    overdue_days: int (nullable)
    risk_level: Enum [low, medium, high]
    
    # 催收
    reminder_count: int
    last_reminder_at: datetime
    
    created_at: datetime
    updated_at: datetime
```

---

## DM-TABLE-008: 跟进记录表 (activities)

```python
class Activity(Base):
    __tablename__ = "activities"
    
    id: UUID (PK)
    customer_id: UUID (FK)
    opportunity_id: UUID (FK, nullable)
    owner_id: UUID (FK -> users)
    
    # 活动信息
    type: Enum [call, visit, email, wechat, meeting, note]
    subject: str
    content: text
    
    # 时间
    activity_at: datetime (实际发生时间)
    duration: int (分钟, nullable)
    
    # 外勤
    location: str (nullable, GPS地址)
    has_photo: bool
    photos: JSON (照片URL列表)
    
    # 下次跟进
    next_follow_up_at: datetime (nullable)
    next_follow_up_topic: str (nullable)
    
    created_at: datetime
```

---

## DM-INDEX-001: 关键索引策略

| 表名 | 索引字段 | 类型 | 说明 |
|------|---------|------|------|
| users | phone | unique | 登录 |
| customers | owner_id | index | 销售查询 |
| customers | score | index | AI排序 |
| opportunities | customer_id | index | 客户关联 |
| opportunities | owner_id + stage | composite | 漏斗查询 |
| opportunities | expected_close_date | index | 预测分析 |
| receivables | due_date | index | 到期提醒 |
| receivables | status + overdue_days | composite | 风控查询 |
| activities | customer_id + activity_at | composite | 时间轴查询 |

---

*最后更新: 2026-02-05 01:25:00*
