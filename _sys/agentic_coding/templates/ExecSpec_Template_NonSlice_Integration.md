# ExecSpec_Template_NonSlice_Integration.md

> 适用对象：`INTEGRATION_PHASE{N}` / `INTEGRATION_FINAL`
> 目标：提供 Integration SubPlan 的结构骨架与字段占位。
> 说明：模板仅含格式；规则与约束以 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md` 为准。

```markdown
# ExecSpecSubPlan_{{NN}}_INTEGRATION_PHASE{{N}}.md
# (if FINAL: ExecSpecSubPlan_{{NN}}_INTEGRATION_FINAL.md)

## 元信息
- Summary: {{SUMMARY}}
- Confidence Threshold: {{CONFIDENCE}}
- SubPlan Type: {{INTEGRATION_PHASE_N_or_FINAL}}
- Primary Goal: {{PRIMARY_GOAL}}
- Estimated Rounds: {{N_or_RANGE}}
- (optional) Integration Point: {{INTEGRATION_POINT_or_OMIT}}

## 📚 必读文档
- {{GOAL_HOST_FILE}}
- {{STRUCT_HOST_FILE}}
- {{AICTXT_HOST_FILE}}
- {{OTHER_REFS}}

## Goal（目标）
- What: {{...}}
- Why: {{...}}
- Boundary / Out of Scope: {{...}}

## Strategy（手段）
- Strategy Summary: {{...}}
- Key Decisions / Constraints: {{...}}
- Integration Points: {{...}}
- Risks & Recovery Signals: {{...}}

## Acceptance（验收）
- DoD (Pass): {{...}}
- Failure Signals: {{...}}
- Evidence Shape: {{EVIDENCE_SHAPE}}

## Runnable Demo Gate
- Precondition (if parallel slices): Drift Convergence 清单已裁决并同步到 SSOT（Evidence 在 Dashboard）
- Run: {{...}}
- Observe: {{...}}
- Evidence: {{...}}

## SSOT Backfill
- Backfill Facts: {{...}}

## Integrated Slice Snapshot (expanded)
- Source: {{GOAL_HOST_FILE or registry}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{SLICE_ID}} / {{GOAL_ID}} / {{US_LIST}} / {{SC_REF}}
- Detail Pointers: {{file_path + section/keyword}}

## Run Entry Snapshot (expanded)
- Source: {{STRUCT_HOST_FILE or AICTXT_HOST_FILE}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{RUN_ENTRY}} / {{OBSERVE_SIGNAL}}
- Detail Pointers: {{file_path + section/keyword}}

## Quality Gate Snapshot (expanded)
- Source: {{CONSTRAINTS_OR_AICTXT}}
- Condensed: {{yes/no}}
- Reason: {{if condensed, why}}
- Key Facts:
  - {{GATE_THRESHOLD_OR_FAILURE_SIGNAL}}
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
  | {{KEY_NAME}} | {{HOW_INTEGRATION_VERIFIES_OR_DEPENDS_ON_IT}} | {{WHY_OR_LINK_TO DASHBOARD/CONSTRAINTS}} |

## Code Size Gate（Session 4）
- `>600` 评估：{{YES|NO}}
- `>800` 必须分拆：{{YES|NO}}

## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：{{...}}
- 既有实现 delta 自检（DRY 守卫）：{{列出已实现 slice/子计划；说明只做差值；写入 Dashboard/work_items；若无差值写 NO_DELTA + 证据}}
- Dashboard Start 记录：{{...}}

## Round 计划
- Round 1: {{...}}
- Round 2: {{...}}

## 交付工件 × Evidence
- {{DELIVERABLE}} → {{EVIDENCE_POINTER}}

## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: {{...}}
- TESTS: {{...}}
- EVIDENCE: {{...}}
- NEXT: {{...}}
```
