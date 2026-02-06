# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-CUST-001

## 元信息
- Summary: 实现客户管理系统 - 包含客户360°视图、智能客户分级、跟进历史
- Confidence Threshold: 0.85
- SubPlan Type: SLICE
- Primary Goal: GOAL-CUST-001
- Slice ID: VS-CUST-001
- Estimated Rounds: 5-6

## 📚 必读文档
- `spec/verification/VS-CUST-001/goal.md` (GOAL-CUST-001 定义)
- `spec/verification/VS-CUST-001/sc.md` (SC-CUST-001 场景集合)
- `spec/requirements/user_stories_cust.md` (US-CUST-001, US-CUST-002)
- `spec/requirements/acceptance_criteria_cust.md` (AC-CUST-001~004)
- `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`

## Goal（目标）
- What: 实现完整的客户管理功能，包括客户CRUD、360°视图、智能分级、跟进历史、数据权限隔离
- Why: 销售需要全面了解客户信息，科学识别高价值客户，合理分配销售资源
- Boundary / Out of Scope: 
  - 不包含合同/订单/财务功能（由 VS-FIN-001 覆盖）
  - 不包含报价功能（由 VS-QUOT-001 覆盖）
  - 不包含风险预警功能（由 VS-RISK-001 覆盖）

## Strategy（手段）
- Strategy Summary: 
  1. 设计客户数据模型（基本信息、扩展属性、标签）
  2. 实现客户CRUD API 和前端页面
  3. 实现360°视图（聚合跟进、商机、订单、回款数据）
  4. 实现基于RFM模型的AI客户价值评分算法
  5. 实现S/A/B/C四级自动分级
  6. 实现行级数据权限（销售/主管/高管三级视图）
  7. 实现跟进历史时间轴
- Key Decisions / Constraints:
  - 评分算法使用 RFM 模型（最近购买、购买频率、金额）+ 行为数据 + 行业潜力系数
  - 权限模型：销售只能看自己的客户，主管可看团队，高管可看全部
  - 评分计算采用定时任务（每日凌晨）+ 实时触发（关键事件）双模式
- Integration Points:
  - 依赖 VS-AUTH-001 的登录认证
  - 需与 VS-SALE-001（销售流程）共享客户数据
  - 需与 VS-REPT-001（报表）共享客户统计数据
  - 需与 VS-MOBILE-001（移动端）共享API

### Shared Decisions Impact
- Impact: REQUESTED
- Decision Requests:
  - 客户分级阈值参数（S/A/B/C 的评分区间）需产品确认
  - 360°视图中关联模块的数据展示顺序和折叠策略
  - 跟进历史的保留期限和归档策略
- Risks & Recovery Signals:
  - AI评分准确性风险：若评分结果与业务直觉偏差大，需调整算法权重
  - 数据权限性能风险：若客户量大时列表查询慢，需加索引或缓存

## Acceptance（验收）
- DoD (Pass):
  - 客户CRUD功能正常
  - 360°视图完整展示（基本信息、跟进历史、商机、订单、回款）
  - AI评分算法按RFM模型计算，结果合理
  - S/A/B/C分级显示正确
  - 数据权限隔离生效（销售/主管/高管视图正确）
  - 单元测试覆盖率 ≥ 70%
  - 移动端适配正常
- Failure Signals:
  - 客户创建/更新失败
  - 360°视图数据缺失或加载超时
  - 评分算法结果异常（如所有客户同一等级）
  - 权限隔离失效（能看到他人客户）
- Evidence Shape: 
  - 测试报告（截图 + 覆盖率数据）
  - API测试用例及结果
  - 权限测试矩阵

## User Story (expanded)
- Source: `spec/requirements/user_stories_cust.md`
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.

---
id: US-CUST-001
sn: CUST
---

## US-CUST-001: 客户360°视图

**业务背景**：
销售在与客户沟通前需要全面了解客户情况，但信息分散在不同模块，需要多次跳转查看，效率低下且容易遗漏关键信息。

**As a** 销售代表  
**I want** 在一个页面查看客户的完整信息（基本资料、跟进历史、商机状态、订单记录、回款情况）  
**So that** 全面了解客户背景，制定针对性沟通策略

