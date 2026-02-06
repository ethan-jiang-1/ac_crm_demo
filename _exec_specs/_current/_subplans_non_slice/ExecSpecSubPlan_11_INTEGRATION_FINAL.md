# ExecSpecSubPlan_11_INTEGRATION_FINAL.md

## 元信息
- Summary: 端到端最终集成验收（所有 GOAL 集成验证）
- Confidence Threshold: HIGH
- SubPlan Type: INTEGRATION_FINAL
- Primary Goal: N/A (最终集成验收)
- Estimated Rounds: 3-4

## 📚 必读文档
- `spec/verification/aictxt.md` (AICTXT-001)
- MasterPlan Integration Cadence
- 所有 slice SubPlans (WS00-WS10)

## Goal（目标）
- What: 验证所有 slice 的端到端集成，确保完整业务流程可用
- Why: 在交付前确保系统各模块协同工作，满足业务需求
- Boundary / Out of Scope:
  - 性能测试（单独进行）
  - 安全渗透测试（单独进行）

## Strategy（手段）
- Strategy Summary: 
  - 设计端到端业务流程测试（登录 → 客户 → 报价 → 成交 → 报表）
  - 执行全量回归测试
  - 验证外部服务集成（短信/微信/AI）
- Key Decisions / Constraints:
  - 使用生产-like 环境配置
  - 外部服务使用沙箱/测试环境
- Integration Points:
  - 所有 slice 之间的集成
  - 外部服务集成
- Risks & Recovery Signals:
  - 风险: 端到端流程中断 → 恢复: 定位问题 slice 修复

## Acceptance（验收）
- DoD (Pass):
  - 端到端业务流程测试全部通过
  - 所有单元测试通过（覆盖率 ≥ 70%）
  - 所有集成测试通过
  - E2E 测试通过（核心用户流程）
  - 代码审查完成
- Failure Signals:
  - 任何核心流程无法完成
  - 测试覆盖率不达标
- Evidence Shape:
  - 全量测试报告
  - E2E 测试视频/截图
  - 代码审查记录

## Runnable Demo Gate
- Precondition (if parallel slices): 所有 slice 已完成并通过单元测试
- Run:
  1. 销售代表登录系统
  2. 创建新客户
  3. 为客户生成报价单（选择产品、配置收费模型）
  4. 推进商机到成交
  5. 查看财务报表
  6. 查看业绩仪表盘
- Observe:
  - 完整流程无中断
  - 数据在各模块间正确流转
  - 报表数据准确
- Evidence:
  - 演示录像
  - 测试报告
  - Dashboard 记录

## SSOT Backfill
- Backfill Facts: 无

## Integrated Slice Snapshot (expanded)
- Source: MasterPlan SubPlan 索引
- Condensed: no
- Reason: N/A
- Key Facts:
  - 全部 9 个 GOAL: GOAL-AUTH-001 ~ GOAL-MOBILE-001
  - 全部 9 个 VS: VS-AUTH-001 ~ VS-MOBILE-001
  - 覆盖 US: US-AUTH-001, US-CUST-001/002, US-PROD-001, US-QUOT-001/002, US-SALE-001/002/003, US-RISK-001/002, US-FIN-001/002, US-REPT-001/002, US-MOBILE-001
- Detail Pointers: MasterPlan § GOAL 覆盖矩阵

## Run Entry Snapshot (expanded)
- Source: `spec/verification/aictxt.md`
- Condensed: no
- Reason: N/A
- Key Facts:
  - 启动完整系统: `docker-compose up`
  - 执行 E2E 测试: `pytest tests/e2e/ -v`
  - 健康检查: `GET /health` 返回 200
- Detail Pointers: `spec/verification/aictxt.md` § Runnable Demo Contract

## Quality Gate Snapshot (expanded)
- Source: AICTXT + MasterPlan
- Condensed: no
- Reason: N/A
- Key Facts:
  - 单元测试覆盖率 ≥ 70%
  - 集成测试 100% 通过
  - E2E 测试核心流程通过
  - 代码审查无阻塞性问题
- Detail Pointers: MasterPlan § KPI plan

## GOAL_COVERAGE + 注释指引
- related_goal: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001, GOAL-QUOT-001, GOAL-SALE-001, GOAL-RISK-001, GOAL-FIN-001, GOAL-REPT-001, GOAL-MOBILE-001
- related_vs: VS-AUTH-001, VS-CUST-001, VS-PROD-001, VS-QUOT-001, VS-SALE-001, VS-RISK-001, VS-FIN-001, VS-REPT-001, VS-MOBILE-001

## Code Trace（Session 4）
- Core files:
  - `backend/tests/e2e/test_full_flow.py`
  - `frontend/e2e/tests/crm_workflow.spec.ts`

- Canonical Block (Multi-goal):
  - ALL_GOALS: GOAL-AUTH-001 ~ GOAL-MOBILE-001
  - ALL_VS: VS-AUTH-001 ~ VS-MOBILE-001

## Runtime Variables Binding（Session 4）
- Reference: Dashboard `EFFECTIVE_POLICY`
- Policy Notes (from AICTXT): 
  - 使用生产-like 环境配置
- Policy Actions Table:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | DATABASE_URL | 验证生产-like 数据库 | 使用沙箱数据库 |
  | REDIS_URL | 验证缓存集群 | 使用沙箱 Redis |
  | JWT_SECRET | 使用测试密钥 | 安全隔离 |
  | KIMI_API_KEY | 使用测试 API Key | 沙箱环境 |
  | LOG_DIR | 集中日志收集 | 问题排查 |
  | AGENT_ID | 标识测试环境 | 环境隔离 |
  | NO_DEDICATED_PORTS | 使用系统分配 | 沙箱环境 |

## Code Size Gate（Session 4）
- `>600` 评估：NO (测试代码)
- `>800` 必须分拆：NO

## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：检查并提交所有 slice 变更
- 既有实现 delta 自检（DRY 守卫）：确认所有 slice 已完成
- Dashboard Start 记录：写入 Progress Snapshot

## Round 计划
- Round 1 (环境准备):
  - 搭建生产-like 测试环境
  - 配置沙箱外部服务
- Round 2 (端到端测试):
  - 编写/执行 E2E 测试
  - 记录测试结果
- Round 3 (问题修复):
  - 修复发现的问题
  - 回归测试
- Round 4 (验收与交付):
  - 代码审查
  - 生成最终报告
  - 更新 Dashboard

## 交付工件 × Evidence
- E2E 测试代码 → Git 提交
- 全量测试报告 → Dashboard 记录
- 演示录像 → 证据存档
- 发布说明 → 文档更新

## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新所有 GOAL 为 completed
- TESTS: 全量测试通过
- EVIDENCE: 测试报告 + 演示录像
- NEXT: 项目交付 / 进入运维阶段
