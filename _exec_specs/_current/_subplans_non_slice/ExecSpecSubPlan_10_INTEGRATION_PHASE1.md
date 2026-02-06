# ExecSpecSubPlan_10_INTEGRATION_PHASE1.md

## 元信息
- Summary: Phase A 集成检查点（AUTH/CUST/PROD 集成验证）
- Confidence Threshold: HIGH
- SubPlan Type: INTEGRATION_PHASE1
- Primary Goal: N/A (集成验证)
- Estimated Rounds: 2-3
- Integration Point: After AUTH/CUST/PROD slices

## 📚 必读文档
- `spec/verification/aictxt.md` (AICTXT-001)
- MasterPlan Integration Cadence
- `_subplans_slices/VS-AUTH-001/exec_spec_sub_plan.md`
- `_subplans_slices/VS-CUST-001/exec_spec_sub_plan.md`
- `_subplans_slices/VS-PROD-001/exec_spec_sub_plan.md`

## Goal（目标）
- What: 验证 Phase A 核心域（认证/客户/产品）的集成正确性
- Why: 确保基础功能可串联使用，及早发现接口不兼容问题
- Boundary / Out of Scope:
  - 不涉及报价/销售等后续业务
  - 仅验证已完成的 slice 集成

## Strategy（手段）
- Strategy Summary: 
  - 设计跨 slice 集成测试场景
  - 验证登录 → 创建客户 → 查看产品 的完整流程
  - 检查数据一致性
- Key Decisions / Constraints:
  - 使用真实数据库（非 Mock）
  - 外部服务（短信/微信）使用 Mock
- Integration Points:
  - AUTH → CUST (登录后才能操作客户)
  - CUST → PROD (客户可查看产品)
- Risks & Recovery Signals:
  - 风险: 接口不兼容 → 恢复: 回滚到对应 slice 修复

## Acceptance（验收）
- DoD (Pass):
  - 集成测试用例全部通过
  - 跨 slice 数据流转正确
  - API 契约一致性验证通过
- Failure Signals:
  - 登录后无法创建客户
  - 客户数据无法关联到产品
- Evidence Shape:
  - 集成测试报告
  - API 契约测试结果

## Runnable Demo Gate
- Precondition (if parallel slices): Drift Convergence 清单已裁决
- Run:
  1. 用户登录获取 Token
  2. 使用 Token 创建新客户
  3. 查询产品目录
  4. 为客户创建意向（关联产品）
- Observe:
  - 所有操作返回 200/201
  - 数据正确存储到数据库
  - 关联关系正确建立
- Evidence:
  - 集成测试日志
  - 数据库查询结果

## SSOT Backfill
- Backfill Facts: 无

## Integrated Slice Snapshot (expanded)
- Source: MasterPlan SubPlan 索引
- Condensed: no
- Reason: N/A
- Key Facts:
  - VS-AUTH-001 / GOAL-AUTH-001 / US-AUTH-001 / SC-AUTH-001
  - VS-CUST-001 / GOAL-CUST-001 / US-CUST-001,US-CUST-002 / SC-CUST-001
  - VS-PROD-001 / GOAL-PROD-001 / US-PROD-001 / SC-PROD-001
- Detail Pointers: MasterPlan § SubPlan 索引

## Run Entry Snapshot (expanded)
- Source: `spec/verification/aictxt.md`
- Condensed: no
- Reason: N/A
- Key Facts:
  - 启动: `cd backend && uvicorn app.main:app --reload`
  - 测试: `pytest tests/integration/ -v`
  - 观察: 测试通过率、日志输出
- Detail Pointers: `spec/verification/aictxt.md` § Runnable Demo Contract

## Quality Gate Snapshot (expanded)
- Source: AICTXT + MasterPlan
- Condensed: no
- Reason: N/A
- Key Facts:
  - 单元测试覆盖率 ≥ 70% (每个 slice)
  - 集成测试全部通过
  - API 契约 100% 匹配
- Detail Pointers: MasterPlan § KPI plan

## GOAL_COVERAGE + 注释指引
- related_goal: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001
- related_vs: VS-AUTH-001, VS-CUST-001, VS-PROD-001

## Code Trace（Session 4）
- Core files:
  - `backend/tests/integration/test_phase1.py`
  - `backend/app/integration/routes.py`

- Canonical Block (Multi-goal):
  - GOAL: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001
  - VS: VS-AUTH-001, VS-CUST-001, VS-PROD-001

## Runtime Variables Binding（Session 4）
- Reference: Dashboard `EFFECTIVE_POLICY`
- Policy Notes (from AICTXT): 
  - Dev 环境使用本地 PostgreSQL/Redis
- Policy Actions Table:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | DATABASE_URL | 验证跨 slice 数据一致性 | 集成测试使用独立 test 数据库 |
  | REDIS_URL | 验证 Token 共享 | Session 共享 |
  | JWT_SECRET | 验证 Token 跨服务可用 | 统一密钥 |
  | LOG_DIR | 聚合日志分析 | 排查集成问题 |
  | NO_DEDICATED_PORTS | 使用 8000 范围端口 | Dev 环境 |

## Code Size Gate（Session 4）
- `>600` 评估：NO
- `>800` 必须分拆：NO

## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：检查并提交 Phase A slice 变更
- 既有实现 delta 自检（DRY 守卫）：检查 AUTH/CUST/PROD 完成状态
- Dashboard Start 记录：写入 Progress Snapshot

## Round 计划
- Round 1 (集成测试设计):
  - 设计跨 slice 测试场景
  - 编写集成测试代码
- Round 2 (集成验证):
  - 执行集成测试
  - 修复发现的问题
- Round 3 (验收与记录):
  - 生成集成测试报告
  - 更新 Dashboard

## 交付工件 × Evidence
- 集成测试代码 → Git 提交
- 集成测试报告 → Dashboard 记录
- 问题修复记录 → Dashboard TODO

## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新 Integration Phase1 为 completed
- TESTS: 集成测试通过
- EVIDENCE: 测试报告 + 运行日志
- NEXT: WS05 (QUOT SubPlan)
