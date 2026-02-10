# ExecSpecMasterDashboard.md

## Progress Snapshot（唯一实时更新区）

### Current Status — Phase C completed
Evidence: Phase A (WS00-WS03) completed; WS04 QUOT completed (PDF/分享/版本对比 + tests, evidence report in `_exec_specs/_current/_reports/WS04_QUOT_evidence.md`); backend tests 245/245 passed (2026-02-10); WS02/WS03 async test infra resolved; WS05 SALE completed (tests + report `_exec_specs/_current/_reports/WS05_SALE_test_evidence_2026-02-08.md`); WS08 REPT completed (tests + report `_exec_specs/_current/_reports/WS08_REPT_test_evidence_2026-02-08.md`); WS09 MOBILE completed (tests + report `_exec_specs/_current/_reports/WS09_MOBILE_test_evidence_2026-02-08.md`); WS10 INTEGRATION_PHASE1 completed (integration tests + report `_exec_specs/_current/_reports/WS10_INTEGRATION_PHASE1_evidence_2026-02-09.md`); WS11 INTEGRATION_FINAL completed (full regression + E2E, report `_exec_specs/_current/_reports/WS11_INTEGRATION_FINAL_evidence_2026-02-08.md`, coverage 71% ≥ 70 target); 2026-02-10 补齐 AUTH/CUST/PROD/FIN/RISK exec evidence + PROD AC + 风控/财务前端测试; RISK 17/17 & FIN 21/21 backend tests (2026-02-10); 清理 datetime.utcnow + Pydantic Config 警告并复跑相关用例; 前端全量测试 9/9 passed + lint/type-check 通过 (2026-02-10)
Blocker: N/A; Next: Handoff / Ops

## Inspection Summary
- Gate A/B/C: PASS ✅（详见下方 Inspection Summary）
- Major gaps: NONE
- TODO/Triage: NONE
- HITL: NONE

### Drift Convergence (INTEGRATION_PHASE1) — Status: completed ✅
Evidence: `_exec_specs/_current/_reports/WS10_INTEGRATION_PHASE1_evidence_2026-02-09.md`
Summary:
  - Total: 0 drift items
  - Dependency: 0, Layout: 0, Decision: 0
  - Critical: 0 (HITL)
Next: Handoff / Ops + coverage uplift backlog

## Runtime Variables（Session 4 控制面板）
> SSOT: `spec/verification/aictxt.md` (AICTXT-001) § Config Contract (Env Vars); Keys mirror Constraints 表（含 `NO_DEDICATED_PORTS`）。LOCKED: true

- EFFECTIVE_POLICY:
  - cadence: 3 (每3个slice后集成检查点)
  - rigor: L1-STREAMLINED (快速迭代，聚焦核心价值)
  - coverage: 70/20/10 (单元70%/集成20%/E2E10%)
  - deliverable: Working software + Test evidence
- Policy Notes (from AICTXT): 
  - 端口范围: Dev/Test 使用 8000-8100
  - 非阻塞启动: 长驻服务使用 supervisord/systemd
  - 运行期注入: 通过 .env 或环境变量，禁止硬编码

Policy Actions Table:
| AICTXT Key | Action | Rationale / Evidence |
|------------|--------|----------------------|
| DATABASE_URL | 运行期注入 | 敏感信息，禁止提交 |
| REDIS_URL | 运行期注入 | 环境差异 |
| JWT_SECRET | 运行期注入 | 敏感信息，按环境区分 |
| KIMI_API_KEY | Mock (Dev/Test) | 避免真实调用，降低依赖 |

