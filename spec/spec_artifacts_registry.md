# Artifact ID注册表

> **注册表说明**: `spec/` 元数据（Metadata）- 项目内所有 Artifact 的 `ID → 相对路径 → 标题` 单一注册源（SSOT；PREFIX 缩写来自通用软件工程/敏捷产物类型）。
> **条目格式**: 仅允许 `- {ARTIFACT_ID}: {相对路径}, {标题}`
> **ID格式**: `PREFIX-SN-NNN(-SUFFIX)`（示例：`US-AUTH-001`）
> **Stage标题**: 必须使用 `Stage 1/2/3: REQUIREMENTS/DESIGN/VERIFICATION`（禁止简称）

---

## PREFIX 白名单对照（简写/全称/Level）

> 本节是"缩写词典"，用于第三方快速读懂 PREFIX；不参与条目解析。

### Stage 1: REQUIREMENTS
- `US` — User Story — L1+
- `AC` — Acceptance Criteria — L1+
- `NFR` — Non-Functional Requirements — L1+

#### Design Host Files
| Artifact类型 | 宿主文件 | 说明 |
|-------------|---------|------|
| **VS** | `design/vertical_slice_core.md` | VS索引文件 |
| **VS** | `design/vertical_slice_auth.md` | 认证授权VS |
| **VS** | `design/vertical_slice_cust.md` | 客户管理VS |
| **VS** | `design/vertical_slice_prod.md` | 产品目录VS |
| **VS** | `design/vertical_slice_quot.md` | 报价收费VS |
| **VS** | `design/vertical_slice_sale.md` | 销售流程VS |
| **VS** | `design/vertical_slice_risk.md` | 风控预警VS |
| **VS** | `design/vertical_slice_fin.md` | 财务应收VS |
| **VS** | `design/vertical_slice_rept.md` | 报表分析VS |
| **VS** | `design/vertical_slice_mobile.md` | 移动端VS |
| **SD** | `design/system_design_architecture.md` | 系统架构设计 |
| **DM** | `design/data_model_core.md` | 数据模型设计 |
| **UID** | `design/ui_design_guidelines.md` | UI设计规范 |
| **CONTRACT** | `design/contract_api.md` | 接口契约设计 |

## Stage 2: DESIGN
- `VS` — Vertical Slice — L1+
- `SD` — System Design — L1+
- `DM` — Data Model — L1+
- `UID` — User Interface Design — L1+
- `CONTRACT` — Interface Contract — L1+

### Stage 3: VERIFICATION
- `STRUCT` — Project Structure — L1+
- `AICTXT` — AI Context — L1+
- `GOAL` — Goal — L1+
- `SC` — Scenario Collection — L1+

## 追溯字段说明（source_*/related_*）

> 本节是"最小语义入口"，用于第三方理解追溯字段；不参与条目解析。

- `source_*`：指向直接上游 artifact（单个），用于纵向派生追溯
- `related_*`：指向相关 artifacts（列表），用于横向关联/引用，不改变纵向追溯链

## Story Namespace（SN）注册表

> 本节用于解释 SN（Story Namespace / story names base）的含义，并登记本项目的所有 SN。
> 新增 SN 时必须在此处补充（每个 SN 需写清楚它是什么）。
> SN 注册表为项目级命名空间清单，与单个故事数量/单次迭代无关。
> 允许单故事 SN；新增故事若不匹配现有 SN 必须新增 SN（禁止复用大桶）。
> 每个 SN 必须写清覆盖范围 + 排除范围（避免"泛化主域/边界重叠"）。
> SN 是业务域分类桶，不是项目大桶；若范围无法用 1-2 句说清，
> 或出现多角色/多核心流程/多业务域混杂，必须拆分 SN。
> SN 注册表仅覆盖业务域 SN（US/AC/VS/GOAL/SC 使用）；NFR 的 SN=约束类型不在此表登记。

| SN | 含义/范围 | 备注 |
|----|----------|------|
| **AUTH** | 认证授权 | 登录、权限、角色管理 |
| **CUST** | 客户管理 | 客户档案、跟进记录、分级标签；不含合同/订单/财务 |
| **PROD** | 产品目录 | 多品类软件管理、版本、基础定价；不含客户专属报价 |
| **QUOT** | 报价收费 | 复杂收费模型配置、报价单生成；不含财务结算/开票 |
| **SALE** | 销售流程 | 商机、漏斗、预测、团队协作；不含交付实施 |
| **RISK** | 风控预警 | 客户风险、回款风险、AI预警；不含日常审批 |
| **FIN** | 财务应收 | 应收应付、回款跟踪、账龄分析；不含成本核算/税务 |
| **REPT** | 报表分析 | 业绩报表、AI洞察、高管视图；不含原始数据导出 |
| **MOBILE** | 移动端专项 | 外勤、签到、语音录入等移动场景 |

