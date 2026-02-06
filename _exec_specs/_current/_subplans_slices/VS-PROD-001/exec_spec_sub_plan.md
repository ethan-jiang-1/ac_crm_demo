# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-PROD-001

## 元信息
- Summary: 实现产品目录管理 - 包含多品类软件产品管理、版本管理、基础定价
- Confidence Threshold: 0.80
- SubPlan Type: SLICE
- Primary Goal: GOAL-PROD-001
- Slice ID: VS-PROD-001
- Estimated Rounds: 4-5

## 📚 必读文档
- `spec/verification/VS-PROD-001/goal.md` (GOAL-PROD-001 定义)
- `spec/verification/VS-PROD-001/sc.md` (SC-PROD-001 场景集合)
- `spec/requirements/user_stories_prod.md` (US-PROD-001)
- `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`

## Goal（目标）
- What: 实现产品目录管理功能，包括产品CRUD、多级分类、版本管理、基础定价、上下架控制
- Why: 统一管理多品类软件产品信息，为销售提供准确的产品查询和推荐能力
- Boundary / Out of Scope: 
  - 不包含客户专属报价（由 VS-QUOT-001 覆盖）
  - 不包含产品库存管理（属于 ERP 范畴）
  - 不包含产品图片资源管理（使用外部CDN链接）

## Strategy（手段）
- Strategy Summary: 
  1. 设计产品数据模型（基本信息、分类、属性、定价）
  2. 设计产品分类树形结构
  3. 实现产品版本管理（版本号、变更记录）
  4. 实现产品CRUD API（管理员权限）
  5. 实现产品查询API（销售权限，仅上架产品）
  6. 实现产品管理后台界面
  7. 实现产品选择器组件（供销售使用）
- Key Decisions / Constraints:
  - 产品分类使用嵌套集模型或物化路径模型支持树形结构
  - 产品属性使用 JSONB 灵活存储不同品类属性
  - 版本管理采用快照模式（每个版本独立记录）
  - 收费模型字段预留：一次性购买、订阅制、按量计费
- Integration Points:
  - 依赖 VS-AUTH-001 的登录认证和权限管理
  - 供 VS-QUOT-001（报价）调用获取产品信息
  - 供 VS-SALE-001（销售流程）调用选择产品

### Shared Decisions Impact
- Impact: NONE
- Decision Requests: N/A
- Risks & Recovery Signals:
  - 分类树查询性能风险：若分类层级深且数据量大，需优化索引或引入缓存
  - 产品数据一致性风险：版本更新时需确保引用该产品的报价单不受影响

## Acceptance（验收）
- DoD (Pass):
  - 产品CRUD功能正常（管理员）
  - 多级分类树查询正常
  - 产品版本管理正常
  - 产品上下架控制生效
  - 销售端只能看到上架产品
  - 分类树查询性能 < 500ms
  - 单元测试覆盖率 ≥ 70%
- Failure Signals:
  - 产品创建/更新失败
  - 分类树显示异常或循环引用
  - 下架产品仍能被销售看到
  - 查询性能超过 500ms
- Evidence Shape: 
  - 测试报告（截图 + 覆盖率数据）
  - API测试用例及结果
  - 性能测试截图

## User Story (expanded)
- Source: `spec/requirements/user_stories_prod.md`
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.

---
id: US-PROD-001
sn: PROD
---

## US-PROD-001: 多品类产品管理

**业务背景**：
公司销售多品类软件产品（标准化软件、硬件设备、定制开发服务），产品信息分散管理导致销售无法及时了解最新产品动态，影响报价准确性。

**As a** 产品经理/管理员  
**I want** 维护软件产品目录（含软件、硬件、服务、定制开发）  
**So that** 销售团队统一了解和推荐产品

**INVEST 六维度评估**：
- **Independent（独立）**: 产品管理功能相对独立
- **Negotiable（可协商）**: 产品属性和分类可灵活配置
- **Valuable（有价值）**: 统一产品信息源，减少信息不同步
- **Estimable（可估算）**: 规模 M，2周左右
- **Small（小）**: 标准管理功能
- **Testable（可测试）**: （AC待补充）

**规模**: M  
**依赖**: 无  
**相关 AC**: （待补充）