**INVEST 六维度评估**：
- **Independent（独立）**: 数据聚合展示，依赖已有数据模块
- **Negotiable（可协商）**: 展示字段和布局可调整
- **Valuable（有价值）**: 大幅提升客户信息获取效率
- **Estimable（可估算）**: 规模 M，2周左右
- **Small（小）**: 单一视图功能
- **Testable（可测试）**: 通过 AC-CUST-001~002 验证

**规模**: M  
**依赖**: US-AUTH-001（需登录后查看）  
**相关 AC**: AC-CUST-001, AC-CUST-002

---

---
id: US-CUST-002
sn: CUST
---

## US-CUST-002: 智能客户分级

**业务背景**：
销售团队客户众多，难以手动识别高价值客户。缺乏科学的分级标准导致资源分配不均，高价值客户可能被忽视。

**As a** 销售主管  
**I want** 系统基于客户规模、行业、历史成交、互动频率自动计算客户价值评分  
**So that** 识别高价值客户，指导销售资源分配

**INVEST 六维度评估**：
- **Independent（独立）**: 评分算法可独立开发运行
- **Negotiable（可协商）**: 评分维度和权重可调整
- **Valuable（有价值）**: 科学指导销售精力分配，提升成交率
- **Estimable（可估算）**: 规模 L，需2-3周（含算法调优）
- **Small（小）**: 核心功能聚焦评分和分级展示
- **Testable（可测试）**: 通过 AC-CUST-003~004 验证

**规模**: L  
**依赖**: US-CUST-001（需客户数据基础）  
**相关 AC**: AC-CUST-003, AC-CUST-004

