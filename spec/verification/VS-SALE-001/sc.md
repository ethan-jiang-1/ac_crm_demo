---
id: SC-SALE-001
sn: SALE
slice_id: VS-SALE-001
primary_us: US-SALE-001
source_us:
  - US-SALE-001
  - US-SALE-002
  - US-SALE-003
---

# Scenario Collection - 销售漏斗场景

> 📝 **文档状态**: INITIAL_DRAFT  
> **对应 GOAL**: [GOAL-SALE-001](./goal.md)  
> **主 US**: US-SALE-001  
> **来源 US**: US-SALE-001, US-SALE-002, US-SALE-003

---

## Scenarios

### Scenario: 商机创建与推进

**Given** 销售代表已登录系统  
**And** 销售代表选择了一个客户  
**When** 销售代表创建新商机并填写基本信息  
**And** 将商机从"线索"阶段推进到"需求确认"阶段  
**Then** 系统应保存商机数据  
**And** 应记录阶段历史  
**And** 漏斗统计应更新

---

### Scenario: 漏斗视图查询

**Given** 主管已登录系统  
**And** 团队有多个阶段的商机数据  
**When** 主管查看团队漏斗视图  
**Then** 应显示各阶段商机数量  
**And** 应显示各阶段商机金额汇总  
**And** 应计算并显示阶段转化率  
**And** 应支持按时间段筛选

---

### Scenario: AI业绩预测

**Given** 当前漏斗有足够的历史数据  
**When** 系统每月初自动生成预测  
**Then** 应预测本月成交额  
**And** 应显示预测置信度  
**And** 应提供关键因素分析

---

### Scenario: 跟进提醒

**Given** 有商机超过N天未跟进  
**When** 系统执行每日提醒检查  
**Then** 应生成系统消息提醒  
**And** 应发送邮件/企业微信通知  
**And** 仪表盘应标红提示

---

### Scenario: 丢单分析

**Given** 销售代表将商机标记为丢单  
**When** 销售代表选择丢单原因并确认  
**Then** 系统应记录丢单原因  
**And** 应更新丢单率统计  
**And** 应生成丢单分析报告

---

## Exception Scenarios

### Scenario: AI预测准确率验证

**Given** 使用历史3个月数据进行回测  
**When** 系统执行预测准确性评估  
**Then** 预测误差应小于30%  
**And** 置信度应与实际准确率正相关

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 标准销售阶段推进 | 商机创建与推进 |
| 阶段推进记录 | 商机创建与推进 |
| 漏斗视图 | 漏斗视图查询 |
| 转化率分析 | 漏斗视图查询 |
| AI业绩预测 | AI业绩预测 |
| 每日待办提醒 | 跟进提醒 |
| 逾期预警 | 跟进提醒 |
| 丢单原因分析 | 丢单分析 |

---

*最后更新: 2026-02-05*
