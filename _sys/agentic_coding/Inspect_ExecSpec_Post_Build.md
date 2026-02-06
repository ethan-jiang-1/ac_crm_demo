# Inspect_ExecSpec_Post_Build.md

## §0 目的与定位（白无常）

- 目的：在 Session 3 完成 ExecSpec 编译后，对 `_exec_specs/_current/` 工作包做一次 **可机械判定** 的巡检与最小修补，保证产物“可执行、可追溯、可继续”。
- 定位：这是 **Inspector（白无常）** 的执行入口；不负责重新生成整套 ExecSpec，只做“读 → 判定 PASS/FAIL → 允许范围内修补 → 写回证据”。
- HITL 原则：Auto-first；仅在“需要用户授权的破坏性动作”或“硬阻塞无法继续”时触发。

**统一播报规则**：
- 若由 Build 自动衔接触发（默认路径）：Inspect PASS 后输出统一完成报告；Inspect FAIL 仅输出结论 + Next。
- 若用户仅要求“复检/检查质量门禁”：仅输出 Inspect 结论 + Next，不额外宣布“编译完成”。

**统一完成报告模板**：
```
🎯 ExecSpec 编译与检查全部完成
✅ Build PASS (14/14 Steps)
✅ Inspect PASS (7/7 Gates)
🚀 可以开始编码了！
```

## TL;DR（复检硬规则）

- **Session 3+ 等级中立**：复检只吃 spec/constraints/AICTXT 的真实内容；L1/L2/L3 仅用于 Session 1/2 生成 spec，进入 Session 3 后即“读掉等级差异”，不得以等级驱动门禁或裁剪。
- 只以 `spec/verification/` 现行 slice_dir 为准；前缀为 `spec/_verification_archive_*/` 的 slice 视为历史归档，不参与本轮复检/对齐。
- SubPlan/Round 不可跳过/合并/裁剪；要改范围只能回 Session 3 重编译或 HITL 授权 + Dashboard 留痕。
- `spec/spec_variables.md` 只作路径锚点使用（如 `SPEC_PRJ_ROOT_DIR`）；其余元数据不得驱动分叉或裁剪。
- `## Round 计划` 禁止 `SKIP/MERGE/DEFER/跳过/合并/省略/裁剪/缩减`，命中即 FAIL。

## §1 SSOT（必须以宪章为准）

术语：COMMON = 统一口径，不分级别。

- SubPlan（结构/槽位/协议/禁止项）：
  - slice：`_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`
  - non-slice INFRA：`_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md`
  - non-slice INTEGRATION：`_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md`
- MasterPlan（静态蓝图/索引口径）：`_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md`
- Dashboard（Progress Snapshot / Evidence / HITL 记录口径）：`_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md`
- Constraints（权威位置/边界/Config Contract）：`_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md`
- 依赖边界与冲突消解：`_sys/agentic_coding/principles/ExecSpec_Principles_Index.md`
- 规则冲突处理：本文件不复述宪章细则；若有冲突，以对应宪章为准。

### §1.1 🔧 SKILL 能力挂载（Session 3 懒加载）

- SKILL 路由阶段(Skill_Routing_Stage): EXECSPEC_COMPILE
- 工作目录: `{项目根目录}/_exec_specs/_current/`
- 懒加载：默认不读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`（避免上下文干扰）。
- 显式触发：当用户第一次输入以 `///` 开头的命令时：
  1) 读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`（一次即可）
  2) 调用 `ASL_CONTEXT_DETECTOR` 准备上下文
  3) 按加载器协议执行该条 `///` 命令
- 语义询问：用户问“有什么SKILL/工具/技能”等（无 `///`）→ 提示输入 `///help`（不展开列表）。
- 索引入口：`_sys/spec_stage_skill/_INDEX_EXECSPEC_COMPILE.md`（按编译场景筛选）。
- SKILL 处理完成后，继续当前 Inspect 流程（不改变 Scope Guard）。

