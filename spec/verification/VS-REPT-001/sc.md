---
id: SC-REPT-001
sn: REPT
slice_id: VS-REPT-001
primary_us: US-REPT-001
source_us:
  - US-REPT-001
  - US-REPT-002
---

# Scenario Collection - 报表分析场景

> **对应 GOAL**: [GOAL-REPT-001](./goal.md)  
> **主 US**: US-REPT-001

---

## Scenarios

### Scenario: 高管查看经营仪表盘

**Given** 高管已登录  
**When** 进入仪表盘页面  
**Then** 应显示本月签约额、回款额、毛利、新增客户数  
**And** 显示同比环比变化

---

### Scenario: AI业务洞察预警

**Given** 系统检测到业绩异常波动  
**When** 高管查看AI洞察区域  
**Then** 应显示异常预警提示  
**And** 给出可能原因分析

---

### Scenario: 销售业绩排名

**Given** 销售总监进入业绩分析页面  
**When** 查看本月业绩排名  
**Then** 应显示个人签约额排名  
**And** 显示团队对比数据

---

### Scenario: 销售能力雷达图

**Given** 销售总监查看某销售详情  
**When** 进入能力分析页  
**Then** 应显示拓客/转化/客单价/回款四维雷达图

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 高管仪表盘 | 高管查看经营仪表盘 |
| AI业务洞察 | AI业务洞察预警 |
| 业绩分析 | 销售业绩排名 |
| 能力雷达图 | 销售能力雷达图 |

---

*最后更新: 2026-02-05*
