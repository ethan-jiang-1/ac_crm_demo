---
id: VS-REPT-001
sn: REPT
source_us: US-REPT-001
related_us: US-REPT-002
---

## VS-REPT-001: 报表分析垂直切片

> **Visual UI**: yes  
> **可交付结果**: 高管查看经营仪表盘和AI洞察，销售总监分析团队业绩和能力画像

---

### 价值主张 (Value Proposition)
**作为** 高管/销售总监，**我希望** 查看业务核心指标和AI洞察，**以便** 了解经营健康度，优化团队配置。

---

### Value Path 四向度

#### D1 - 前端交互 (Frontend Interaction)
- **高管仪表盘**: 核心KPI卡片（签约额/回款额/毛利/新增客户）、趋势图表
- **AI洞察**: 异常波动预警、业务机会提示、风险提醒
- **业绩分析**: 个人/团队排名、能力雷达图（拓客/转化/客单价/回款）
- **移动端**: 适配手机屏幕，核心指标一屏可见

#### D2 - 数据流转 (Data Flow)
- **输入**: 销售数据、财务数据、客户数据
- **处理**:
  - KPI计算：签约额、回款额、毛利、新增客户数
  - 趋势分析：同比环比计算
  - AI洞察：异常检测、机会识别
  - 能力画像：多维度销售能力评分
- **输出**: KPI数据、趋势图表、AI洞察、能力雷达图

#### D3 - 后端处理 (Backend Processing)
- **报表服务**: rept-service 数据聚合和报表生成
- **数据仓库**: 汇总销售/财务/客户数据
- **AI分析**: ai-service 异常检测和洞察生成

#### D4 - 结果反馈 (Result Feedback)
- **仪表盘**: 实时KPI展示、趋势变化指示（↑↓）
- **AI洞察**: 主动推送异常预警和机会提示
- **业绩排名**: 实时更新的排行榜
- **能力画像**: 雷达图展示销售能力优劣势

---

### 设计输入索引 (Design Inputs Index)

| 输入类型 | 文档 | 说明 |
|---------|------|------|
| **SD** | `system_design_architecture.md` | 报表服务架构 |
| **DM** | `data_model_core.md` | 各业务表 |
| **UID** | `ui_design_guidelines.md#UID-PAGE-001` | 仪表盘UI设计 |
| **CONTRACT** | `contract_api.md` | （待补充报表接口）|

---

### Entry Points
| 入口 | 类型 | 业务描述 |
|------|------|---------|
| 高管仪表盘 | Web/Mobile | 经营概览 |
| 业绩分析 | Web | 团队和个人分析 |

---

### KISS 架构组件
- **Frontend**: 仪表盘、KPI卡片、图表组件
- **BFF**: API Gateway
- **Backend**: rept-service (报表微服务)
- **Data**: PostgreSQL / 数据仓库