**⭐ 持续监听模式**:
> 读取本文件后，AI Agent 必须在整个复检期间持续监听：
> - 在处理每个用户输入时，**首先检查**是否以 `///` 开头
> - 如检测到 `///` 且尚未加载加载器：先读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`，再调用 `ASL_CONTEXT_DETECTOR`，最后执行该条命令
> - 如检测到 `///` 且加载器已加载：直接按加载器协议执行
> - SKILL 处理完成后，再继续当前 Inspect 流程

**⚠️ 执行要求**: SKILL 监听为后台机制，自动生效；默认持续启用（除非用户明确要求停用）。是否推进当前任务，遵循本文件的流程规则（入口类不主动推进、流程类继续推进）。

**🆘 困惑检测（Smart Helper）**:
> 复检过程主要由 AI 自动执行，用户通常只需等待。如有困惑：
> - "我现在该干啥" / "卡住了" → 系统会告诉你当前进度
> - "失败了怎么办" / "能继续吗" → 系统会告诉你下一步
>
> 检测到困惑后，自动路由到 `confusion-helper-execspec-compile` 提供指导。

## §2 输入与前置条件

### §2.1 必要输入

- `_exec_specs/_current/` 目录存在，且包含权威文件清单（以 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` 为准）：
  - `master/ExecSpecMasterConstraints.md`
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
  - `_iteration_control/work_items.md`
  - `README.md`

### §2.2 允许的写入范围（Scope Guard）

- 允许修改：`_exec_specs/_current/` 内权威文件（master / _subplans_* / _iteration_control），仅补齐宪章要求的结构/槽位/索引/证据指针。
- 允许创建：`_exec_specs/_current/_scratch/`（仅临时；完成本轮复检前应清理）。
- 允许创建：`_exec_specs/_current/_reports/`（临时汇报/临时报告区；非权威文件；不得替代 Dashboard Progress Snapshot）。
- 禁止修改：`spec/`、`_sys/`、代码/依赖/CI 配置等非 ExecSpec 文件（这些属于 Session 4 执行回合）。
- 特别提示：`spec/spec_dashboard.md` 仅 Session 1/2 可写；Session 3/4 只读，任何改动需用户明确授权。

## §3 输出（写回位置）

- Dashboard 追加：
  - `Progress Snapshot`：追加 1 条复检结果记录（PASS/FAIL + Evidence + Next）。
  - `Inspection Summary`：写入“本次复检的 Gate 结论 + 缺口清单 + 已做的最小修补”。
- 如触发 HITL：按 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.4（HITL_DECISION_RECORD）` 写入 HITL 决策记录（A/B；A=推荐）。

## §4 Gate 清单（PASS/FAIL 口径）

### §4.1 Gate 0：权威位置与文件集合

> **SSOT 落点**: `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` §1.1（CANONICAL_PATHS_AND_BOUNDARIES）

PASS 条件：
- 所有权威文件均位于 `_exec_specs/_current/` 且落在允许目录内。
- 未出现“第二份实时状态文件”（例如独立日志/metrics 文件）替代 Dashboard `Progress Snapshot`。

**检查算法（声明式，工具无关）**：
- 输入：
  - 文件树（至少能枚举仓库内所有 `*.md` 的路径与文件名）
  - ExecSpec 产物集合（`master/ExecSpecMaster*.md` + `_subplans_non_slice/ExecSpecSubPlan_*.md` + `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`）
