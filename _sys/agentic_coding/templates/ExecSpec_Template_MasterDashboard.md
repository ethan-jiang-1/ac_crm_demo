# ExecSpec_Template_MasterDashboard.md

> 适用对象：`_exec_specs/_current/master/ExecSpecMasterDashboard.md`
> SSOT：字段/更新顺序以 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` 为准；本模板只给骨架与占位符。

```markdown
# ExecSpecMasterDashboard.md

## Progress Snapshot（唯一实时更新区）
### <Step/Phase/SubPlan/Round> — Status: <pending|in_progress|completed|blocked>
Evidence: <COMMIT|PR|EVIDENCE_ID>; Blocker: <短句或 N/A>; Next: <唯一动作>

## Inspection Summary
- Gate A/B/C: {{PASS_FAIL}}（Evidence: {{POINTER}}）
- Major gaps: {{LIST_OR_NONE}}
- TODO/Triage: {{REF}}
- HITL: {{IF_ANY}}

### Drift Convergence (INTEGRATION_PHASE{{N}}) — Status: {{pending|completed}}
Evidence: {{REPORT_POINTER}}
Summary:
  - Total: {{N}} drift items
  - Dependency: {{N}}, Layout: {{N}}, Decision: {{N}}
  - Critical: {{N}} (HITL)
Next: {{NEXT_ACTION}}

## Runtime Variables（Session 4 控制面板）
> SSOT: `{{AICTXT_HOST_FILE}}` § Config Contract (Env Vars); Keys mirror Constraints 表（含 `NO_DEDICATED_PORTS`）。LOCKED: true
- EFFECTIVE_POLICY:
  - cadence: {{VALUE}}
  - rigor: {{VALUE}}
  - coverage: {{VALUE}}
  - deliverable: {{VALUE}}
- Policy Notes (from AICTXT, if any): {{CONCURRENCY_POLICY_SUMMARY}}

Policy Actions Table:
| AICTXT Key | Action | Rationale / Evidence |
|------------|--------|----------------------|
| {{KEY_NAME}} | {{ACTION}} | {{POINTER}} |

## SubPlan 索引/追踪（静态映射 + 引用 Progress Snapshot）
| WS | 文件 | 类型 | Phase | Snapshot 引用 |
|----|------|------|-------|---------------|
| WS00 | `_subplans_non_slice/ExecSpecSubPlan_00_INFRASTRUCTURE.md` | INFRASTRUCTURE | A | PS |

## GOAL_STATUS
| GOAL | assigned_subplan | Status | Evidence |
|------|------------------|--------|----------|
| GOAL-{{SN}}-{{NNN}} | `_subplans_slices/...` | {{pending}} | PS |

## Verification Assets / Metrics（可选扩展）
- Tests ready: {{SUMMARY}}
- Coverage trend: {{VALUE}}
- Evidence pointer: {{POINTER}}

## Progress Notes
- {{DATE}} — {{EVENT}}（Evidence: {{POINTER}}）
```
