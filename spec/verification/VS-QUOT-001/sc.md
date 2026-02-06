---
id: SC-QUOT-001
sn: QUOT
slice_id: VS-QUOT-001
primary_us: US-QUOT-001
source_us:
  - US-QUOT-001
  - US-QUOT-002
---

# Scenario Collection - 报价收费场景

> **对应 GOAL**: [GOAL-QUOT-001](./goal.md)  
> **主 US**: US-QUOT-001

---

## Scenarios

### Scenario: 创建一次性采购报价

**Given** 销售已选择客户和产品  
**When** 选择"一次性采购"收费模式并设置数量  
**Then** 系统应计算正确价格  
**And** 生成报价单草稿

---

### Scenario: 创建SaaS订阅报价

**Given** 销售已选择SaaS产品  
**When** 设置订阅周期（12个月）和用户数量（25人）  
**Then** 系统应按阶梯价格计算  
**And** 显示月费和年费

---

### Scenario: 混合模式报价计算

**Given** 产品配置为"实施费+订阅费"混合模式  
**When** 销售配置报价  
**Then** 系统应分别计算两部分费用  
**And** 汇总显示总价

---

### Scenario: 报价单PDF导出

**Given** 报价单已生成  
**When** 销售点击"导出PDF"  
**Then** 系统应生成PDF文件  
**And** 包含公司Logo和签章区

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 一次性采购收费 | 创建一次性采购报价 |
| SaaS订阅收费 | 创建SaaS订阅报价 |
| 混合模式收费 | 混合模式报价计算 |
| 报价单PDF导出 | 报价单PDF导出 |

---

*最后更新: 2026-02-05*