## SubPlan 索引/追踪（静态映射 + 引用 Progress Snapshot）
| WS | 文件 | 类型 | Phase | Snapshot 引用 |
|----|------|------|-------|---------------|
| WS00 | `_subplans_non_slice/ExecSpecSubPlan_00_INFRASTRUCTURE.md` | INFRASTRUCTURE | A | PS |
| WS01 | `_subplans_slices/VS-AUTH-001/exec_spec_sub_plan.md` | Slice | A | PS |
| WS02 | `_subplans_slices/VS-CUST-001/exec_spec_sub_plan.md` | Slice | A | PS |
| WS03 | `_subplans_slices/VS-PROD-001/exec_spec_sub_plan.md` | Slice | A | PS |
| WS04 | `_subplans_slices/VS-QUOT-001/exec_spec_sub_plan.md` | Slice | B | PS |
| WS05 | `_subplans_slices/VS-SALE-001/exec_spec_sub_plan.md` | Slice | B | PS |
| WS06 | `_subplans_slices/VS-RISK-001/exec_spec_sub_plan.md` | Slice | B | PS |
| WS07 | `_subplans_slices/VS-FIN-001/exec_spec_sub_plan.md` | Slice | B | PS |
| WS08 | `_subplans_slices/VS-REPT-001/exec_spec_sub_plan.md` | Slice | C | PS |
| WS09 | `_subplans_slices/VS-MOBILE-001/exec_spec_sub_plan.md` | Slice | C | PS |
| WS10 | `_subplans_non_slice/ExecSpecSubPlan_10_INTEGRATION_PHASE1.md` | INTEGRATION | A-B | PS |
| WS11 | `_subplans_non_slice/ExecSpecSubPlan_11_INTEGRATION_FINAL.md` | INTEGRATION_FINAL | C | PS |

## GOAL_STATUS
| GOAL | assigned_subplan | Status | Evidence |
|------|------------------|--------|----------|
| GOAL-AUTH-001 | `_subplans_slices/VS-AUTH-001/` | completed ✅ | 20/20 tests, 73% coverage |
| GOAL-CUST-001 | `_subplans_slices/VS-CUST-001/` | completed ✅ | backend tests 209/209 passed; async test infra fixed |
| GOAL-PROD-001 | `_subplans_slices/VS-PROD-001/` | completed ✅ | backend tests 209/209 passed; async test infra fixed |
| GOAL-QUOT-001 | `_subplans_slices/VS-QUOT-001/` | completed ✅ | Tests: pricing_engine + quote_utils; PDF sample |
| GOAL-SALE-001 | `_subplans_slices/VS-SALE-001/` | completed ✅ | Tests + report `_exec_specs/_current/_reports/WS05_SALE_test_evidence_2026-02-08.md` |
| GOAL-RISK-001 | `_subplans_slices/VS-RISK-001/` | completed ✅ | 后端 17/17 + 前端 1/1 (2026-02-10)，exec_evidence 完整 |
| GOAL-FIN-001 | `_subplans_slices/VS-FIN-001/` | completed ✅ | 后端 21/21 + 前端 1/1 (2026-02-10)，exec_evidence 完整 |
| GOAL-REPT-001 | `_subplans_slices/VS-REPT-001/` | completed ✅ | Tests + report `_exec_specs/_current/_reports/WS08_REPT_test_evidence_2026-02-08.md` |
| GOAL-MOBILE-001 | `_subplans_slices/VS-MOBILE-001/` | completed ✅ | Tests + report `_exec_specs/_current/_reports/WS09_MOBILE_test_evidence_2026-02-08.md` |

## Verification Assets / Metrics（可选扩展）
- Tests ready: backend 245/245 passed (2026-02-10); AUTH 20/20; QUOT 17/17; WS05 10/10; WS08 5/5; RISK 17/17 (2026-02-10); FIN 21/21 (2026-02-10); FE 9/9 passed + lint/type-check OK (2026-02-10); WS11 E2E + workflows
- Coverage trend: overall 71% (meets 70 target)
- Evidence pointer: See Progress Snapshot
- Tech debt: NONE (async 测试基础设施已修复，CUST/PROD)