## 当前最大序号（按PREFIX）

**REQUIREMENTS**: US=017, AC=035, NFR=003
**DESIGN**: VS=009, SD=001, DM=009, UID=001, CONTRACT=007
**VERIFICATION**: STRUCT=001, AICTXT=001, GOAL=009, SC=009

---

## Artifact Host Files (文档宿主)

> **说明**: 本区块记录各 artifact 类型的宿主文件路径，用于文档导航和维护。

| Artifact类型 | 宿主文件 | 说明 |
|-------------|---------|------|
| **US** | `requirements/user_stories_auth.md` | 认证授权 (1个US) |
| **US** | `requirements/user_stories_cust.md` | 客户管理 (2个US) |
| **US** | `requirements/user_stories_prod.md` | 产品目录 (1个US) |
| **US** | `requirements/user_stories_quot.md` | 报价收费 (2个US) |
| **US** | `requirements/user_stories_sale.md` | 销售流程 (3个US) |
| **US** | `requirements/user_stories_risk.md` | 风控预警 (2个US) |
| **US** | `requirements/user_stories_fin.md` | 财务应收 (2个US) |
| **US** | `requirements/user_stories_rept.md` | 报表分析 (2个US) |
| **US** | `requirements/user_stories_mobile.md` | 移动端 (1个US) |
| **AC** | `requirements/acceptance_criteria_auth.md` | 认证授权AC (4个) |
| **AC** | `requirements/acceptance_criteria_cust.md` | 客户管理AC (4个) |
| **AC** | `requirements/acceptance_criteria_quot.md` | 报价收费AC (6个) |
| **AC** | `requirements/acceptance_criteria_sale.md` | 销售流程AC (5个) |
| **AC** | `requirements/acceptance_criteria_risk.md` | 风控预警AC (4个) |
| **AC** | `requirements/acceptance_criteria_fin.md` | 财务应收AC (4个) |
| **AC** | `requirements/acceptance_criteria_rept.md` | 报表分析AC (5个) |
| **AC** | `requirements/acceptance_criteria_mobile.md` | 移动端AC (4个) |
| **NFR** | `requirements/non_functional_requirements.md` | 非功能性需求 (3个) |

---

## Stage 1: REQUIREMENTS

### User Stories
- US-AUTH-001: requirements/user_stories_auth.md, 移动端快速登录
- US-CUST-001: requirements/user_stories_cust.md, 客户360°视图
- US-CUST-002: requirements/user_stories_cust.md, 智能客户分级
- US-PROD-001: requirements/user_stories_prod.md, 多品类产品管理
- US-QUOT-001: requirements/user_stories_quot.md, 灵活收费模型配置
- US-QUOT-002: requirements/user_stories_quot.md, 智能报价生成
- US-SALE-001: requirements/user_stories_sale.md, 商机漏斗管理
- US-SALE-002: requirements/user_stories_sale.md, 销售预测与漏斗分析
- US-SALE-003: requirements/user_stories_sale.md, 团队协作与跟进提醒
- US-RISK-001: requirements/user_stories_risk.md, 客户风险预警
- US-RISK-002: requirements/user_stories_risk.md, 应收账款风险管控
- US-FIN-001: requirements/user_stories_fin.md, 应收应付全景视图
- US-FIN-002: requirements/user_stories_fin.md, 智能回款催收
- US-REPT-001: requirements/user_stories_rept.md, 高管经营仪表盘
- US-REPT-002: requirements/user_stories_rept.md, 销售团队业绩分析
- US-MOBILE-001: requirements/user_stories_mobile.md, 外勤签到与轨迹

