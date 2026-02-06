---
id: VS-SALE-001
sn: SALE
source_us: US-SALE-001
related_us: US-SALE-002, US-SALE-003
---

## VS-SALE-001: 销售流程垂直切片

> **Visual UI**: yes  
> **可交付结果**: 销售管理商机全流程，查看AI业绩预测，接收智能跟进提醒

---

### 价值主张 (Value Proposition)
**作为** 销售代表，**我希望** 系统化管理销售机会，**以便** 提高转化率，及时跟进客户。

---

### Value Path 四向度

#### D1 - 前端交互 (Frontend Interaction)
- **商机管理**: 商机列表、漏斗视图、详情页
- **阶段推进**: 拖拽/点击推进商机阶段、填写推进记录
- **AI预测**: 仪表盘展示本月预测业绩、置信度、缺口分析
- **智能提醒**: 今日待办、逾期预警、商机停滞提醒

#### D2 - 数据流转 (Data Flow)
- **输入**: 商机信息、阶段变更、预计金额、成交日期
- **处理**:
  - 商机CRUD：创建、更新、阶段推进
  - 漏斗统计：各阶段数量和金额统计
  - AI预测：基于历史数据和当前漏斗预测业绩
  - 提醒生成：根据跟进时间、阶段停留时间生成提醒
- **输出**: 商机数据、漏斗分析、预测结果、提醒列表

#### D3 - 后端处理 (Backend Processing)
- **商机服务**: sale-service 商机CRUD和阶段管理
- **工作流**: 阶段推进规则、必填字段校验
- **AI预测**: ai-service 业绩预测计算
- **提醒引擎**: 定时任务生成跟进提醒、逾期预警

#### D4 - 结果反馈 (Result Feedback)
- **阶段推进**: 成功后更新漏斗视图、显示下一阶段任务
- **AI预测**: 展示预测金额、置信区间、关键影响因素
- **提醒**: 推送今日待办、标红逾期客户、提示商机停滞
- **丢单**: 记录丢单原因、分析改进建议

---

### 设计输入索引 (Design Inputs Index)

| 输入类型 | 文档 | 说明 |
|---------|------|------|
| **SD** | `system_design_architecture.md` | 销售服务架构 |
| **DM** | `data_model_core.md#DM-TABLE-003` | 商机表结构 |
| **UID** | `ui_design_guidelines.md#UID-PAGE-001` | 销售漏斗页设计 |
| **CONTRACT** | `contract_api.md#CONTRACT-API-003` | 商机接口契约 |

---

### Entry Points
| 入口 | 类型 | 业务描述 |
|------|------|---------|
| 商机管理 | Web/Mobile | 商机列表和详情 |
| 销售仪表盘 | Web | 漏斗和预测 |

---

### KISS 架构组件
- **Frontend**: 商机列表、漏斗视图、仪表盘组件
- **BFF**: API Gateway
- **Backend**: sale-service (销售微服务)
- **AI**: ai-service (业绩预测)
- **Data**: PostgreSQL (商机数据)