---

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_cust.md`
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.

---
id: AC-CUST-001
sn: CUST
source_us: US-CUST-001
---

## AC-CUST-001: 客户360°视图信息完整性

**Given** 销售代表已成功登录系统
**When** 在客户列表中点击任一客户名称
**Then** 系统展示该客户的完整信息页面，包含：基本信息区、跟进历史时间轴、关联商机列表、历史订单记录、回款情况、客户标签

**And** 边界条件 - 新客户无历史数据:
**Given** 销售代表查看刚创建的新客户
**When** 进入客户详情页
**Then** 系统显示"暂无跟进记录"、"暂无关联商机"等友好提示，不显示错误

---

## AC-CUST-002: 跟进历史时间轴展示

**Given** 客户已有多次跟进记录
**When** 销售代表查看该客户详情页的跟进历史
**Then** 系统按时间倒序展示所有跟进记录，包含：跟进方式（电话/拜访/邮件/微信）、跟进时间、跟进内容摘要、下次跟进提醒

---

## AC-CUST-003: 智能客户分级准确性

**Given** 系统已积累客户数据（规模、行业、历史成交、互动频率）
**When** 系统每日凌晨自动运行评分算法
**Then** 客户被准确分级为S/A/B/C四级，并在客户列表显示等级标签

**And** 正常场景 - S级客户特征:
**Given** 某客户年营收潜力>500万且已有成交记录且近30天有互动
**When** 评分算法执行后
**Then** 该客户被评为S级，系统推荐"优先跟进"

**And** 正常场景 - C级客户特征:
**Given** 某客户年营收潜力<50万且6个月无互动且无成交记录
**When** 评分算法执行后
**Then** 该客户被评为C级，系统提示"建议激活或释放"

---

## AC-CUST-004: 客户分级动态调整

**Given** 某客户当前被评为A级
**When** 该客户连续3个月无互动且新签约竞品
**Then** 系统自动下调为B级，并推送降级提醒给负责销售

**And** 异常场景 - 数据缺失时的处理:
**Given** 某客户缺少行业或规模信息
**When** 评分算法执行时
**Then** 系统使用默认值计算，并在客户详情页提示"信息不完整，建议补充"

---

## Scenario Collection (expanded)
- Source: `spec/verification/VS-CUST-001/sc.md` (SC-CUST-001)
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.

---
id: SC-CUST-001
sn: CUST
slice_id: VS-CUST-001
primary_us: US-CUST-001
source_us:
  - US-CUST-001
  - US-CUST-002
---

# Scenario Collection - 客户管理场景

> 📝 **文档状态**: INITIAL_DRAFT  
> **对应 GOAL**: [GOAL-CUST-001](./goal.md)  
> **主 US**: US-CUST-001  
> **来源 US**: US-CUST-001, US-CUST-002

---

## Scenarios

### Scenario: 客户创建与查询

**Given** 销售代表已登录系统  
**When** 销售代表填写客户基本信息并提交  
**Then** 系统应创建新客户记录  
**And** 销售代表应能在客户列表中查询到该客户

---

### Scenario: 客户360°视图展示

**Given** 已存在客户及其关联数据  
**And** 销售代表有权限查看该客户  
**When** 销售代表打开客户详情页  
**Then** 应显示客户基本信息  
**And** 应显示跟进历史时间轴  
**And** 应显示关联商机列表及当前阶段  
**And** 应显示历史订单和回款记录

---

### Scenario: AI客户价值评分

**Given** 客户有完整的交易和互动数据  
**When** 系统执行AI评分计算  
**Then** 应根据RFM模型计算评分  
**And** 应自动分级为S/A/B/C四级  
**And** 评分应在客户列表和详情页展示

---

### Scenario: 数据权限隔离-销售视角

**Given** 销售代表A和销售代表B各自有专属客户  
**When** 销售代表A查看客户列表  
**Then** 只能看到自己负责的客户  
**And** 不应看到销售代表B的客户

---

### Scenario: 数据权限隔离-主管视角

**Given** 主管管理销售代表A和销售代表B  
**When** 主管查看客户列表  
**Then** 应能看到团队下所有销售的客户

---

## Exception Scenarios

### Scenario: 无权限访问客户详情

**Given** 销售代表A没有客户X的访问权限  
**When** 销售代表A尝试访问客户X的详情页  
**Then** 系统应返回 403 Forbidden  
**And** 应记录访问日志

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 客户基本信息 | 客户360°视图展示 |
| 跟进历史时间轴 | 客户360°视图展示 |
| 关联商机列表 | 客户360°视图展示 |
| 历史订单和回款记录 | 客户360°视图展示 |
| 多维度评分模型 | AI客户价值评分 |
| 自动分级S/A/B/C | AI客户价值评分 |
| 数据权限隔离 | 数据权限隔离-销售/主管视角 |

---

## Runnable Demo Gate
- Run: 
  1. 启动后端服务 `uvicorn main:app --reload`
  2. 启动前端 `npm run dev`
  3. 登录销售账号
  4. 访问客户列表页，创建新客户
  5. 进入客户详情，验证360°视图
  6. 运行评分算法，查看分级结果
  7. 切换不同权限账号验证数据隔离
- Observe: 
  - 客户CRUD操作响应正常
  - 360°视图数据完整加载
  - 评分结果合理且展示正确
  - 权限隔离生效
- Evidence: 
  - 截图：客户列表页、详情页、评分结果
  - 录屏：完整操作流程
  - 测试报告：API测试、权限测试

## SSOT Backfill
- Backfill Facts:
  - 客户数据模型需包含：基本信息、扩展属性、标签、评分字段
  - 评分算法权重参数需可配置
  - 权限模型需与 VS-AUTH-001 保持一致

## GOAL_COVERAGE + 注释指引
- primary_us: US-CUST-001
- source_us: US-CUST-001, US-CUST-002
- sc_ref: SC-CUST-001
- (optional) source_vs: VS-CUST-001
- (optional) upstream_us: US-AUTH-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - Backend: `backend/app/api/v1/customer.py`, `backend/app/models/customer.py`, `backend/app/services/customer_service.py`
  - Frontend: `frontend/src/pages/customer/CustomerList.tsx`, `frontend/src/pages/customer/CustomerDetail.tsx`
  - Tests: `backend/tests/test_customer.py`

- Canonical Block (Single-goal):
  ```python
  # GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
  # primary_us: US-CUST-001
  # source_us: US-CUST-001, US-CUST-002
  # sc_ref: SC-CUST-001
  # ac_ref: AC-CUST-001, AC-CUST-002, AC-CUST-003, AC-CUST-004
  # slice_id: VS-CUST-001
  # confidence: {{CONFIDENCE}}
  ```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-CUST-001/exec_spec_sub_plan.md`
- US_LIST: US-CUST-001, US-CUST-002
- AC_LIST: AC-CUST-001, AC-CUST-002, AC-CUST-003, AC-CUST-004
- GOAL_ID: GOAL-CUST-001
- SC_REF: SC-CUST-001
- SLICE_ID: VS-CUST-001
- TARGET_FILES:
  - `backend/app/api/v1/customer.py`
  - `backend/app/models/customer.py`
  - `backend/app/services/customer_service.py`
  - `backend/app/services/customer_scoring.py`
  - `frontend/src/pages/customer/CustomerList.tsx`
  - `frontend/src/pages/customer/CustomerDetail.tsx`
  - `frontend/src/components/customer/CustomerTimeline.tsx`
  - `backend/tests/test_customer.py`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明"复用系统端口/外部配置"，不要自造变量）