### Acceptance Criteria
- AC-AUTH-001: requirements/acceptance_criteria_auth.md, 手机号验证码登录
- AC-AUTH-002: requirements/acceptance_criteria_auth.md, 微信扫码登录
- AC-AUTH-003: requirements/acceptance_criteria_auth.md, 生物识别二次验证
- AC-AUTH-004: requirements/acceptance_criteria_auth.md, 登录状态保持与自动续期
- AC-CUST-001: requirements/acceptance_criteria_cust.md, 客户360°视图信息完整性
- AC-CUST-002: requirements/acceptance_criteria_cust.md, 跟进历史时间轴展示
- AC-CUST-003: requirements/acceptance_criteria_cust.md, 智能客户分级准确性
- AC-CUST-004: requirements/acceptance_criteria_cust.md, 客户分级动态调整
- AC-QUOT-001: requirements/acceptance_criteria_quot.md, 一次性采购收费模型配置
- AC-QUOT-002: requirements/acceptance_criteria_quot.md, SaaS订阅收费模型配置
- AC-QUOT-003: requirements/acceptance_criteria_quot.md, 用量计费模型配置
- AC-QUOT-004: requirements/acceptance_criteria_quot.md, 混合模式收费计算
- AC-QUOT-005: requirements/acceptance_criteria_quot.md, 智能报价单生成
- AC-QUOT-006: requirements/acceptance_criteria_quot.md, 报价版本管理
- AC-SALE-001: requirements/acceptance_criteria_sale.md, 商机阶段推进
- AC-SALE-002: requirements/acceptance_criteria_sale.md, 丢单原因记录与分析
- AC-SALE-003: requirements/acceptance_criteria_sale.md, 销售漏斗视图
- AC-SALE-004: requirements/acceptance_criteria_sale.md, AI业绩预测准确性
- AC-SALE-005: requirements/acceptance_criteria_sale.md, AI智能跟进提醒
- AC-RISK-001: requirements/acceptance_criteria_risk.md, 客户健康度评分模型
- AC-RISK-002: requirements/acceptance_criteria_risk.md, 风险信号识别与预警
- AC-RISK-003: requirements/acceptance_criteria_risk.md, 应收账款账龄分析
- AC-RISK-004: requirements/acceptance_criteria_risk.md, 逾期账款催收升级
- AC-FIN-001: requirements/acceptance_criteria_fin.md, 应收账款多维视图
- AC-FIN-002: requirements/acceptance_criteria_fin.md, 回款计划与实际对比
- AC-FIN-003: requirements/acceptance_criteria_fin.md, 智能回款催收提醒
- AC-FIN-004: requirements/acceptance_criteria_fin.md, 催收任务跟踪
- AC-REPT-001: requirements/acceptance_criteria_rept.md, 高管经营仪表盘核心指标
- AC-REPT-002: requirements/acceptance_criteria_rept.md, AI业务洞察
- AC-REPT-003: requirements/acceptance_criteria_rept.md, 移动端仪表盘适配
- AC-REPT-004: requirements/acceptance_criteria_rept.md, 销售团队业绩分析
- AC-REPT-005: requirements/acceptance_criteria_rept.md, 销售能力雷达图
- AC-MOBILE-001: requirements/acceptance_criteria_mobile.md, GPS签到功能
- AC-MOBILE-002: requirements/acceptance_criteria_mobile.md, 拜访拍照上传
- AC-MOBILE-003: requirements/acceptance_criteria_mobile.md, 语音转文字录入
- AC-MOBILE-004: requirements/acceptance_criteria_mobile.md, 离线模式支持

### Non-Functional Requirements
- NFR-USA-001: requirements/non_functional_requirements.md, 可用性与用户体验
- NFR-USA-002: requirements/non_functional_requirements.md, 移动端易用性
- NFR-PERF-001: requirements/non_functional_requirements.md, 用户感知性能

