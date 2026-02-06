# ExecSpec_Template_MasterConstraints.md

> 适用对象：`_exec_specs/_current/master/ExecSpecMasterConstraints.md`
> SSOT：结构与口径以 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` 为准；本模板仅提供骨架与占位符。

```markdown
# ExecSpecMasterConstraints.md

## Canonical Paths（权威位置）
- ExecSpec ROOT (current): `_exec_specs/_current/`
- Allowed:
  - `master/ExecSpecMasterConstraints.md`
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
  - `_subplans_slices/<slice_id>/exec_evidence.md`
  - `_iteration_control/work_items.md`
  - `README.md`
- Scratch: `_exec_specs/_current/_scratch/`（编译期临时；Step {{CLEANUP_STEP}} 前清理）
- Reports: `_exec_specs/_current/_reports/`（非权威；仅汇报/巡检）
- Archive (read-only): `_exec_specs/_archive_<ARCHIVE_KEY>/`（`<ARCHIVE_KEY>` = `YYYYMMDD_HHMM`）

## Naming & References（命名与引用）
- `id`: `<PREFIX>-<SN>-NNN`（SN 不为空）
- 相对路径引用；宿主文件路径以 Registry 为准
- 禁止“同上/参考上文”替代必需槽位

## Repo Layout Recognition（目录识别口径）
- Source roots: {{SRC_ROOTS}}
- Test roots: {{TEST_ROOTS}}
- Config roots: {{CONFIG_ROOTS}}

## Scope Guard（编译期边界）
- Compile phase 仅写 `_exec_specs/_current/`
- No dependency install / no code execution / no deploy during compile

## Shared Decisions (SSOT)

### Dependency Policy（全局依赖治理）
- 包管理器与锁文件口径（单一权威）
- 版本策略（pin/range/upgrade window）
- 变更边界：slice 禁止私自替换全局依赖，需登记为 Decision Request

### Layout Policy（目录/落点治理）
- 代码/测试/配置的默认落点与命名规则
- 禁止在 slice 内新增全局目录惯例（需变更则登记为 Decision Request）

### Decision Policy（同类问题一致性）
- 横切问题统一口径（日志/配置/错误处理/DTO 等）
- 例外登记与裁决入口（Dashboard/HITL）

### Approved Set（本轮预先批准，可选）
- {{...}}

## Config Contract（非敏感）
> 来源：`{{AICTXT_HOST_FILE}}`
| Key | Meaning | Sensitive | Dev | Test | Prod/其他 | Fail-fast |
|-----|---------|-----------|-----|------|-----------|-----------|
| {{ENV_KEY}} | {{DESC}} | {{YES_NO}} | {{VALUE}} | {{VALUE}} | {{VALUE}} | {{FAIL_BEHAVIOR}} |
| NO_DEDICATED_PORTS | 全部使用系统分配/外部配置 | false | n/a | n/a | n/a | 缺失即 fail-fast |

## Change Log
- {{DATE}} — {{SUMMARY}} （Evidence: {{POINTER}}）
```
