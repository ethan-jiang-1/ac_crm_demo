---
id: SC-PROD-001
sn: PROD
slice_id: VS-PROD-001
primary_us: US-PROD-001
source_us:
  - US-PROD-001
---

# Scenario Collection - 产品目录管理场景

> **对应 GOAL**: [GOAL-PROD-001](./goal.md)  
> **主 US**: US-PROD-001

---

## Scenarios

### Scenario: 管理员创建新产品

**Given** 管理员已登录并有产品管理权限  
**When** 填写产品信息（名称、分类、价格）并提交  
**Then** 系统应创建新产品记录  
**And** 产品应在列表中可见

---

### Scenario: 销售查询产品目录

**Given** 销售已登录  
**When** 访问产品列表页面  
**Then** 系统应展示所有上架产品  
**And** 应支持按分类筛选

---

### Scenario: 产品上下架

**Given** 管理员在产品管理页面  
**When** 切换产品状态为"下架"  
**Then** 产品状态应更新为inactive  
**And** 销售端不再显示该产品

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 支持多级产品分类 | 销售查询产品目录 |
| 产品属性管理 | 管理员创建新产品 |
| 产品上下架管理 | 产品上下架 |

---

*最后更新: 2026-02-05*