- 判定规则（机械匹配即可）：
  1. **权威位置**：所有权威文件必须位于 `_exec_specs/_current/`；若存在任意一个不满足 → FAIL，并列出路径清单。
  2. **根部清洁**：`_exec_specs/_current/` 根目录下仅允许 `README.md` 与目录（`master/`、`_subplans_non_slice/`、`_subplans_slices/`、`_iteration_control/`、`_scratch/`、`_reports/`）；若存在其他文件 → 标记为“误放文件”，允许按下述规则移动（不更名、不删除）：
     - 若文件意图为“临时汇报/临时报告”（例如文件名包含 `report|summary|inspection|verify|checklist|audit` 任一关键词）→ 移到 `_exec_specs/_current/_reports/`
     - 其他情况 → 视为“误放草稿”移到 `_exec_specs/_current/_scratch/`
  3. **第二份状态文件（WARN）**：若 `_exec_specs/_current/` 内出现疑似“进度/日志/指标”类文件名（例如包含 `progress|metrics|log`）且不是 `ExecSpecMasterDashboard.md` → Gate 0 记为 WARN，并要求把实时状态收敛回 Dashboard `Progress Snapshot`（不阻塞）。

允许的最小修补：
- 修正错误路径引用（改为相对路径）。
- 将“误放在 `_exec_specs/_current/` 根部但不符合命名规则”的文件移动到 `_exec_specs/_current/_reports/` 或 `_exec_specs/_current/_scratch/`（不更名、不删除；目录口径见 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` `§1.1（CANONICAL_PATHS_AND_BOUNDARIES）`）。

HITL 升级条件：
- 需要删除/覆盖/归档既有权威文件才能继续（用户授权型动作）。

### §4.2 Gate 1：Dashboard 硬门禁与证据口径

> **SSOT 落点**: `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` §1（COMMON 共同条款）

PASS 条件（以 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` 为准）：
- 必需板块存在（`§1.1`）
- `Progress Snapshot` 字段与“单一 Next”规则符合（`§1.2`）
- 占位符门禁符合（`§6`）

**检查算法（声明式，工具无关）**：
- 输入：`_exec_specs/_current/master/ExecSpecMasterDashboard.md`（文件名不分级；严格度以 spec/constraints/AICTXT 为准）
- 判定规则（机械匹配即可）：
  1. **必需板块标题存在**（缺任一 → FAIL）：
     - 以 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.1` 的必需板块清单为准（本文件不重复）。
  2. **Progress Snapshot 非空壳**（缺失 → FAIL）：
     - 至少存在 1 条记录满足 `§1.2` 的最小字段口径（含 `Evidence` 与 `Next`）。
  3. **占位符门禁**（命中 → FAIL）：
     - 以 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§6` 的占位符清单为准（本文件不重复）。

允许的最小修补：
- 补齐缺失板块标题与最小字段（用 `📌 待补` 标识缺口，但不得伪造证据）。
- 将“重复维护进度”的信息收敛到 `Progress Snapshot`（保留静态段落，删掉重复实时内容）。

### §4.3 Gate 2：MasterPlan 静态性与数量一致性

> **SSOT 落点**: `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` §1（静态性、必需板块、数量一致性、Integration Cadence）

PASS 条件（以 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` 为准）：
- 静态性与禁止项：`§1.1/§4`
- 必需板块 + SubPlan 索引/GOAL 覆盖矩阵口径：`§1.2`
- 数量一致性与编号规则：`§1.3`
- Integration Cadence 输出与落点规则：`§1.4/§1.4.1/§1.4.2`

**检查算法（声明式，工具无关）**：
- 输入：
  - `MP = _exec_specs/_current/master/ExecSpecMasterPlan.md`
  - `SUBPLANS_NON_SLICE = { _exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md }`（以文件系统为准）
  - `SUBPLANS_SLICE = { _exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md }`（以文件系统为准）
- 判定规则（机械匹配即可；以 MasterPlan 宪章为 SSOT）：
  1. **静态性**：按 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md §1.1` 检查（不得出现执行期记录体裁）。
  2. **索引完备性与数量一致性**：按 `§1.2/§1.3` 检查（索引表覆盖实际文件；WS/编号连续）。
  3. **Integration Cadence 输出**：按 `§1.4` 检查固定标签行、表头与字段值域（本文件不复述枚举/列名）。
  4. **cadence→落点与数量不变量**：按 `§1.4.1/§1.4.2` 机械推导与比对（执行顺序以 SubPlan 索引表行顺序为准，不使用文件名编号推测）。

