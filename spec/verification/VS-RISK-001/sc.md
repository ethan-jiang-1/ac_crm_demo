---
id: SC-RISK-001
sn: RISK
slice_id: VS-RISK-001
primary_us: US-RISK-001
source_us:
  - US-RISK-001
  - US-RISK-002
---

# Scenario Collection - 风控预警场景

> **对应 GOAL**: [GOAL-RISK-001](./goal.md)  
> **主 US**: US-RISK-001

---

## Scenarios

### Scenario: 客户风险预警触发

**Given** 某客户已逾期15天未付款  
**When** 系统每日运行风险检测  
**Then** 应生成"中风险"预警  
**And** 推送给负责销售和财务

---

### Scenario: 客户健康度评分

**Given** 客户有多维度行为数据  
**When** 系统计算健康度评分  
**Then** 应生成0-100分评分  
**And** 标记健康度等级（健康/关注/风险/高危）

---

### Scenario: 应收账龄分析

**Given** 财务查看应收管理页面  
**When** 选择账龄分析报表  
**Then** 应显示30/60/90/180天分布  
**And** 显示各区间金额和占比

---

### Scenario: 逾期催收升级

**Given** 某账款已逾期7天  
**When** 销售未标记催收进展  
**Then** 系统应升级给销售主管  
**And** 标记为"需关注"

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 客户风险预警 | 客户风险预警触发 |
| 客户健康度评分 | 客户健康度评分 |
| 应收账龄分析 | 应收账龄分析 |
| 逾期催收升级 | 逾期催收升级 |

---

*最后更新: 2026-02-05*
