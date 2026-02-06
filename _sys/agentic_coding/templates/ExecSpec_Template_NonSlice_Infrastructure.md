# ExecSpec_Template_NonSlice_Infrastructure.md

> 适用对象：`_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_00_INFRASTRUCTURE.md`
> 目标：提供 INFRA SubPlan 的结构骨架与字段占位。
> 说明：模板仅含格式；规则与约束以 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` 为准。

```markdown
# ExecSpecSubPlan_00_INFRASTRUCTURE.md

## 元信息
- Summary: {{SUMMARY}}
- Confidence Threshold: {{CONFIDENCE}}
- SubPlan Type: INFRASTRUCTURE
- Primary Goal: {{PRIMARY_GOAL}}
- Estimated Rounds: {{N_or_RANGE}}

## 📚 必读文档
- {{GOAL_HOST_FILE}}
- {{STRUCT_HOST_FILE}}
- {{AICTXT_HOST_FILE}}
- {{OTHER_REFS}}

## Goal（目标）
- What: {{...}}
- Why: {{...}}
- Boundary / Out of Scope: {{...}}
- Tech Stack Baseline (from STRUCT/AICTXT): {{...}}
- TDD Tooling & Env (from AICTXT): {{...}}

## Strategy（手段）
- Strategy Summary: {{...}}
- Key Decisions / Constraints: {{...}}
- Integration Points: {{...}}
- Risks & Recovery Signals: {{...}}
- Toolchain Ownership (Verify/Provision/Validate): {{...}}
- TDD Setup Plan (tools/env/data): {{...}}

## Acceptance（验收）
- DoD (Pass): {{...}}
- Failure Signals: {{...}}
- Evidence Shape: {{EVIDENCE_SHAPE}}
- Toolchain Ready Check (Verify→Provision→Validate): {{...}}
- TDD Ready Check: {{...}}

## Runnable Demo Gate
- Run (TDD smoke, reference AICTXT run entry): {{...}}
- Observe: {{...}}
- Evidence: {{...}}

## SSOT Backfill
- Backfill Facts: {{...}}

## STRUCT Snapshot (expanded)
- Source: {{STRUCT_HOST_FILE}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{RUN_ENTRY_OR_DIR_STRUCTURE}}
- Detail Pointers: {{file_path + section/keyword}}

## AICTXT Snapshot (expanded)
- Source: {{AICTXT_HOST_FILE}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{TEST_RUNNER_OR_ENV_INJECTION}}
- Detail Pointers: {{file_path + section/keyword}}

## Config Contract Snapshot (expanded)
- Source: {{AICTXT_HOST_FILE or CONSTRAINTS_FILE}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{KEY}}: {{MEANING}} (fail-fast: {{...}})
- Detail Pointers: {{file_path + section/keyword}}

## Toolchain Baseline Snapshot (expanded)
- Source: {{STRUCT_HOST_FILE or AICTXT_HOST_FILE}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{TOOLCHAIN_VERIFY_PROVISION_VALIDATE_ENTRY}}
- Detail Pointers: {{file_path + section/keyword}}

## GOAL_COVERAGE + 注释指引
- related_goal: {{RELATED_GOALS}}
- related_vs: {{RELATED_VS}}
- (optional) related_us: {{RELATED_US_or_OMIT}}
- (optional) related_sc: {{RELATED_SC_or_OMIT}}

## Code Trace（Session 4）
- Core files:
  - {{IMPL_FILE}}
  - {{TEST_FILE}}

- Canonical Block (Multi-goal):
  - {{GOAL_TRACE_BLOCK_or_N/A}}

## Runtime Variables Binding（Session 4）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明“复用系统端口/外部配置”，不要自造变量）
- Reference: {{EFFECTIVE_POLICY_REF}}
- Policy Notes (from AICTXT, if any): {{CONCURRENCY_POLICY_SUMMARY}}
- Policy Actions Table（列举 AICTXT/Constraints 中的每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | {{KEY_NAME}} | {{HOW_INFRA_HANDLES_OR VALIDATES_IT}} | {{WHY_OR_LINK_TO DASHBOARD/CONSTRAINTS}} |

## Code Size Gate（Session 4）
- `>600` 评估：{{YES|NO}}
- `>800` 必须分拆：{{YES|NO}}

## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：{{...}}
- 既有实现 delta 自检（DRY 守卫）：{{列出已存在环境脚本/配置/工具，说明只处理差值；写入 Dashboard/work_items；若无差值写 NO_DELTA + 证据}}
- Dashboard Start 记录：{{...}}

## Round 计划
- Round 1 (Toolchain readiness: Verify/Provision/Validate; respect tech stack): {{...}}
- Round 2 (Project structure + dependency baseline): {{...}}
- Round 3 (TDD smoke run): {{...}}

## 交付工件 × Evidence
- {{DELIVERABLE}} → {{EVIDENCE_POINTER}}

## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: {{...}}
- TESTS: {{...}}
- EVIDENCE: {{...}}
- NEXT: {{...}}
```