- Reference: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`
- Policy Notes: NO_DEDICATED_PORTS - 复用项目统一端口配置（backend: 8000, frontend: 3000）
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | DATABASE_URL | 复用项目统一配置 | 连接 PostgreSQL CRM 数据库 |
  | REDIS_URL | 复用项目统一配置 | 用于评分缓存和会话 |
  | JWT_SECRET | 复用 VS-AUTH-001 配置 | 认证鉴权依赖 |
  | KIMI_API_KEY | 按需使用 | AI评分增强功能预留 |
  | LOG_DIR | 复用项目统一配置 | 日志输出目录 |
  | AGENT_ID | 运行时动态分配 | 当前执行代理标识 |
  | NO_DEDICATED_PORTS | 复用系统端口 | backend:8000, frontend:3000 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：YES (涉及多个模块聚合)
- `>800` 必须分拆：NO

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：
  - 检查当前工作区是否有未提交变更
  - 如有，创建 commit: `git add . && git commit -m "wip: VS-CUST-001 pre-start checkpoint"`
- 既有实现 delta 自检（DRY 守卫）：
  - 搜索现有客户相关代码：`find . -name "*.py" -exec grep -l "customer" {} \;`
  - 对比现有实现与需求差异
  - 如无差异，标记 `NO_DELTA` 并记录证据
  - 如有差异，列出保留/新增/移除差值，写入 Dashboard/work_items
- Dashboard Start 记录：
  - 更新 `_exec_specs/_current/_iteration_control/status_dashboard.md`
  - 标记 VS-CUST-001 状态为 IN_PROGRESS

## Round 计划
- Round 1: 数据模型设计 + 客户CRUD API 实现
  - 设计 Customer, CustomerFollowUp 数据模型
  - 实现客户创建、查询、更新、删除 API
  - 编写基础单元测试
- Round 2: 客户列表页 + 详情页前端
  - 实现客户列表页（表格、筛选、分页）
  - 实现客户详情页框架
  - 联调前后端
- Round 3: 360°视图 - 跟进历史时间轴
  - 实现跟进记录模型和API
  - 实现时间轴组件
  - 验证 AC-CUST-002
- Round 4: AI客户评分算法
  - 实现 RFM 评分算法
  - 实现 S/A/B/C 分级逻辑
  - 实现定时任务和实时触发
  - 验证 AC-CUST-003, AC-CUST-004
- Round 5: 数据权限隔离
  - 实现行级权限控制（销售/主管/高管）
  - 实现权限中间件
  - 验证权限场景
- Round 6: 集成测试 + 优化 + Evidence 收集
  - 端到端测试
  - 性能优化
  - 生成测试报告和 Evidence

## 交付工件 × Evidence（推荐，初始预期）
- 后端代码 → `backend/app/api/v1/customer.py`, `backend/app/models/customer.py`
- 前端代码 → `frontend/src/pages/customer/*.tsx`
- 测试代码 → `backend/tests/test_customer.py`
- API 文档 → 自动生成 OpenAPI/Swagger
- 测试报告 → `exec_evidence.md` 中的测试截图和覆盖率
- 权限矩阵表 → `exec_evidence.md` 中的权限验证记录

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 
  - 更新 `_exec_specs/_current/_iteration_control/status_dashboard.md`
  - 标记 VS-CUST-001 状态为 COMPLETED
  - 记录实际完成 rounds 数
- TESTS: 
  - 单元测试覆盖率 ≥ 70%
  - 所有 AC 测试通过
  - 权限测试矩阵完整
- EVIDENCE: 
  - 更新 `exec_evidence.md` 记录所有交付工件
  - 附测试截图、覆盖率报告
- TRACEABILITY: 
  - 所有核心文件头部添加 GOAL/TRACE block
  - 关键函数添加 `# US-CUST-001`, `# AC-CUST-001` 等注释
  - 在 `exec_evidence.md` 中记录 traceability 验证结果
- NEXT: 
  - 通知 Integration SubPlan 客户管理已完成
  - 准备与 VS-QUOT-001（报价）、VS-SALE-001（销售流程）集成