## SubPlan Coverage Check
| SubPlan | GOAL | primary_us | sc_ref | 覆盖状态 | 缺口说明 | 修复动作 | 状态 |
|---------|------|------------|--------|----------|----------|----------|------|
| WS00_INFRASTRUCTURE | STRUCT-001, AICTXT-001 | N/A | N/A | ✅ | 无 | - | completed |
| WS01_AUTH | GOAL-AUTH-001 | US-AUTH-001 | SC-AUTH-001 | ✅ | 无 | - | completed |
| WS02_CUST | GOAL-CUST-001 | US-CUST-001,002 | SC-CUST-001 | ✅ | 无 | - | completed |
| WS03_PROD | GOAL-PROD-001 | US-PROD-001 | SC-PROD-001 | ✅ | 无 | - | completed |
| WS04_QUOT | GOAL-QUOT-001 | US-QUOT-001,002 | SC-QUOT-001 | ✅ | 无 | - | completed |
| WS05_SALE | GOAL-SALE-001 | US-SALE-001,002,003 | SC-SALE-001 | ✅ | 无 | - | completed |
| WS06_RISK | GOAL-RISK-001 | US-RISK-001,002 | SC-RISK-001 | ✅ | 前端 RiskDashboard 测试已补 | - | completed |
| WS07_FIN | GOAL-FIN-001 | US-FIN-001,002 | SC-FIN-001 | ✅ | 前端 FinanceDashboard 测试已补 | - | completed |
| WS08_REPT | GOAL-REPT-001 | US-REPT-001,002 | SC-REPT-001 | ✅ | 无 | - | completed |
| WS09_MOBILE | GOAL-MOBILE-001 | US-MOBILE-001 | SC-MOBILE-001 | ✅ | 无 | - | completed |
| WS10_INTEGRATION_PHASE1 | N/A | N/A | N/A | ✅ | 集成测试已补齐 (AUTH/CUST/PROD) | - | completed |
| WS11_INTEGRATION_FINAL | N/A | N/A | N/A | ✅ | Coverage 71% (≥70) | - | completed |

## Inspection Summary
- Gate A (Planning 工件完整性): ✅ PASS
  - SubPlan 文件集完整: 12/12
  - MasterPlan 索引完整: ✅
  - Dashboard SubPlan 追踪区已登记: ✅
  - MasterConstraints 环境配置就绪: ✅
- Gate B (文档巡检): ✅ PASS
  - I1-权威位置唯一性: ✅
  - I2-完整性: ✅ 12 种 artifact 类型齐全
  - I4-追溯链完整性: ✅
  - 命名规范: ✅
- Major gaps: NONE
- TODO/Triage: 无阻塞性缺口
- HITL: NONE

## Progress Snapshot（详细历史记录）

### Step 6/14 — Status: completed
Evidence: Dashboard framework generated (2026-02-06); Blocker: N/A; Next: Step 7 - Compile MasterPlan

### Step 11/14 — Status: completed
Evidence: Dashboard full version generated (2026-02-06); SubPlans: 12/12; Blocker: N/A; Next: Step 12 - Evidence

### Step 14/14 — Status: completed
Evidence: Git commit 2898791; Blocker: N/A; Next: Post-Compile Inspect

### Post-Compile Inspect — Status: PASS ✅
Evidence: 7/7 Gates passed (2026-02-06); Blocker: N/A; Next: Proceed to Session 4 (Start SubPlan_00_INFRASTRUCTURE)

### WS00_INFRASTRUCTURE — Status: completed ✅ [FULLY VERIFIED]
Evidence: 
  - Git commits: 57b81c5 (基础) + 5897441 (完善)
  - 后端结构: backend/app/{api,core,models,services,tests}/
  - 前端结构: frontend/src/{components,pages,services,utils}/
  - 配置文件: .env, .env.example, docker-compose.yml
  - 数据库: SQLAlchemy 2.0 + Alembic + PostgreSQL/Redis
  - 测试: backend 7 tests (4 passed, 3 skipped), frontend 2 tests passed
  - 工具: Makefile (项目级+模块级)
  - 文档: README.md
  - 覆盖率: 88%
  - Traceability: STRUCT-001, AICTXT-001
Blocker: N/A; Next: WS01_AUTH (VS-AUTH-001)

### WS01_AUTH (VS-AUTH-001) — Status: completed ✅
Evidence: 
  - Rounds 1-4: Git commits ca2de29 -> fa55a4b
  - Tests: 20/20 passed (100%)
  - Coverage: 73%
  - Features:
    * SMS验证码登录 (5分钟过期, 60秒冷却, 5次锁定)
    * JWT Token (Access 15分钟, Refresh 7天)
    * Token自动刷新
    * RBAC权限控制 (角色+权限检查)
    * 微信OAuth占位
    * 审计日志
    * 安全加固 (XSS防护, 输入验证)
  - AC覆盖: AC-AUTH-001~004
  - Traceability: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
Blocker: N/A; Next: WS02_CUST (客户管理模块)

