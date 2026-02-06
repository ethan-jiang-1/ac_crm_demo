---
id: CONTRACT-API-001
sn: API
source_us: US-AUTH-001
related_us: US-CUST-001, US-QUOT-001, US-SALE-001, US-FIN-001
---

# 接口契约设计 (Interface Contract Design)

> 📝 **文档状态**: INITIAL_DRAFT  
> **主 Artifact**: CONTRACT-API-001

---

## CONTRACT-API-001: 认证接口

### POST /api/v1/auth/login
**功能**: 账号密码登录

**Request**:
```json
{
  "phone": "13800138000",
  "password": "string",
  "captcha": "string"  // 防暴力破解
}
```

**Response (200)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIs...",
  "expires_in": 900,  // 15分钟
  "user": {
    "id": "uuid",
    "name": "张三",
    "role": "sales",
    "permissions": ["customer:read", "opportunity:write"]
  }
}
```

---

### POST /api/v1/auth/sms-login
**功能**: 短信验证码登录

**Request**:
```json
{
  "phone": "13800138000",
  "sms_code": "123456"
}
```

**Response**: 同上

---

## CONTRACT-API-002: 客户接口

### GET /api/v1/customers
**功能**: 客户列表查询

**Query Parameters**:
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码，默认1 |
| size | int | 每页数量，默认20 |
| keyword | string | 搜索关键词 |
| level | string | S/A/B/C 筛选 |
| owner_id | uuid | 归属销售筛选 |
| sort | string | 排序字段 |

**Response (200)**:
```json
{
  "total": 156,
  "items": [
    {
      "id": "uuid",
      "name": "某某科技公司",
      "level": "A",
      "score": 85,
      "contact_name": "李总",
      "contact_phone": "13800138000",
      "owner": {"id": "uuid", "name": "张三"},
      "last_activity_at": "2026-02-01T10:00:00Z",
      "status": "active"
    }
  ]
}
```

---

### GET /api/v1/customers/{id}
**功能**: 客户详情（360°视图）

**Response (200)**:
```json
{
  "id": "uuid",
  "name": "某某科技公司",
  "industry": "互联网",
  "scale": "medium",
  "contact": {
    "name": "李总",
    "phone": "13800138000",
    "email": "li@example.com"
  },
  "address": {
    "province": "广东省",
    "city": "深圳市",
    "detail": "南山区科技园"
  },
  "owner": {"id": "uuid", "name": "张三"},
  "level": "A",
  "score": 85,
  "score_factors": {
    "revenue_potential": 90,
    "cooperation_history": 80,
    "interaction_frequency": 85
  },
  "tags": ["重点客户", "软件采购"],
  "status": "active",
  "statistics": {
    "total_opportunities": 5,
    "total_contracts": 3,
    "total_amount": 1500000,
    "last_contact_days": 3
  },
  "recent_activities": [...],
  "active_opportunities": [...]
}
```

---

## CONTRACT-API-003: 商机接口

### GET /api/v1/opportunities/funnel
**功能**: 销售漏斗分析

**Response (200)**:
```json
{
  "stages": [
    {"stage": "lead", "count": 45, "amount": 2500000},
    {"stage": "qualification", "count": 28, "amount": 1800000},
    {"stage": "proposal", "count": 15, "amount": 1200000},
    {"stage": "quotation", "count": 10, "amount": 800000},
    {"stage": "negotiation", "count": 5, "amount": 500000},
    {"stage": "closed_won", "count": 8, "amount": 900000}
  ],
  "total_count": 111,
  "total_amount": 7700000,
  "conversion_rates": {
    "lead_to_qualification": 0.62,
    "qualification_to_proposal": 0.54,
    "proposal_to_quotation": 0.67,
    "quotation_to_negotiation": 0.50,
    "negotiation_to_closed": 0.60
  }
}
```

---

### GET /api/v1/opportunities/forecast
**功能**: AI业绩预测

**Response (200)**:
```json
{
  "current_month": {
    "target": 2000000,
    "forecast": 1850000,
    "confidence": 0.75,
    "gap": -150000
  },
  "next_month": {
    "forecast": 2200000,
    "confidence": 0.68
  },
  "factors": [
    {"name": "高概率商机", "impact": "+500000"},
    {"name": "历史转化率", "impact": "+200000"},
    {"name": "季节性因素", "impact": "-100000"}
  ]
}
```

---

## CONTRACT-API-004: 报价接口

### POST /api/v1/quotations
**功能**: 创建报价单

**Request**:
```json
{
  "customer_id": "uuid",
  "opportunity_id": "uuid",
  "items": [
    {
      "product_id": "uuid",
      "quantity": 10,
      "billing_mode": "subscription",
      "period_months": 12,
      "discount": 0.85
    }
  ],
  "valid_until": "2026-03-05"
}
```

**Response (201)**:
```json
{
  "id": "uuid",
  "quotation_no": "QT20260205001",
  "items": [...],
  "subtotal": 100000,
  "discount_amount": 15000,
  "tax_amount": 5100,
  "total_amount": 90100,
  "valid_until": "2026-03-05",
  "status": "draft",
  "pdf_url": "https://..."
}
```

---

## CONTRACT-API-005: 财务接口

### GET /api/v1/finance/receivables/dashboard
**功能**: 应收仪表盘

**Response (200)**:
```json
{
  "summary": {
    "total_receivable": 5000000,
    "total_paid": 3000000,
    "total_overdue": 800000,
    "overdue_rate": 0.16
  },
  "aging_analysis": {
    "current": 1500000,
    "1_30_days": 500000,
    "31_60_days": 300000,
    "61_90_days": 200000,
    "over_90_days": 300000
  },
  "top_overdue": [
    {"customer": "某某公司", "amount": 200000, "overdue_days": 45}
  ],
  "upcoming_due": [
    {"customer": "某某公司", "amount": 100000, "due_in_days": 3}
  ]
}
```

---

## CONTRACT-API-006: AI接口

### POST /api/v1/ai/customer-score
**功能**: AI客户价值评分

**Request**:
```json
{
  "customer_id": "uuid"
}
```

**Response (200)**:
```json
{
  "score": 85,
  "level": "A",
  "factors": {
    "revenue_potential": {"score": 90, "weight": 0.4},
    "cooperation_history": {"score": 80, "weight": 0.3},
    "interaction_frequency": {"score": 85, "weight": 0.2},
    "industry_prospect": {"score": 88, "weight": 0.1}
  },
  "recommendations": [
    "建议增加拜访频率",
    "可推荐高端产品套餐"
  ]
}
```

---

### POST /api/v1/ai/chat
**功能**: AI助手对话（Kimi集成）

**Request**:
```json
{
  "session_id": "uuid",
  "message": "帮我分析这个月的销售情况",
  "context": {
    "user_id": "uuid",
    "department": "sales_east"
  }
}
```

**Response (200)**:
```json
{
  "reply": "根据数据，本月签约额120万，完成率60%。主要问题...",
  "suggestions": [
    {"type": "chart", "title": "销售漏斗", "url": "..."},
    {"type": "action", "title": "查看逾期客户", "link": "..."}
  ]
}
```

---

## CONTRACT-COMMON-001: 通用规范

### 认证方式
所有 API 需在 Header 携带：
```
Authorization: Bearer {access_token}
```

### 分页规范
```json
{
  "total": 100,        // 总条数
  "page": 1,           // 当前页
  "size": 20,          // 每页大小
  "pages": 5,          // 总页数
  "items": [...]       // 数据列表
}
```

### 错误格式
```json
{
  "code": "ERR_CUSTOMER_NOT_FOUND",
  "message": "客户不存在",
  "details": {"customer_id": "uuid"}
}
```

---

*最后更新: 2026-02-05 01:25:00*