## Stage 2: DESIGN
- SD-ARCH-001: design/system_design_architecture.md, 整体架构
- SD-ARCH-002: design/system_design_architecture.md, 技术栈详情
- SD-ARCH-003: design/system_design_architecture.md, 外部集成
- SD-ARCH-004: design/system_design_architecture.md, 安全设计
- VS-AUTH-001: design/vertical_slice_auth.md, 认证授权垂直切片
- VS-CUST-001: design/vertical_slice_cust.md, 客户管理垂直切片
- VS-PROD-001: design/vertical_slice_prod.md, 产品目录垂直切片
- VS-QUOT-001: design/vertical_slice_quot.md, 报价收费垂直切片
- VS-SALE-001: design/vertical_slice_sale.md, 销售流程垂直切片
- VS-RISK-001: design/vertical_slice_risk.md, 风控预警垂直切片
- VS-FIN-001: design/vertical_slice_fin.md, 财务应收垂直切片
- VS-REPT-001: design/vertical_slice_rept.md, 报表分析垂直切片
- VS-MOBILE-001: design/vertical_slice_mobile.md, 移动端专项垂直切片
- DM-ENTITY-001: design/data_model_core.md, 核心实体关系
- DM-TABLE-001: design/data_model_core.md, 用户表
- DM-TABLE-002: design/data_model_core.md, 客户表
- DM-TABLE-003: design/data_model_core.md, 商机表
- DM-TABLE-004: design/data_model_core.md, 产品表
- DM-TABLE-005: design/data_model_core.md, 报价表
- DM-TABLE-006: design/data_model_core.md, 合同订单表
- DM-TABLE-007: design/data_model_core.md, 应收账款表
- DM-TABLE-008: design/data_model_core.md, 跟进记录表
- DM-INDEX-001: design/data_model_core.md, 关键索引策略
- UID-FRAME-001: design/ui_design_guidelines.md, 设计系统
- UID-LAYOUT-001: design/ui_design_guidelines.md, 页面布局
- UID-PAGE-001: design/ui_design_guidelines.md, 核心页面设计
- UID-COMP-001: design/ui_design_guidelines.md, 核心组件
- UID-RESP-001: design/ui_design_guidelines.md, 响应式断点
- CONTRACT-API-001: design/contract_api.md, 认证接口
- CONTRACT-API-002: design/contract_api.md, 客户接口
- CONTRACT-API-003: design/contract_api.md, 商机接口
- CONTRACT-API-004: design/contract_api.md, 报价接口
- CONTRACT-API-005: design/contract_api.md, 财务接口
- CONTRACT-API-006: design/contract_api.md, AI接口
- CONTRACT-COMMON-001: design/contract_api.md, 通用规范

### Verification Host Files
| Artifact类型 | 宿主文件 | 说明 |
|-------------|---------|------|
| **STRUCT** | `verification/project_structure.md` | 项目结构与TDD策略 |
| **AICTXT** | `verification/aictxt.md` | AI上下文规格 |
| **GOAL/SC** | `verification/VS-AUTH-001/` | 认证授权切片 |
| **GOAL/SC** | `verification/VS-CUST-001/` | 客户管理切片 |
| **GOAL/SC** | `verification/VS-PROD-001/` | 产品目录切片 |
| **GOAL/SC** | `verification/VS-QUOT-001/` | 报价收费切片 |
| **GOAL/SC** | `verification/VS-SALE-001/` | 销售流程切片 |
| **GOAL/SC** | `verification/VS-RISK-001/` | 风控预警切片 |
| **GOAL/SC** | `verification/VS-FIN-001/` | 财务应收切片 |
| **GOAL/SC** | `verification/VS-REPT-001/` | 报表分析切片 |
| **GOAL/SC** | `verification/VS-MOBILE-001/` | 移动端切片 |

## Stage 3: VERIFICATION
- STRUCT-001: verification/project_structure.md, 项目结构与TDD策略
- AICTXT-001: verification/aictxt.md, AI上下文规格
- GOAL-AUTH-001: verification/VS-AUTH-001/goal.md, 实现用户认证系统
- GOAL-CUST-001: verification/VS-CUST-001/goal.md, 实现客户管理系统
- GOAL-PROD-001: verification/VS-PROD-001/goal.md, 实现产品目录管理
- GOAL-QUOT-001: verification/VS-QUOT-001/goal.md, 实现报价收费系统
- GOAL-SALE-001: verification/VS-SALE-001/goal.md, 实现销售漏斗系统
- GOAL-RISK-001: verification/VS-RISK-001/goal.md, 实现风控预警系统
- GOAL-FIN-001: verification/VS-FIN-001/goal.md, 实现财务应收系统
- GOAL-REPT-001: verification/VS-REPT-001/goal.md, 实现报表分析系统
- GOAL-MOBILE-001: verification/VS-MOBILE-001/goal.md, 实现移动端专项功能
- SC-AUTH-001: verification/VS-AUTH-001/sc.md, 用户认证场景集合
- SC-CUST-001: verification/VS-CUST-001/sc.md, 客户管理场景集合
- SC-PROD-001: verification/VS-PROD-001/sc.md, 产品目录场景集合
- SC-QUOT-001: verification/VS-QUOT-001/sc.md, 报价收费场景集合
- SC-SALE-001: verification/VS-SALE-001/sc.md, 销售漏斗场景集合
- SC-RISK-001: verification/VS-RISK-001/sc.md, 风控预警场景集合
- SC-FIN-001: verification/VS-FIN-001/sc.md, 财务应收场景集合
- SC-REPT-001: verification/VS-REPT-001/sc.md, 报表分析场景集合
- SC-MOBILE-001: verification/VS-MOBILE-001/sc.md, 移动端场景集合

---

*最后更新: 2026-02-05 19:15:00*