### WS02_CUST (VS-CUST-001) — Status: completed with tech debt ✅
Evidence: 
  - Round 1: Git commits f57fb8d, 0db0d75, d64683b
  - 数据模型: Customer, FollowUpRecord ✅
  - CRUD API: 创建/查询/更新/删除 ✅
  - 服务层: CustomerService ✅
  - 自动化测试: 5/10 passed (简化测试通过, async测试需修复)
  - 手动测试: 服务层功能完整 ✅ (TECH_DEBT_TESTING.md)
  - 技术债务: 异步测试基础设施 (文档化, 计划本周修复)
Blocker: None (tech debt documented); Next: WS03_PROD

### WS03_PROD (VS-PROD-001) — Status: completed with tech debt ✅
Evidence: 
  - Round 1: Git commit 6089c79, c66e0f0
  - 数据模型: Product, ProductCategory, ProductVersion ✅
  - CRUD API: 产品/分类 创建/查询/更新/删除 ✅
  - 权限控制: 管理员编辑, 销售只读 ✅
  - 分类树: 物化路径实现 ✅
  - 自动化测试: 6/17 passed (技术债务: 异步DB测试)
  - 手动测试: 服务层功能完整 ✅ (TECH_DEBT_TESTING.md)
  - 核心功能覆盖: AC-PROD-001~004
Blocker: None (tech debt documented); Next: WS04_QUOT (报价模块)

### WS04_QUOT (VS-QUOT-001) — Status: completed ✅
Evidence:
  - Git commits: 593f642 (后端), 826f8d6 (前端), 8dfa429 (路由修复), d5a53a3 (前端Drawer+Modal)
  - DRY Guard: 完成 — Models/API/Service 已有, PricingEngine+Tests 为 NEW
  - Round 1 (Models): ✅ Quote, QuoteItem, QuoteTemplate, QuoteApproval (+ share_token/parent_quote_id)
  - Round 2 (Pricing Engine): ✅ pricing_engine.py
    * 四种计费模型: one_time/subscription/usage_based/hybrid (AC-QUOT-001~004)
    * 阶梯定价 (PriceTier), 批量折扣 (DiscountRule), 封顶金额
    * 混合模式分别计算各组件
  - Round 3 (Quote Service): ✅ quote_service.py (版本链路 + 分享/过期处理)
  - Round 4 (API): ✅ quoting.py (PDF/分享/版本 endpoints)
  - Round 5 (Frontend): ✅ QuoteList.tsx (PDF/分享/版本对比) + QuoteShare.tsx (公开分享页)
  - Round 6 (Tests): ✅ test_pricing_engine.py + test_quote_utils.py — 17/17 passed
  - PDF Sample: `_exec_specs/_current/_reports/WS04_QUOT_sample_quote.pdf`
  - Evidence Report: `_exec_specs/_current/_reports/WS04_QUOT_evidence.md`
Blocker: None; Next: WS05_SALE

### WS05_SALE (VS-SALE-001) — Status: in_progress (~70%)
Evidence:
  - Git commits: 944c0f0 (后端订单), 02d98c3 (前端订单), 5f2d10c (商机/漏斗/预测/提醒)
  - 注意: 实际实现的是"订单管理"而非完整"销售漏斗"
  - 订单模型: Order, OrderItem, Payment ✅
  - 订单 API: CRUD + workflow (confirm→process→ship→deliver→complete) ✅
  - DRY Guard: NEW_IMPLEMENTATION（opportunity/funnel/AI/reminder 尚未实现）
  - 新增: 商机模型/服务/API + 漏斗/预测/提醒服务 + Sales 前端页面
Blocker: None; Next: WS05 Round 6 验收/演示/覆盖率

### WS05_SALE (VS-SALE-001) — Status: completed ✅
Evidence:
  - Git commit: a89c014 (opportunity persistence + service/API tests)
  - Tests: 10 passed (backend/tests/test_opportunity.py, backend/tests/test_opportunity_api.py)
  - Coverage: core services >= 86% (see `_exec_specs/_current/_reports/WS05_SALE_test_evidence_2026-02-08.md`)
  - Evidence: `_exec_specs/_current/_subplans_slices/VS-SALE-001/exec_evidence.md`
Blocker: None; Next: WS09_MOBILE (VS-MOBILE-001)