允许的最小修补：
- 修正索引表数字/行数（以文件系统为准，不心算）。
- 将误写入的实时内容迁移到 Dashboard `Progress Snapshot`（并在 MasterPlan 删除该实时段落）。

### §4.4 Gate 3：SubPlan 结构、协议槽位与禁止项

> **SSOT 落点**:
> - Slice: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` §2（结构）、§4（协议）
> - Infrastructure: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2（结构）、§4（协议）
> - Integration: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2（结构）、§4（协议）

PASS 条件（以 SubPlan 宪章为准：slice/INFRA/INTEGRATION）：
- 必需标题与顺序：见对应宪章 `§2.2（REQUIRED_STRUCTURE）`
- 启动/完结协议槽位：见对应宪章 `§4.1/§4.2`
- 禁止完成态宣告：见对应宪章 `§2.4`
- 范围完整性门禁：见对应宪章 `§2.5（WEAK_MODEL_GATES / NO_SKIP_MERGE）`
- expanded 快照完整性（slice）：`User Story/Acceptance Criteria/Scenario Collection (expanded)` 必须出现且含 `Source:`

**检查算法（声明式，工具无关）**：
- 输入：
  - `SPEC_SLICES = { spec/verification/<slice_id>/ }`（仅当前区；排除 `_` 前缀与 `spec/_verification_archive_*/`）
  - `SUBPLANS_NON_SLICE = { _exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md }`
  - `SUBPLANS_SLICE = { _exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md }`
  - `SUBPLANS = SUBPLANS_NON_SLICE ∪ SUBPLANS_SLICE`
- 判定规则（机械匹配即可；逐文件执行）：
  0. **Slice 范围对齐（当前区）**：
     - `SUBPLANS_SLICE` 的 `slice_id` 必须全部属于 `SPEC_SLICES`
     - `SPEC_SLICES` 中的每个 `slice_id` 必须存在对应 `exec_spec_sub_plan.md`
     - 任一不满足即 FAIL（提示回 Step 3/8 或运行 `slice-alignment`）
  1. **必需标题存在且顺序递增**（缺任一/乱序 → FAIL）：
     - 必需标题清单以对应 SubPlan 宪章 `§2.2（REQUIRED_STRUCTURE）` 为准（本文件不重复）。
  2. **执行期协议槽位标签可命中**（缺任一 → FAIL）：
     - `SUBPLAN_START_PROTOCOL` 的必需槽位与 token 以对应宪章 `§4.1` 为准（本文件不重复）。
     - `SUBPLAN_COMPLETION_PROTOCOL` 的必需槽位标签以对应宪章 `§4.2` 为准（本文件不重复）。
  3. **禁止完成态宣告**（命中即 FAIL）：
     - 命中任意一种即可 FAIL：`集成通过`、`开始 Phase`、`SubPlan <数字> 完成`
  4. **Plan-only 硬门禁（防止抢跑实施）**（命中即 FAIL；以 SubPlan 宪章 `§2.5` 为准）：
     - **触发编码关键词**（裸露出现，无 Session 4 上下文修饰）：
       - `可直接转换为代码`、`开始实施`、`开始执行`、`编写测试代码`
       - `npm install`、`pip install`、`git commit`（命令序列形态，非说明文本）
     - **代码块标识**（含语言标签）：
       - ` ```python`、` ```typescript`、` ```javascript`、` ```java` 等（实际代码块，非示例说明）
     - **实现步骤清单**（可执行形态）：
       - `第1步: 创建XX文件`、`第2步: 写XX代码`（GOAL 中的实现步骤，而非 Strategy 规划）
     - **容错规则**：
       - 若关键词出现在明确的"Session 4"标题段落内 → 允许通过
       - 若代码块标注为"示例，不可执行" → 允许通过
       - 若命令序列在"Strategy 说明"或"Acceptance 检查方法"中作为说明 → 允许通过
  5. **expanded 快照完整性（slice）**（缺失即 FAIL）：
     - 仅对 slice SubPlan 执行；按 `ExecSpec_Principles_SubPlan_Slice.md §10.5` 判定。
     - `User Story/Acceptance Criteria/Scenario Collection (expanded)` 三个段落必须存在，且各自包含 `Source:` 行。
     - 每个段落必须包含最小正文（US 至少 1 行正文；AC 至少 1 条；SC 至少 1 个 `### Scenario:`）。
     - 仅有 `Source:` 或空骨架 → FAIL。
  6. **注释指引完整性（slice）**（缺失即 FAIL）：
     - 仅对 slice SubPlan 执行（INFRA/INTEGRATION 不要求）。
     - `## Code Trace Guidance` 必须出现 `GOAL/TRACE`，
       且至少命中 `primary_us` / `source_us` / `sc_ref` 任一字段；否则 FAIL。
  7. **Traceability Contract 完整性（slice）**（缺失即 FAIL）：
     - `## Code Trace（Session 4）` 必须包含 Traceability Contract，
       且含 `US_LIST/AC_LIST/GOAL_ID/SC_REF/SLICE_ID/SUBPLAN_REF/TARGET_FILES`；
       任一缺失 → FAIL。
  8. **Expanded Snapshot 完整性（non-slice）**（缺失即 FAIL）：
     - INFRA 必须包含 `STRUCT/AICTXT/Config Contract/Toolchain Baseline Snapshot (expanded)`
       且各自含 `Source:` 与正文；若 `Condensed:` 则必须含 `Reason` + `Key Facts` + `Detail Pointers`。
     - INTEGRATION 必须包含 `Integrated Slice/Run Entry/Quality Gate Snapshot (expanded)`
       且各自含 `Source:` 与正文；若 `Condensed:` 则必须含 `Reason` + `Key Facts` + `Detail Pointers`。
  9. **范围完整性门禁（NO_SKIP_MERGE）**（命中即 FAIL；以 SubPlan 宪章 `§2.5` 为准）：
     - 仅在 `## Round 计划` 段落内检查（避免误伤其他说明文本）。
     - 命中任一关键词即 FAIL：`SKIP`/`MERGE`/`DEFER`/`跳过`/`合并`/`省略`/`裁剪`/`缩减`
     - 若确需调整范围：应回到 Session 3 重新编译或触发 HITL 授权（不得在 SubPlan 内自裁）

