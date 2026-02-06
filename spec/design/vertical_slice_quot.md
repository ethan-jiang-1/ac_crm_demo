---
id: VS-QUOT-001
sn: QUOT
source_us: US-QUOT-001
related_us: US-QUOT-002
---

## VS-QUOT-001: 报价收费垂直切片

> **Visual UI**: yes  
> **可交付结果**: 销售配置收费模型并生成专业报价单，支持PDF导出和在线分享

---

### 价值主张 (Value Proposition)
**作为** 销售代表，**我希望** 快速生成专业报价单，**以便** 现场响应客户需求，减少人工计算错误。

---

### Value Path 四向度

#### D1 - 前端交互 (Frontend Interaction)
- **报价配置**: 选择客户 → 选择产品组合 → 配置收费模型 → 设置折扣
- **实时计算**: 价格自动计算展示（支持一次性+订阅混合）
- **报价单生成**: 预览报价单 → 导出PDF / 生成分享链接
- **移动端**: 简化配置流程，支持快速报价

#### D2 - 数据流转 (Data Flow)
- **输入**: 客户ID、产品列表（含数量）、收费模式、折扣策略
- **处理**:
  - 价格计算：基础价 × 数量 × 折扣 + 税费
  - 混合模式：一次性费用 + 订阅费用分别计算后汇总
  - 审批流程：超过阈值提交审批
- **输出**: 报价单数据、PDF文件、分享链接

#### D3 - 后端处理 (Backend Processing)
- **收费引擎**: quot-service 复杂收费模型计算（一次性/订阅/用量/混合）
- **价格计算**: 支持阶梯定价、折扣叠加、税费计算
- **文档生成**: 报价单PDF生成、在线预览
- **版本管理**: 报价单版本控制、历史追溯

#### D4 - 结果反馈 (Result Feedback)
- **成功**: 生成报价单号、展示PDF预览、提供分享链接
- **审批**: 超阈值报价提交审批，显示审批状态
- **过期**: 报价单过期后客户查看提示"已过期"

---

### 设计输入索引 (Design Inputs Index)

| 输入类型 | 文档 | 说明 |
|---------|------|------|
| **SD** | `system_design_architecture.md` | 报价服务架构 |
| **DM** | `data_model_core.md#DM-TABLE-005` | 报价表结构 |
| **UID** | `ui_design_guidelines.md` | 报价配置UI |
| **CONTRACT** | `contract_api.md#CONTRACT-API-004` | 报价接口契约 |

---

### Entry Points
| 入口 | 类型 | 业务描述 |
|------|------|---------|
| 新建报价 | Web/Mobile | 报价配置入口 |
| 报价管理 | Web | 历史报价查看 |

---

### KISS 架构组件
- **Frontend**: 报价配置页、报价单预览组件
- **BFF**: API Gateway
- **Backend**: quot-service (报价微服务)
- **Data**: PostgreSQL (报价数据)