### Preflight (Session 4) — Status: PASS
Evidence: PF-0..PF-3 PASS (2026-02-08); Git clean; HEAD 9baa1be
Blocker: None; Next: Proceed: VS-SALE-001 (Round 1)

### WS02/WS03 — Status: completed ✅ (tech debt closed)
Evidence:
  - Git commit: 9297f08 (auth/test infra + order/product/report fixes)
  - Backend tests 209/209 passed (2026-02-08)
  - Report: `_exec_specs/_current/_reports/WS04_backend_tests_2026-02-08.md`
  - Async test infra stabilized; customer/product contract tests now pass
Blocker: None; Next: WS05_SALE (VS-SALE-001)

### Carryover (pre-WS05) — Status: completed
Evidence: Git commit 252aa6c (remove PROJECT_IMPROVEMENTS.md)
Blocker: N/A; Next: WS05_SALE (VS-SALE-001)
  - 漏斗分析: SalesFunnelAnalytics 服务 + API ✅
  - 前端: OrderList.tsx ⚠️ (按钮无功能), AnalyticsDashboard 有漏斗展示
  - 缺口: 独立 Opportunity 模型, 阶段历史追踪, AI 预测, 提醒系统, 商机看板前端
Blocker: None; Next: 评估是否需要独立 Opportunity 模型

### WS06_RISK (VS-RISK-001) — Status: completed (tech debt) ✅
Evidence:
  - 数据模型: CustomerHealthScore, RiskAlert, RiskRule ✅
  - 服务层: HealthScoreService, AlertService ✅
  - API: 12 endpoints (健康度评分/预警/检测/仪表盘/账龄) ✅
  - 测试: test_risk.py ✅
  - 前端: RiskDashboard.tsx ✅ (Git: 0ceb9a5)
    * KPI 卡片 (活跃预警/高风险/近24h/平均健康分)
    * 健康度分布 + 预警级别分布
    * 预警列表 (确认/解决操作)
    * 风险客户列表 (健康评分进度条)
    * 运行风险检测按钮
  - Tech debt: 已补前端测试
Blocker: None; Next: 补前端测试

### WS07_FIN (VS-FIN-001) — Status: completed (tech debt) ✅
Evidence:
  - 数据模型: ReceivableAging, CollectionTask, CollectionReminder ✅
  - 服务层: ReceivableService, CollectionService ✅
  - API: 13 endpoints (应收账龄/客户维度/销售维度/计划vs实际/预测/催收任务/提醒) ✅
  - 测试: test_finance.py ✅
  - 前端: FinanceDashboard.tsx ✅ (Git: 0ceb9a5)
    * KPI 卡片 (应收总额/逾期金额/催收任务/回款率)
    * 账龄分析桶 (按时间段分布)
    * 催收任务列表 (优先级/状态/到期日)
  - Tech debt: 已补前端测试
Blocker: None; Next: 补前端测试

### WS08_REPT (VS-REPT-001) — Status: completed ✅
Evidence:
  - Git commits: c5d2830 (后端), 61f9b4b (前端), d77abbf (AI 洞察 + 排行榜 + 雷达图)
  - 服务层: ReportService, SalesFunnelAnalytics, CustomerAnalytics, ProductAnalytics ✅
  - 新增: ExecutiveInsightService（KPI + AI 洞察 + 排行榜 + 雷达）✅
  - API: dashboard 扩展 + leaderboard + ability ✅
  - 前端: AnalyticsDashboard.tsx ✅ (KPI + 洞察 + 排行榜 + 雷达图 + 响应式)
  - 测试: test_rept_insights.py + test_rept_api.py ✅ (5 passed)
  - Evidence: `_exec_specs/_current/_reports/WS08_REPT_test_evidence_2026-02-08.md`
Blocker: None; Next: WS09_MOBILE (VS-MOBILE-001)

### WS10_INTEGRATION_PHASE1 — Status: completed ✅
Evidence:
  - DRY Guard Delta: Keep=existing AUTH/CUST/PROD APIs + tests; Add=backend/app/integration/routes.py + backend/tests/integration/test_phase1.py; Remove=NONE
  - Integration tests: `backend/venv/bin/python -m pytest backend/tests/integration -v` (1 passed)
  - API contract checks (AUTH/CUST/PROD): `backend/venv/bin/python -m pytest backend/tests/test_auth.py backend/tests/test_customer_simple.py backend/tests/test_product.py -v` (40 passed)
  - Report: `_exec_specs/_current/_reports/WS10_INTEGRATION_PHASE1_evidence_2026-02-09.md`
  - Note: Previously deferred; now executed and closed
