---
id: SC-CUST-001
sn: CUST
slice_id: VS-CUST-001
primary_us: US-CUST-001
source_us:
  - US-CUST-001
  - US-CUST-002
---

# Scenario Collection - 客户管理场景

> 📝 **文档状态**: INITIAL_DRAFT  
> **对应 GOAL**: [GOAL-CUST-001](./goal.md)  
> **主 US**: US-CUST-001  
> **来源 US**: US-CUST-001, US-CUST-002

---

## Scenarios

### Scenario: 客户创建与查询

**Given** 销售代表已登录系统  
**When** 销售代表填写客户基本信息并提交  
**Then** 系统应创建新客户记录  
**And** 销售代表应能在客户列表中查询到该客户

---

### Scenario: 客户360°视图展示

**Given** 已存在客户及其关联数据  
**And** 销售代表有权限查看该客户  
**When** 销售代表打开客户详情页  
**Then** 应显示客户基本信息  
**And** 应显示跟进历史时间轴  
**And** 应显示关联商机列表及当前阶段  
**And** 应显示历史订单和回款记录

---

### Scenario: AI客户价值评分

**Given** 客户有完整的交易和互动数据  
**When** 系统执行AI评分计算  
**Then** 应根据RFM模型计算评分  
**And** 应自动分级为S/A/B/C四级  
**And** 评分应在客户列表和详情页展示

---

### Scenario: 数据权限隔离-销售视角

**Given** 销售代表A和销售代表B各自有专属客户  
**When** 销售代表A查看客户列表  
**Then** 只能看到自己负责的客户  
**And** 不应看到销售代表B的客户

---

### Scenario: 数据权限隔离-主管视角

**Given** 主管管理销售代表A和销售代表B  
**When** 主管查看客户列表  
**Then** 应能看到团队下所有销售的客户

---

## Exception Scenarios

### Scenario: 无权限访问客户详情

**Given** 销售代表A没有客户X的访问权限  
**When** 销售代表A尝试访问客户X的详情页  
**Then** 系统应返回 403 Forbidden  
**And** 应记录访问日志

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 客户基本信息 | 客户360°视图展示 |
| 跟进历史时间轴 | 客户360°视图展示 |
| 关联商机列表 | 客户360°视图展示 |
| 历史订单和回款记录 | 客户360°视图展示 |
| 多维度评分模型 | AI客户价值评分 |
| 自动分级S/A/B/C | AI客户价值评分 |
| 数据权限隔离 | 数据权限隔离-销售/主管视角 |

---

*最后更新: 2026-02-05*