允许的最小修补：
- 补齐缺失标题与空段：用 1-3 行最小骨架 + `📌 待补`（不补写猜测内容）。
- 补齐 `SUBPLAN_*_PROTOCOL` 的缺失槽位标签（不伪造测试/证据）。
- 范围完整性失败（出现跳过/合并/裁剪语义）：不自动修补，给唯一 Next 回到 Session 3 重新编译。

### §4.5 Gate 4：Constraints 边界与 Config Contract（非敏感）

> **SSOT 落点**: `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` §1（权威位置与边界）、§3（Config Contract）

PASS 条件（见 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md`）：
- 明确 ExecSpec ROOT、Allowed 文件清单、Scratch/Archive 口径、Scope Guard。
- Config Contract 只包含 `key + meaning + fail-fast`，不包含敏感值。
- Config Contract 键集合需与 `spec/` 中 AICTXT `## Config Contract (Env Vars)` 表一致（含 `NO_DEDICATED_PORTS` Sentinel），且 Dashboard `Runtime Variables` 与各 SubPlan `Runtime Variables Binding` 不得出现表外键；若发现缺口，必须登记 `SPEC_GAP` 并提示回到 AICTXT 更新。

**检查算法（声明式，工具无关）**：
- 输入：`CST = _exec_specs/_current/master/ExecSpecMasterConstraints.md`
- 判定规则（机械匹配即可）：
  1. **边界口径存在**（缺失任一 → FAIL）：
     - 必须能定位到 ExecSpec ROOT `_exec_specs/_current/`
     - 必须能定位到 Allowed 文件清单（master + _subplans_* + _iteration_control + README）
     - 必须能定位到 `_exec_specs/_current/_scratch/` 与 `_exec_specs/_archive_<ARCHIVE_KEY>/` 的口径（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
     - 必须能定位到 Scope Guard（编译期只写 ExecSpec；不改代码/不跑依赖等）
  2. **Config Contract 非敏感**（命中疑似敏感值 → WARN，允许脱敏修补）：
     - 若出现疑似敏感字段的“赋值形态”（例如 `password=...`、`token: ...`、`api_key=...`），要求替换值为 `<redacted>` 并在 Dashboard 记录“已脱敏”（不阻塞）。
  3. **Env Key 一致性**（任意不一致 → FAIL）：
     - 对照 Registry 获取的 AICTXT 宿主文件或 Step 1 输出，确认 `ExecSpecMasterConstraints.md` 的 `Config Contract` 表包含完全相同的键集合（支持 `NO_DEDICATED_PORTS` Sentinel）。若缺少或新增键，记为 `SPEC_GAP` 并要求补齐 AICTXT。
     - 抽查 `ExecSpecMasterDashboard.md` `Runtime Variables` 以及 SubPlan `Runtime Variables Binding` 的 `Policy Actions Table`，确认只引用该键集合；若发现表外键，要求退回 Step 8 改写并在 Dashboard TODO 标记。