---

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_prod.md` (文件待补充)
- NOTE: 当前基于 goal.md 和 sc.md 中的 DoD/AC 推导，待正式 AC 文件补充后更新
- Snapshot (基于 Goal/SC 推导的临时 AC):
  1. **AC-PROD-001**: 产品基本CRUD
     - **Given** 管理员已登录并有产品管理权限
     - **When** 填写产品信息（名称、分类、价格）并提交
     - **Then** 系统应创建新产品记录
     - **And** 产品应在列表中可见
  2. **AC-PROD-002**: 多级分类支持
     - **Given** 产品分类已配置多级结构
     - **When** 查询产品分类树
     - **Then** 系统应返回完整的树形结构
     - **And** 应支持按分类筛选产品
  3. **AC-PROD-003**: 产品上下架
     - **Given** 管理员在产品管理页面
     - **When** 切换产品状态为"下架"
     - **Then** 产品状态应更新为inactive
     - **And** 销售端不再显示该产品
  4. **AC-PROD-004**: 版本管理
     - **Given** 产品已有多个版本
     - **When** 查看产品详情
     - **Then** 应显示版本历史
     - **And** 应支持查看历史版本详情

## Scenario Collection (expanded)
- Source: `spec/verification/VS-PROD-001/sc.md` (SC-PROD-001)
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.

---
id: SC-PROD-001
sn: PROD
slice_id: VS-PROD-001
primary_us: US-PROD-001
source_us:
  - US-PROD-001
---

# Scenario Collection - 产品目录管理场景

> **对应 GOAL**: [GOAL-PROD-001](./goal.md)  
> **主 US**: US-PROD-001

---

## Scenarios

### Scenario: 管理员创建新产品

**Given** 管理员已登录并有产品管理权限  
**When** 填写产品信息（名称、分类、价格）并提交  
**Then** 系统应创建新产品记录  
**And** 产品应在列表中可见

---

### Scenario: 销售查询产品目录

**Given** 销售已登录  
**When** 访问产品列表页面  
**Then** 系统应展示所有上架产品  
**And** 应支持按分类筛选

---

### Scenario: 产品上下架

**Given** 管理员在产品管理页面  
**When** 切换产品状态为"下架"  
**Then** 产品状态应更新为inactive  
**And** 销售端不再显示该产品

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 支持多级产品分类 | 销售查询产品目录 |
| 产品属性管理 | 管理员创建新产品 |
| 产品上下架管理 | 产品上下架 |

---

## Runnable Demo Gate
- Run: 
  1. 启动后端服务 `uvicorn main:app --reload`
  2. 启动前端 `npm run dev`
  3. 登录管理员账号
  4. 访问产品管理页，创建新产品
  5. 配置多级分类
  6. 切换产品上下架状态
  7. 登录销售账号，验证只能看到上架产品
- Observe: 
  - 产品CRUD操作响应正常
  - 分类树显示正确
  - 上下架状态切换生效
  - 销售端产品列表过滤正确
- Evidence: 
  - 截图：产品管理页、分类树、产品列表
  - 录屏：完整操作流程
  - 性能测试：分类树查询时间 < 500ms

## SSOT Backfill
- Backfill Facts:
  - 产品数据模型需包含：基本信息、分类ID、属性JSON、定价信息、状态
  - 分类表需支持树形结构（parent_id 或 nested set）
  - 版本管理需记录：版本号、变更内容、生效时间、操作人

## GOAL_COVERAGE + 注释指引
- primary_us: US-PROD-001
- source_us: US-PROD-001
- sc_ref: SC-PROD-001
- (optional) source_vs: VS-PROD-001
- (optional) upstream_us: 无

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - Backend: `backend/app/api/v1/product.py`, `backend/app/models/product.py`, `backend/app/services/product_service.py`
  - Frontend: `frontend/src/pages/product/ProductAdmin.tsx`, `frontend/src/components/product/ProductSelector.tsx`
  - Tests: `backend/tests/test_product.py`

- Canonical Block (Single-goal):
  ```python
  # GOAL/TRACE: GOAL-PROD-001 | VS-PROD-001
  # primary_us: US-PROD-001
  # source_us: US-PROD-001
  # sc_ref: SC-PROD-001
  # ac_ref: AC-PROD-001, AC-PROD-002, AC-PROD-003, AC-PROD-004
  # slice_id: VS-PROD-001
  # confidence: {{CONFIDENCE}}
  ```

### Traceability Contract (Required)
- SUBPLAN_REF: `_exec_specs/_current/_subplans_slices/VS-PROD-001/exec_spec_sub_plan.md`
- US_LIST: US-PROD-001
- AC_LIST: AC-PROD-001, AC-PROD-002, AC-PROD-003, AC-PROD-004
- GOAL_ID: GOAL-PROD-001
- SC_REF: SC-PROD-001
- SLICE_ID: VS-PROD-001
- TARGET_FILES:
  - `backend/app/api/v1/product.py`
  - `backend/app/models/product.py`
  - `backend/app/models/product_category.py`
  - `backend/app/services/product_service.py`
  - `frontend/src/pages/product/ProductAdmin.tsx`
  - `frontend/src/pages/product/ProductList.tsx`
  - `frontend/src/components/product/ProductSelector.tsx`
  - `backend/tests/test_product.py`

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明"复用系统端口/外部配置"，不要自造变量）
- Reference: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`
- Policy Notes: NO_DEDICATED_PORTS - 复用项目统一端口配置（backend: 8000, frontend: 3000）
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | DATABASE_URL | 复用项目统一配置 | 连接 PostgreSQL CRM 数据库 |
  | REDIS_URL | 复用项目统一配置 | 用于产品分类缓存 |
  | JWT_SECRET | 复用 VS-AUTH-001 配置 | 认证鉴权依赖 |
  | KIMI_API_KEY | 不使用 | 本 slice 无需 AI 功能 |
  | LOG_DIR | 复用项目统一配置 | 日志输出目录 |
  | AGENT_ID | 运行时动态分配 | 当前执行代理标识 |
  | NO_DEDICATED_PORTS | 复用系统端口 | backend:8000, frontend:3000 |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：NO (标准CRUD功能)