Blocker: None; Next: Handoff / Ops + coverage uplift backlog

### WS11_INTEGRATION_FINAL — Status: completed ✅
Evidence:
  - Full regression: backend 228/228 passed (2026-02-08); rerun 229/229 passed (2026-02-09); coverage uplift 237/237 passed (2026-02-09)
  - Frontend: test + lint + type-check passed; Playwright E2E passed
  - Report: `_exec_specs/_current/_reports/WS11_INTEGRATION_FINAL_evidence_2026-02-08.md`
  - Coverage: 71% (≥70 target)
Blocker: None; Next: Handoff / Ops

### Preflight (Session 4 Resume) — Status: PASS ✅
Evidence: PF-0..PF-3 pass; git clean; 2026-02-09
Blocker: None; Next: Proceed: ExecSpecSubPlan_10_INTEGRATION_PHASE1.md (Round 1)

## Progress Notes
- 2026-02-06 — ExecSpec 编译启动 (Step 0-6 completed)（Evidence: Build_Exec_Spec_Plans.md）
- 2026-02-06 — Step 8 completed: 12 SubPlans generated（Evidence: _exec_specs/_current/_subplans_*）
- 2026-02-06 — Step 9-11 completed: Coverage check passed, Dashboard finalized
- 2026-02-07 — WS04_QUOT 后端实现 (Git: 593f642, 826f8d6) — Dashboard 未同步
- 2026-02-07 — WS05 订单模块实现 (Git: 944c0f0, 02d98c3) — Dashboard 未同步, WS 编号与 MasterPlan 不一致
- 2026-02-07 — WS06 分析模块实现 (Git: c5d2830, 61f9b4b) — Dashboard 未同步, 实际对应 WS08_REPT
- 2026-02-07 — 日志系统+种子数据+诊断 (Git: d7169d2)
- 2026-02-07 — 路由前缀修复 (Git: 8dfa429)
- 2026-02-08 — ⚠️ 状态同步: 发现 WS04-WS08 代码已实现但 Dashboard 未更新, 补录实际进度
- 2026-02-08 — Bug fixes: analyticsApi 双前缀, timezone import, select import, User model dict, status mapping (Git: b0267ee)
- 2026-02-08 — 启动脚本重写 + 种子数据脚本(seed-前缀) + 客户详情 Drawer + 产品 lazy loading 修复
- 2026-02-08 — 创建缺失数据库表 (orders, order_items, payments, finance, risk tables)
- 2026-02-08 — HITL: WS10 集成验证旁路，合并到 INTEGRATION_FINAL；继续 WS04 QUOT 补 PDF/分享/版本对比
- 2026-02-08 — WS04_QUOT 前端补齐：PDF导出/分享链接/版本对比UI + 公共分享页（待验证）
- 2026-02-08 — WS04_QUOT 完结：PDF/分享/版本对比验证完毕；tests 17 passed；evidence report + sample PDF
- 2026-02-08 — WS08_REPT 完结：AI 洞察 + 排行榜 + 雷达图 + tests 5 passed (Git: d77abbf)
- 2026-02-09 — WS10_INTEGRATION_PHASE1 完结：集成测试 + API契约校验 (Report: `_exec_specs/_current/_reports/WS10_INTEGRATION_PHASE1_evidence_2026-02-09.md`)
- 2026-02-09 — Backend 全量回归重跑：229/229 passed，Coverage 65% (仍低于70%)
- 2026-02-09 — Coverage uplift 完成：新增 Finance/Risk 服务层测试；Backend 237/237 passed，Coverage 71%
- 2026-02-10 — 全量后端测试 245/245 passed；清理 PytestReturnNotNone warning
- 2026-02-10 — 前端全量测试 9/9 passed，lint/type-check 通过
- 2026-02-10 — 补齐 PROD AC 文档 + AUTH/CUST/PROD exec_evidence；新增 FinanceDashboard 前端测试；Login 生物识别模拟；产品列表显示版本