允许的最小修补：
- 删除/改写疑似敏感值为 `<redacted>` 并在 Dashboard 记录“已脱敏”（不阻塞）。
- 补齐缺失的边界约束板块标题与最小口径。

### §4.6 Gate 5：证据策略（Git 优先，但可容错）（EVIDENCE_STRATEGY）

> **SSOT 落点**: `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` §1.3（EVIDENCE_POLICY） + 各 SubPlan 宪章 §2.3（EVIDENCE_POLICY）

PASS 条件（见 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.3（EVIDENCE_POLICY）` 与 SubPlan 宪章 `§2.3（EVIDENCE_POLICY）`）：
- Dashboard `Progress Snapshot` 中的“本次复检记录（白无常 Gate / Preflight；黑白无常机制：黑无常=Build，白无常=Inspect）”必须包含：
  - `Evidence:` 字段（不得为空；允许写 `Evidence ID + 指针 + 原因`）
  - `Next:` 字段（只给 1 个推荐动作）
- 若仓库存在 `.git/`（Git 环境存在）但本次 Evidence 不是 commit/PR：
  - 必须在同一条记录或 `Inspection Summary` 中写明“不可提交/不提交”的原因（例如 identity 未配置、策略禁止、权限不足）（不阻塞，但缺原因视为 FAIL）。

**检查算法（声明式，工具无关）**：
- 输入：
  - `DASH = _exec_specs/_current/master/ExecSpecMasterDashboard.md`
  - `GIT_PRESENT = (项目根目录存在 .git/ 目录)`（只判存在性；不尝试执行 git 命令）
- 判定规则（机械匹配即可）：
  1. 在 `DASH` 的 `## Progress Snapshot` 中，定位最近一次“白无常 Gate / Preflight”相关记录（允许按标题或关键词定位，例如包含 `白无常`/`Inspector`/`Gate`/`Preflight`）；
  2. 该记录必须同时包含 `Evidence:` 与 `Next:` 字段，且两者都不是空值；
  3. 若 `GIT_PRESENT=true` 且 `Evidence:` 未包含可识别的 `commit`/`PR` 指针，则必须存在 `Reason:`（或等价字段）解释原因。

允许的最小修补：
- 若缺失 `Evidence:` 或 `Next:`：只允许补齐字段骨架，并用 `📌 待补` 标注缺口（不得伪造 commit/PR）。
- 若 `GIT_PRESENT=true` 且缺失原因：补齐 `Reason:` 一行（用 `📌 待补` 指向“需要用户配置/授权/策略确认”）。

