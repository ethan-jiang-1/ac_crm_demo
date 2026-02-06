# ExecSpec_Principles_Constraints.md

## §0 范围与目标（SCOPE_AND_GOAL）

- 范围：只管 `_exec_specs/_current/master/ExecSpecMasterConstraints.md`
  的结构、目录/命名约束与禁止项。
- 目标：Constraints 是 ExecSpec 的“目录与命名约束定义器”（I1），用于锁定权威位置、禁止区域、引用方式与环境契约口径。
- 原则：Constraints 是静态约束文件，不承载实时状态；实时状态写入 Dashboard `Progress Snapshot`。

## §1 COMMON 共同条款（必须满足）（COMMON）

- COMMON = 统一口径，不分级别。

### §1.1 权威位置与文件边界（CANONICAL_PATHS_AND_BOUNDARIES）

- ExecSpec ROOT（当前工作包）：`_exec_specs/_current/`
- 权威文件仅允许：
  - `master/ExecSpecMasterConstraints.md`
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
  - `_subplans_slices/<slice_id>/exec_evidence.md`
  - `_iteration_control/work_items.md`
  - `README.md`
- 临时草稿仅允许：`_exec_specs/_current/_scratch/`（并要求在编译期指定 Step 前清理）
- 临时汇报/临时报告（推荐集中存放）：`_exec_specs/_current/_reports/`
  - 允许内容：编译期/复检期/执行期的临时报告、核对清单输出、抽样校验结果、复检 PASS/FAIL 摘要等
  - 禁止替代：不得以 `_reports/` 内文件替代 Dashboard `Progress Snapshot` 作为“唯一实时区”；若报告内包含状态/结论，必须把“结论 + 指针”写回 Dashboard 的 Evidence/Inspection Summary
- 归档目录（只读）：`_exec_specs/_archive_<ARCHIVE_KEY>/`（整包归档；仅用于完成态收尾）
  - **归档键定义（ARCHIVE_KEY）**：`YYYYMMDD_HHMM`（本地时间，24小时制），例如 `20260122_1430`（SSOT：`../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
  - **目录语义**：归档目录名使用 `<ARCHIVE_KEY>`；部分文档可能用 `_archive_YYYYMMDD_HHMM/` 表示“命名模式”（不是字面目录名）
  - **纪律**：归档键作为“对齐标识”使用，视为不透明字符串；如发生同分钟冲突，必须 HITL 并选择新键（例如等待下一分钟重试），且确保 spec/exec 双侧使用同一键

### §1.2 命名与引用规范（NAMING_AND_REFERENCES）

- `id` 命名统一：`<PREFIX>-<SN>-NNN`（SN 不为空）
- 引用优先使用相对路径；禁止硬编码生成器仓库路径。
- 宿主文件引用以 Registry 为准：允许写“GOAL/STRUCT/AICTXT 宿主文件路径”，禁止凭猜测写固定文件名。
- 禁止“同上/参考上文/参考 MasterPlan”替代必需槽位（尤其是执行期协议、验收门禁与证据口径）。

### §1.3 Scope Guard（编译期边界）（SCOPE_GUARD）

- 编译期仅生成/巡检/封版 `_exec_specs/_current/` 工作包内的
  master/_subplans_* /_iteration_control 文档；不执行 SubPlan 中的代码改动/
  依赖安装/运行测试/部署发布等动作。
- 若需要执行代码变更：必须在编译完成后以 SubPlan 作为入口另开执行回合。

## §2 必需口径（目录/命名/禁止项）（REQUIRED_CORE）

- 必须包含：
  - 权威位置唯一性（ExecSpec ROOT + Allowed 权威文件清单）
  - 禁止区域清单（明确“禁止写入/禁止生成/禁止改写”的路径或类型）
  - 相对路径引用规范与宿主文件引用规则（以 Registry 定位的宿主文件路径为准）
  - Repo Layout Recognition 口径（源码/测试/配置的根目录识别）
  - Scope Guard（编译期边界）与最小变更记录口径（Change Log）
  - Shared Decisions (SSOT) 共享决策口径（Dependency/Layout/Decision）；若存在并发 slice 或多次集成窗口，必须填写；无并发时可写 `N/A` 但不得省略标题

## §3 环境与配置契约（Config Contract）（CONFIG_CONTRACT）

- 只允许记录“key + meaning + fail-fast”，不得记录敏感值。
- 说明 Dev/Test/Prod（或 Team Sandbox）差异、数据初始化/重置口径、凭证托管口径。
- `Config Contract` 的键集合必须与 AICTXT `## Config Contract (Env Vars)` 表保持一致（含 `NO_DEDICATED_PORTS` Sentinel）；在 ExecSpec 中引用该表时应注明 AICTXT 宿主文件路径，禁止在 Constraints/MasterPlan/SubPlan 内自造新键。若确需新增变量，先回到 AICTXT 更新并重新执行 Step 1→5。
- 若存在 Git 但无法提交（未配置 identity）：记录为“无可用 Git”，并将证据策略降级为 `Evidence ID + 指针 + 原因`（不阻塞编译）。

## §4 额外要求（按 spec/约束）（EXTRA_REQUIREMENTS）

- 若 spec/constraints/AICTXT 提出额外门禁或字段要求，必须在 Constraints 中补写并标注 `[来源: ...]`。
- 禁止以“待补齐/占位”代替真实条款；缺失时以 spec/constraints/AICTXT 为 SSOT 自行补齐。

## §5 Constraints 模板骨架（SSOT，建议直接复制）（CONSTRAINTS_TEMPLATE_SKELETON）

> 说明：本模板是 Constraints 的“最低可执行骨架”。可按 spec/约束扩展字段，但不得删除本骨架的必需约束。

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
- Scratch: `_exec_specs/_current/_scratch/` (compile-time only; must be cleaned by the specified Step)
- Reports: `_exec_specs/_current/_reports/` (non-authoritative; reports/summaries only; must not replace Dashboard Progress Snapshot)
- Archive (read-only): `_exec_specs/_archive_<ARCHIVE_KEY>/`（`<ARCHIVE_KEY>` = `YYYYMMDD_HHMM`）

## Naming & References（命名与引用）
- `id`: `<PREFIX>-<SN>-NNN` (SN must not be empty)
- Relative links only; no generator-repo hardcoded paths
- Host-file references must follow Registry paths (GOAL/STRUCT/AICTXT)

## Repo Layout Recognition（目录识别口径）
- Source roots: {{SRC_ROOTS}}
- Test roots: {{TEST_ROOTS}}
- Config roots: {{CONFIG_ROOTS}}

## Scope Guard（编译期边界）
- Compile phase only writes documents under `_exec_specs/_current/`
- No dependency install / no test run / no deploy during compile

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
- key: meaning (fail-fast)
- Environment differences: Dev/Test/Prod (or Sandbox)

## Change Log
- {{SUMMARY}}
```
