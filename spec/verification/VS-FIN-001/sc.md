---
id: SC-FIN-001
sn: FIN
slice_id: VS-FIN-001
primary_us: US-FIN-001
source_us:
  - US-FIN-001
  - US-FIN-002
---

# Scenario Collection - 财务应收场景

> **对应 GOAL**: [GOAL-FIN-001](./goal.md)  
> **主 US**: US-FIN-001

---

## Scenarios

### Scenario: 查看应收总览

**Given** 财务已登录  
**When** 进入应收管理页面  
**Then** 应显示应收总额、已收、未收、逾期金额  
**And** 支持按客户/销售/时间维度筛选

---

### Scenario: 回款提醒推送

**Given** 某账款将在3天后到期  
**When** 系统每日检查到期提醒规则  
**Then** 应推送提醒给负责销售  
**And** 显示账款金额和客户信息

---

### Scenario: 记录催收结果

**Given** 销售收到催收提醒并联系客户  
**When** 在系统中记录催收结果  
**Then** 应保存催收时间、方式、客户反馈  
**And** 可设置下次跟进提醒

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 应收应付全景 | 查看应收总览 |
| 回款提醒 | 回款提醒推送 |
| 催收跟踪 | 记录催收结果 |

---

*最后更新: 2026-02-05*