### §4.7 Gate 6：追溯字段最低闭环（最小闭环 + 额外要求）（TRACEABILITY_MIN_CLOSURE）

> **SSOT 落点**: `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` §1.2（GOAL 覆盖矩阵口径）

PASS 条件（最小闭环；不做语义推断）：
- 表结构：`GOAL 覆盖矩阵（计划期望）` 表头口径以 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md §1.2` 为准（本文件不重复）。
- **最低闭环（缺失即 FAIL）**：
  - 每行 `primary_us` / `sc_ref` / `assigned_subplan` 不为空（允许 `📌 待补`，但必须登记为 P0 缺口并给唯一 Next）。
- **增强闭环（若 spec/约束/宪章要求）**：
  - 若 spec/约束声明了更深追溯或新增字段，必须在表格中显式可见；缺失时登记为“追溯缺口”并给唯一 Next（是否阻塞以宪章为准）。

**检查算法（声明式，工具无关）**：
- 输入：
  - `MP = _exec_specs/_current/master/ExecSpecMasterPlan.md`
  - `DASH = _exec_specs/_current/master/ExecSpecMasterDashboard.md`
- 判定规则（机械匹配即可）：
  1. 在 `MP` 中定位 `GOAL 覆盖矩阵（计划期望）` 表格区；
  2. 表头列口径按 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md §1.2` 核对（缺任一 → FAIL）；
  3. 对每一行数据：
     - `primary_us` / `sc_ref` / `assigned_subplan` 不得为空（空值 → FAIL）；
     - 若为 `📌 待补`：允许存在，但必须在 `DASH` 的 `Inspection Summary` 或 TODO/Triage 中登记为“追溯缺口”，并给唯一 Next（例如“补齐 GOAL.primary_us/source_us/sc_ref 或修复 sc_ref 配对”）。

允许的最小修补：
- 仅补齐 `📌 待补` 并登记到 Dashboard 的“追溯缺口”清单（不得伪造真实值）。

## §5 执行步骤（步步为营）

### §5.1 Step V0：定位口径与文件集合

- 读取 `spec/spec_variables.md` 的路径锚点字段（用于定位约束/AICTXT/Registry 入口；忽略元数据分叉，尤其是等级差异）。
- 列出 `_exec_specs/_current/` 下权威文件清单（master + _subplans_non_slice + _subplans_slices + _iteration_control + README）；写入 Dashboard `Inspection Summary`（先写草稿也可）。
- 计算 `SPEC_SLICES`：从 `spec/verification/` 枚举 slice_dir（排除 `_` 前缀与 `spec/_verification_archive_*/`）；归档目录仅作历史参考，不参与本轮复检。

### §5.2 Step V1：按 Gate 顺序逐项检查（并即时修补）

- 顺序：Gate 0 → 1 → 2 → 3 → 4 → 5 → 6。
- 每一 Gate：
  - 先按本节“检查算法（声明式）”执行并判定 PASS/FAIL
  - 若属于“允许的最小修补”，立即修补并复检
  - 若仍 FAIL：登记 Dashboard TODO，并给出 `Next` 的唯一推荐动作

**自动修补闭环（强制，防止无限循环）**：
- 若本轮发生自动修补：必须从 Gate 0 起复跑一次全量 Gate。
- 自动修补最多 3 轮：第 3 轮仍 FAIL → 停止自动修补并触发 HITL（只给 A/B；A=推荐）。

### §5.3 Step V2：写回 Dashboard（复检结果 + 下一步）

- 在 `Progress Snapshot` 追加 1 条记录：
  - `Evidence:` 优先 commit/PR；无 Git 则写 `EVIDENCE_ID + 指针 + 原因`
  - `Next:` 只给 1 个推荐动作（通常是“进入 Session 4 并执行 SubPlan_00_INFRASTRUCTURE”或“先修复阻塞缺口”）