- `>800` 必须分拆：NO

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：
  - 检查当前工作区是否有未提交变更
  - 如有，创建 commit: `git add . && git commit -m "wip: VS-PROD-001 pre-start checkpoint"`
- 既有实现 delta 自检（DRY 守卫）：
  - 搜索现有产品相关代码：`find . -name "*.py" -exec grep -l "product" {} \;`
  - 对比现有实现与需求差异
  - 如无差异，标记 `NO_DELTA` 并记录证据
  - 如有差异，列出保留/新增/移除差值，写入 Dashboard/work_items
- Dashboard Start 记录：
  - 更新 `_exec_specs/_current/_iteration_control/status_dashboard.md`
  - 标记 VS-PROD-001 状态为 IN_PROGRESS

## Round 计划
- Round 1: 数据模型设计 + 产品CRUD API 实现
  - 设计 Product, ProductCategory 数据模型
  - 实现产品创建、查询、更新、删除 API
  - 编写基础单元测试
- Round 2: 多级分类树实现
  - 实现分类树形结构存储（物化路径或嵌套集）
  - 实现分类CRUD和树查询API
  - 实现分类树组件
- Round 3: 产品管理界面 + 产品选择器
  - 实现产品管理后台界面（管理员）
  - 实现产品列表页（销售视角）
  - 实现产品选择器组件
- Round 4: 版本管理 + 上下架控制
  - 实现产品版本管理
  - 实现上下架状态控制
  - 实现权限隔离（管理员可编辑，销售只读）
- Round 5: 集成测试 + 优化 + Evidence 收集
  - 端到端测试
  - 性能优化（分类树查询 < 500ms）
  - 生成测试报告和 Evidence

## 交付工件 × Evidence（推荐，初始预期）
- 后端代码 → `backend/app/api/v1/product.py`, `backend/app/models/product.py`
- 前端代码 → `frontend/src/pages/product/*.tsx`, `frontend/src/components/product/*.tsx`
- 测试代码 → `backend/tests/test_product.py`
- API 文档 → 自动生成 OpenAPI/Swagger
- 测试报告 → `exec_evidence.md` 中的测试截图和覆盖率
- 性能测试 → 分类树查询时间截图

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 
  - 更新 `_exec_specs/_current/_iteration_control/status_dashboard.md`
  - 标记 VS-PROD-001 状态为 COMPLETED
  - 记录实际完成 rounds 数
- TESTS: 
  - 单元测试覆盖率 ≥ 70%
  - 所有 AC 测试通过
  - 分类树查询性能 < 500ms
- EVIDENCE: 
  - 更新 `exec_evidence.md` 记录所有交付工件
  - 附测试截图、覆盖率报告、性能测试结果
- TRACEABILITY: 
  - 所有核心文件头部添加 GOAL/TRACE block
  - 关键函数添加 `# US-PROD-001`, `# AC-PROD-001` 等注释
  - 在 `exec_evidence.md` 中记录 traceability 验证结果
- NEXT: 
  - 通知 Integration SubPlan 产品目录已完成
  - 准备与 VS-QUOT-001（报价）、VS-SALE-001（销售流程）集成
