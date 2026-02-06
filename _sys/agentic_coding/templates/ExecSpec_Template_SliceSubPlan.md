# ExecSpec_Template_SliceSubPlan.md

> 适用对象：`_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
> 目标：提供 slice SubPlan 的结构骨架与字段占位。
> 说明：模板仅含格式；规则与约束以 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` 为准。
> DRY：启动前必须完成 delta 自检；`NO_DELTA` 禁止重复实现，仅做记录与收尾。

```markdown
# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:{{SLICE_ID}}

## 元信息
- Summary: {{SUMMARY}}
- Confidence Threshold: {{CONFIDENCE}}
- SubPlan Type: SLICE
- Primary Goal: {{PRIMARY_GOAL}}
- Slice ID: {{SLICE_ID}}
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

## Strategy（手段）
- Strategy Summary: {{...}}
- Key Decisions / Constraints: {{...}}
- Integration Points: {{...}}
### Shared Decisions Impact
- Impact: NONE | REQUESTED
- Decision Requests (if any):
  - {{...}}
- Risks & Recovery Signals: {{...}}

## Acceptance（验收）
- DoD (Pass): {{...}}
- Failure Signals: {{...}}
- Evidence Shape: {{EVIDENCE_SHAPE}}

## User Story (expanded)
- Source: {{US_HOST_FILES}} (US blocks; list all in order)
- NOTE: expanded = full verbatim blocks (no summary); Source-only is FAIL.
- Snapshot (full blocks, keep original order; one block per US):
  - {{US_FULL_BLOCKS}}

## Acceptance Criteria (expanded)
- Source: {{AC_HOST_FILES}} (aggregate by AC.source_us matching {{SOURCE_US_LIST}})
- NOTE: expanded = full verbatim AC list; Source-only is FAIL.
- Snapshot (full list, keep original numbering and grouping):
  1. {{AC_1}}
  2. {{AC_2}}

## Scenario Collection (expanded)
- Source: {{SC_HOST_FILE}}
- NOTE: expanded = full verbatim scenarios; Source-only is FAIL.
- Snapshot (full block, keep original headings/format; paste verbatim):
  {{SC_FULL_BLOCK}}

## Runnable Demo Gate
- Run: {{...}}
- Observe: {{...}}
- Evidence: {{...}}

## SSOT Backfill
- Backfill Facts: {{...}}

## GOAL_COVERAGE + 注释指引
- primary_us: {{PRIMARY_US}}
- source_us: {{SOURCE_US}}
- sc_ref: {{SC_REF}}
- (optional) source_vs: {{SOURCE_VS_or_OMIT}}
- (optional) upstream_us: {{UPSTREAM_US_or_OMIT}}

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Execution Phase｜执行期）
- Core files:
  - {{IMPL_FILE}}
  - {{TEST_FILE}}

- Canonical Block (Single-goal):
  - {{GOAL_TRACE_BLOCK_or_N/A}}

### Traceability Contract (Required)
- SUBPLAN_REF: {{SUBPLAN_REF_PATH}}
- US_LIST: {{US_LIST}}
- AC_LIST: {{AC_LIST}}
- GOAL_ID: {{GOAL_ID}}
- SC_REF: {{SC_REF}}
- SLICE_ID: {{SLICE_ID}}
- TARGET_FILES:
  - {{IMPL_FILE}}
  - {{TEST_FILE}}

## Runtime Variables Binding（Execution Phase｜执行期）
> Keys must match AICTXT `Config Contract (Env Vars)` via Dashboard `EFFECTIVE_POLICY`（若 AICTXT 写 `NO_DEDICATED_PORTS`，在此说明“复用系统端口/外部配置”，不要自造变量）
- Reference: {{EFFECTIVE_POLICY_REF}}
- Policy Notes (from AICTXT, if any): {{CONCURRENCY_POLICY_SUMMARY}}
- Policy Actions Table（覆写 AICTXT 表中每个 key，包括 `NO_DEDICATED_PORTS` Sentinel）:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | {{KEY_NAME}} | {{HOW_THIS_SUBPLAN_USES_OR_VERIFIES_IT}} | {{WHY_OR_LINK_TO_CONSTRAINTS/DASHBOARD}} |

## Code Size Gate（Execution Phase｜执行期）
- `>600` 评估：{{YES|NO}}
- `>800` 必须分拆：{{YES|NO}}

## SubPlan 启动协议（Execution Phase｜执行期）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：{{...}}
- 既有实现 delta 自检（DRY 守卫）：{{列出保留/新增/移除差值；写入 Dashboard/work_items；若无差值写 NO_DELTA + 证据；NO_DELTA 时禁止改代码}}
- Dashboard Start 记录：{{...}}

## Round 计划
- Round 1: {{...}}
- Round 2: {{...}}

## 交付工件 × Evidence（推荐，初始预期）
- （可根据实际实现结果调整）
- {{DELIVERABLE}} → {{EVIDENCE_POINTER}}

## SubPlan 完结协议（Execution Phase｜执行期）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: {{...}}
- TESTS: {{...}}
- EVIDENCE: {{...}}
- TRACEABILITY: {{file_header + core fn/test markers + evidence pointer}}
- NEXT: {{...}}
```