- 在 `Inspection Summary` 写入：
  - PASS/FAIL 汇总
  - 缺口清单（按影响排序）
  - 已执行的最小修补清单

## §6 Git 说明（不阻塞）

- 本文档不要求在复检过程中强制提交。
- 若当前复检回合同时具备可用 Git：可以在完成所有修补后做一次仅包含 `_exec_specs/_current/` 的提交，并把 commit hash 写回 Dashboard `Progress Snapshot` 的 `Evidence`。

## §7 Preflight（Session 4 Start/Resume 前兜底门禁）

> 目的：在进入 Session 4（开始执行 SubPlan / 断点续跑）之前，再做一次“轻量且不打断”的兜底门禁，避免带着明显缺口开跑。
> 原则：默认信任 Post-Compile 的全量 Gate 已做深度复检；Preflight 只做“会直接跑不起来/无法 Resume”的最小检查集。

### §7.1 输入

- `spec/spec_variables.md`（用于定位约束/AICTXT/Registry 入口；忽略元数据分叉，尤其是等级差异）
- `_exec_specs/_current/` 下权威文件清单：
  - `master/ExecSpecMasterConstraints.md`
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
  - `_iteration_control/work_items.md`

### §7.2 Preflight 检查集（轻量）

1. **PF-0：权威位置存在性（轻量）**
   - PASS：`_exec_specs/_current/` 存在，且权威文件清单齐全（见 `§2.1`）。
   - FAIL：缺任一文件 → 停止进入 Session 4，并给唯一 Next：回到 Session 3（重新编译或运行 Post-Compile Gate）。

2. **PF-1：SubPlan 入口可执行性（轻量）**
   - PASS：
     - 存在 `ExecSpecSubPlan_00_INFRASTRUCTURE.md`
     - 至少存在 1 个 `ExecSpecSubPlan_*_INTEGRATION_FINAL.md`
     - 每个 `slice_id` 均存在 `exec_spec_sub_plan.md` + `exec_evidence.md`
     - `slice_id` 与 `spec/verification/` 当前 slice_dir 一一对应（排除 `spec/_verification_archive_*/`）
     - 每个 SubPlan 至少包含两段标题：`SUBPLAN_START_PROTOCOL` 与 `SUBPLAN_COMPLETION_PROTOCOL`（仅检查“标题存在”，不深挖内容）
   - FAIL：缺任一项 → 允许白无常仅做“结构补齐/最小骨架补齐”（不得编造业务命令/真实结果），并复跑 PF-1；仍 FAIL 则停止并触发 HITL。

3. **PF-2：Dashboard Resume 入口（轻量）**
   - PASS：
     - Dashboard 存在 `## Progress Snapshot` 与 `## Inspection Summary`
     - `Progress Snapshot` 中能定位到“唯一 Next”（例如最新条目含 `Next:` 字段）
   - FAIL：允许补齐最小骨架标题与 `📌 待补`，并写回“Preflight 修补摘要”；仍 FAIL 则停止并触发 HITL。

4. **PF-3：未提交变更兜底（如可提交）**
   - 分支判定（固定三类）：可提交 / 不可提交 / 无 Git（见 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.3（EVIDENCE_POLICY）`）
   - 策略（工具无关）：
     - 若可提交且检测到存在未提交变更：执行一次“未提交变更收尾提交（如可提交）”，并把证据写回 Dashboard `Progress Snapshot.Evidence`（建议仅包含 `_exec_specs/_current/` 变更，避免越界）。
     - 若不可提交/无 Git：不阻塞，但必须写 `Evidence ID + 指针 + 原因` 并给唯一 Next。

### §7.3 输出（必须写回 Dashboard）

- 在 Dashboard `Progress Snapshot` 追加 1 条 Preflight 记录：
  - `Status: PASS|FAIL`
  - `Evidence: <commit/PR/Evidence ID>`
  - `Next: <one-next>`（默认推荐下一步：`Proceed: ExecSpecSubPlan_00_INFRASTRUCTURE.md (Round 1)`）
