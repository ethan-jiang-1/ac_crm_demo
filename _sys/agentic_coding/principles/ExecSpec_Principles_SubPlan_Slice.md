# ExecSpec_Principles_SubPlan_Slice.md

## §0 范围与目标（SCOPE_AND_GOAL）

- 范围：只管 `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md` 的结构、槽位、证据口径与禁止项；`exec_evidence.md` 仅记录证据指针，口径见 `ExecSpec_Principles_Constraints.md`。
- 目标：让 slice SubPlan 成为“可执行的执行蓝图”，并让 Inspector (白无常) 能用 **机械判定** 做 PASS/FAIL 与最小骨架修补。
- 依赖：允许引用 `ExecSpec_Principles_Dashboard.md` 与 `ExecSpec_Principles_MasterPlan.md` 的“字段/格式口径”，但不引用它们的实现细节。

## §1 额外要求处理规则（SPEC/Constraints/AICTXT）

- 本文件只定义“必需口径”。任何额外门禁/字段要求，以 spec/constraints/AICTXT 为准并直接并入对应条款。
- 禁止把额外要求放到“待补齐/占位”；必须落盘并标注来源（`[来源: ...]`）。
- 若本文件缺少细化条款，以 spec/constraints/AICTXT 为 SSOT 自行补写，并在 Dashboard 留痕来源。
- 任何“可运行示范/最小启动验证”的证据，必须最终写回 Dashboard `Progress Snapshot`（Dashboard 为执行期状态 SSOT）。

## §2 COMMON 共同条款（slice 必须满足）（COMMON）

- COMMON = 统一口径，不分级别。

### §2.1 文件命名与类型识别（NAMING_AND_TYPE）

- slice 文件名固定：`exec_spec_sub_plan.md`（路径固定为 `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`）。
- 类型识别：以 `SUBPLAN_KEY: SLICE:<slice_id>` 为准（写在 `exec_spec_sub_plan.md` 顶部）。

### §2.2 必需结构（保持顺序）（REQUIRED_STRUCTURE）

> 说明：以下是“必须出现”的结构槽位；具体写法可以自由，但不得缺失或整段空白。

- `## 元信息`
- `## 📚 必读文档`
- `## Goal（目标）`
- `## Strategy（手段）`
- `## Acceptance（验收）`
- `## User Story (expanded)`
- `## Acceptance Criteria (expanded)`
- `## Scenario Collection (expanded)`
- `## Runnable Demo Gate`
- `## SSOT Backfill`
- `## GOAL_COVERAGE + 注释指引`
- `## Code Trace Guidance`
- `## Code Trace（Session 4）`
- `## Runtime Variables Binding（Session 4）`
- `## Code Size Gate（Session 4）`
- `## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL`
- `## Round 计划`
- `## 交付工件 × Evidence`
- `## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL`

**各槽位最低内容要求（用于机械判定“非空且可执行”）**：
- `## 元信息`：至少包含 SubPlan `type`、`phase`、`primary_goal`（GOAL-* 必填）与 `estimated_rounds`。
- `## 📚 必读文档`：至少列出 GOAL/STRUCT/AICTXT 的宿主文件路径（以 Registry 为准）；缺失必须标 `📌 待补`；本节是依赖入口地图（应以“可点击路径清单”为主，避免长叙事）。
- `## Goal（目标）`：至少包含 What/Why/Boundary（不做什么也算 Boundary）。
- `## Strategy（手段）`：至少包含切分/依赖/风险信号的口径（声明式，避免脚本化），并包含 `### Shared Decisions Impact` 小节（Impact + Decision Requests）。
- `## Acceptance（验收）`：至少包含 DoD + Evidence 形态（Git 或 Evidence ID）+ 失败信号。
- `## User Story (expanded)`：必须包含本 slice 的**全部 US 块**（含 id/title/narrative/notes 等原始内容），并标注 Source 路径。
- `## Acceptance Criteria (expanded)`：必须包含完整 AC 列表（保留原编号与顺序），并标注 Source 路径。
- `## Scenario Collection (expanded)`：必须包含完整 SC 列表（保留 `### Scenario:` 与 Given/When/Then），并标注 Source 路径。
- `## Runnable Demo Gate`：若本 slice 有独立可运行验证，则给出 Run/Observe/Evidence；若不适用，必须写 `N/A + 理由 + 指向集成验证位置`。
- `## SSOT Backfill`：当“启动方式/配置事实/入口命令”等关键事实在 STRUCT/AICTXT 缺失时必须补齐，并声明证据落点在 Dashboard。
- `## GOAL_COVERAGE + 注释指引`：至少包含 `primary_us/source_us/sc_ref`（`source_vs` 可选横向校验）。
- `## Code Trace Guidance`：必须出现 `GOAL/TRACE` 关键字，并引用 `primary_us/source_us/sc_ref` 至少其一。
- `## Code Trace（Session 4）`：至少包含 `Core files:`（≥1实现+≥1测试）与 Canonical Block（Single；允许 `N/A` 但必须显式出现），
  并包含 **Traceability Contract（必填）**：
  - `SUBPLAN_REF` / `US_LIST` / `AC_LIST` / `GOAL_ID` / `SC_REF` / `SLICE_ID` / `TARGET_FILES`
  - US 为核心锚点；任一缺失必须写 `SPEC_GAP` 并登记 Dashboard TODO
- `## Runtime Variables Binding（Session 4）`：必须引用 Dashboard `EFFECTIVE_POLICY`（禁止复制变量值）且 `Policy Actions Table` 不为空，行集合需与 AICTXT `Config Contract (Env Vars)` 的键匹配（含 `NO_DEDICATED_PORTS` Sentinel）。
- **排他资源口径**：端口等排他资源在 Prod 必须固定；Dev/Test 用范围并允许选择空闲值；如有“agent 编号映射槽位”规则需遵循；实际值写入 Dashboard/Evidence；Prod 冲突 → STOP + HITL。若需启动长驻服务，必须采用非阻塞启动并记录停止/清理方式。
- `## Code Size Gate（Session 4）`：必须包含 `>600` 评估与 `>800` 必须分拆阈值口径。
- `## Round 计划`：至少 1 个 Round 行。
- `## 交付工件 × Evidence`：至少 1 行（可以先写“计划项”，执行期再回填证据）。
- **自说明要求**：除 `## 📚 必读文档` 外，槽位内容必须自说明（可执行要点 + 验收/边界/风险）；允许附引用，但禁止“只写引用/只写路径”。expanded 槽位必须是完整快照，禁止仅摘要或仅引用替代。

### §2.2.1 槽位填充来源与消化规则（DIGEST_SOURCE_RULES）

> 目标：**摘要槽位**做 2-7 条要点消化；**expanded 槽位**是完整快照（不改写、不删减）。

- `## 元信息`：来自 `spec/spec_variables.md` + MasterPlan（Phase/Estimated Rounds/GOAL 覆盖）。
- `## 📚 必读文档`：基于 Registry 定位 GOAL/STRUCT/AICTXT 宿主文件；路径 + 一句用途说明即可。
- `## Goal（目标）`：消化 `spec/verification/<slice_id>/goal.md`（验收准则与成功定义），写 What/Why/Boundary。
- `## Strategy（手段）`：消化 DESIGN（VS/UID/DM/CONTRACT）+ goal.md 实施要点，提炼关键决策/集成点/风险信号；并补写 `Shared Decisions Impact`（Impact: NONE/REQUESTED + Decision Requests）。
- `## Acceptance（验收）`：消化 goal.md 验收准则 + sc.md 关键场景，写 DoD/Failure/Evidence（摘要），不替代 expanded 槽位。
- `## User Story (expanded)`：从 requirements 宿主文件复制完整 US 块（保持原顺序与原文），
  覆盖本 slice 的 US 集合（按 GOAL `source_us` 列表），并写 `Source:` 路径（可多条）。
- `## Acceptance Criteria (expanded)`：从 AC 宿主文件聚合完整 AC 列表（以 AC.source_us 匹配本 slice 的 source_us 列表，
  可能跨多个 AC 文件），保留原编号与分组，并在 `Source:` 中列出所有 AC 宿主路径（不可只从 US 宿主文件取 AC）。
- `## Scenario Collection (expanded)`：从 `spec/verification/<slice_id>/sc.md` 复制完整 SC（含 Given/When/Then），并写 `Source:` 路径。
- expanded 快照仅复制对应块原文；文件级 YAML front matter 不需复制，除非它就是该块的一部分。
- `## Runnable Demo Gate`：若需要，给出可运行验证入口；否则写 `N/A + 理由 + 集成验证位置`。
- `## SSOT Backfill`：STRUCT/AICTXT 缺失的运行/配置事实，写“补什么 + 证据落点”。
- `## GOAL_COVERAGE + 注释指引`：直接使用 goal.md Front Matter（primary_us/source_us/sc_ref/source_vs）。
- `## Code Trace Guidance`：给出注释落点与字段绑定说明（`primary_us/source_us/sc_ref` 与 GOAL 对齐）。
- `## Code Trace（Session 4）`：结合 STRUCT/设计产物给出“计划改动的核心文件 + 测试文件”，并声明 GOAL/TRACE 注释要落盘；
  同步填充 Traceability Contract（字段来源：US/AC 来自 expanded 快照，GOAL/SC/VS 来自 `spec/verification/<slice_id>/goal.md` 与 `sc.md`，
  `SUBPLAN_REF` 为本文件路径，`TARGET_FILES` 来自 Core files）。
- `## Runtime Variables Binding（Session 4）`：引用 Dashboard `EFFECTIVE_POLICY`，给出 Policy Actions（不复制变量值），并说明这些动作对应 AICTXT `Config Contract (Env Vars)` 中的具体键（若 AICTXT 声明 `NO_DEDICATED_PORTS`，需标注“复用系统端口”而非自造变量）。
- **排他资源口径**：按环境选择端口（Prod 固定、Dev/Test 范围内选空闲）；如有“agent 编号映射槽位”规则需遵循；并把实际值写入 Dashboard/Evidence。若需启动长驻服务，采用非阻塞启动并记录停止/清理方式。
- `## Round 计划`：把 goal.md 实施要点拆成 2-6 个 Round（每轮一个可交付结果）。
- `## 交付工件 × Evidence`：把验收要点映射为交付物，写证据形态（commit/PR/Evidence ID）。

### §2.3 Evidence 口径（统一）（EVIDENCE_POLICY）

- Evidence 优先级：Git commit/PR 优先；否则 `Evidence ID + 证据指针 + 原因`。
- “完成态/通过态”的宣告只允许出现在：
  - Dashboard `Progress Snapshot`（执行期 SSOT）
  - 或 Git 证据（commit/PR）

### §2.4 禁止项（避免误导）（PROHIBITIONS）

- 禁止在 SubPlan 文末宣告“SubPlan 已完成/集成通过/开始下一 Phase”等完成态（应写到 Dashboard）。
- 禁止用“同上/参考上文/参考 MasterPlan”替代 SubPlan 自身的验收槽位或执行协议槽位。
- 禁止使用“详见模板/参见模板/参考其他文件/见上文”等句式作为槽位内容替身。
- 允许写“Exit Criteria / 完成标准”（描述性）与 `<待执行>`（状态占位），但不得声称已通过。

### §2.5 弱模型高频错误门禁（机械可判定）（WEAK_MODEL_GATES）

- 禁止占位符：SubPlan 不允许出现 `<待Step X生成>` 一类“假完成”占位符。
- 禁止缺失关键标题：若缺失 §2.2 任一必需标题，判定为 FAIL（需要重写或补齐）。
- 计划期硬门禁（防抢跑实施）：
  - 禁止出现可执行实现语句/命令（如 `npm install`/`pip install`/`git commit`）。
  - 禁止出现带语言标签的代码块（如 ```python/```typescript/```javascript）。
- 范围完整性门禁（NO_SKIP_MERGE）：
  - `## Round 计划` 不允许出现 `SKIP/MERGE/DEFER` 或 `跳过/合并/省略/裁剪/缩减` 等字样。
  - 如需调整范围：必须回到 Session 3 重新编译或触发 HITL 获得授权（不得在 SubPlan 内自裁）。
- 允许出现于明确的 **Session 4** 小节或标注“示例，不可执行”的说明段。
- 若代码块出现在 expanded 快照槽位且包含 `Source:` 行 → 允许通过（视为只读快照，禁止执行其中命令）。

### §2.6 代码/测试注释纪律（GOAL + TRACE，面向 Session 4）（GOAL_TRACE_COMMENT_DISCIPLINE）

- 最小要求（所有语言）：在核心代码/测试/配置附近写 `GOAL: <GOAL-ID>`（或语言等效注释语法）。
- `TRACE:`（推荐，关键文件）：用 key/value 形式给出 `source_*` 的可审阅入口（不替代 spec/front matter 的权威追溯字段）。
- Traceability Contract 中的 US/AC/GOAL/SC/VS 必须能在代码注释中找到落点；不得自造字段或改写来源。
- 单一主 GOAL 文件：
  - `GOAL:` 必须是具体 `GOAL-...`；若出现 `TRACE:`，必须包含 `source_goal` 且与 `GOAL:` 完全一致。
  - `primary_us/source_us/sc_ref` 以 Registry 定位到的 GOAL 宿主文件为准；`source_vs` 仅可选横向校验（不自造）。
- 无注释语法的文件（例如 JSON）：不得硬写伪注释；改在同目录 README/说明文件记录 `GOAL/TRACE`，并在 Dashboard 留证据指针。
- 代码体量门槛（执行期纪律）：单文件 `>600` 必须评估分拆；`>800` 必须分拆后再进入下一 Round/提交（与 `Code Size Gate（Session 4）` 槽位一致）。

## §3 Runnable Demo Gate（slice 可选）（RUNNABLE_DEMO_GATE）

- 若 slice 需要独立可运行示范：
  - `Run`：至少 1 条可执行命令或入口指针
  - `Observe`：最小可观察信号（端口/healthcheck/API smoke/job 输出/测试摘要）
  - `Evidence`：证据写回口径（Dashboard `Progress Snapshot` 为准；Git 优先）
- 若不适用：写 `N/A + 理由 + 指向 INTEGRATION_PHASE/FINAL 的验证入口`。

## §4 执行期协议字段（编译期必须存在）（SESSION4_PROTOCOL_FIELDS）

### §4.1 SUBPLAN_START_PROTOCOL（启动协议）（SUBPLAN_START_PROTOCOL）

- 必须包含“未提交变更收尾提交（如可提交）”的动作槽位：
  - 若 `.git/` 可用且可提交：检测是否存在未提交变更；若存在则做一次 `carryover commit` 后再开始本 SubPlan
  - 若不可提交/无 Git：跳过提交，但必须写回 Dashboard（原因 + Evidence 口径）
- 必须包含“既有实现 delta 自检（DRY 守卫）”动作槽位：
  - 读取现有代码/测试中的 `GOAL:`/`TRACE:` 注释与上一轮 `exec_evidence`，列出“保留/新增/移除”差值
  - 必须在 Dashboard `Progress Snapshot` 或 `_iteration_control/work_items.md` 写入 Delta 记录（进入 Round 1 前完成）
  - **DRY 强制**：任何代码改动前必须完成该自检；若 `NO_DELTA` 则禁止重复实现
  - 若无需新增实现（差值为空），必须写 `NO_DELTA` + 证据，并可直接把 SubPlan 标记为完成（禁止重新实现）
- 必须包含“Dashboard Start 记录”的动作槽位：
  - 进入本 SubPlan / Round 1 时，在 Dashboard `Progress Snapshot` 追加 Start 记录（含 Evidence + Next）

### §4.2 SUBPLAN_COMPLETION_PROTOCOL（完结协议）（SUBPLAN_COMPLETION_PROTOCOL）

- 必须命中五项槽位标签（固定 token，便于机械判定）：
  - `DASHBOARD_UPDATE:`
  - `TESTS:`
  - `EVIDENCE:`
  - `TRACEABILITY:`
  - `NEXT:`
- 槽位语义要求（避免空标签）：
  - `DASHBOARD_UPDATE:` 明确写回 `Progress Snapshot`（Evidence + Next）
  - `TESTS:` 至少给出 1 条关键门禁结果的记录口径（PASS/FAIL + 摘要/通过率）
  - `EVIDENCE:` 明确本 SubPlan 的证据形态（commit/PR 或 Evidence ID）
  - `TRACEABILITY:` 至少给出 1 个文件头 + 1 个核心函数/测试的追溯标记落点（路径 + 证据）
  - `NEXT:` 只给 1 个推荐下一步（`Proceed: <Next SubPlan file> (Round 1)`）

## §5 GOAL-* 类型条款（补充说明）（GOAL_TYPE_RULES）

- 必须绑定清晰 GOAL 锚点（与 GOAL/VS/US 一致），并在 `GOAL_COVERAGE` 中给出覆盖声明。
- `Code Trace（Session 4）` 至少包含：
  - `Core files:` 清单（至少 1 个实现文件 + 1 个测试文件）
  - Canonical Block（Single-goal）至少出现一行或 `N/A`
  - Traceability Contract（US/AC/GOAL/SC/VS + SUBPLAN_REF + TARGET_FILES）
- 若使用 `upstream_us`：`TRACE.source_us` 必须与之对齐（不可自造）。
- 若存在缺口：必须使用 `Missing Fields:` 的逐行格式显式表达。

## §6 预留：执行细化（占位）（RESERVED_EXECUTION_DETAILS）

- 预留给可选执行细化条款，当前不做强制约束。

## §7 预留：审计与指标（占位）（RESERVED_AUDIT_METRICS）

- 预留给审计/指标类可选口径，当前不做强制约束。

## §8 必需口径速览（REQUIRED_QUICK_CHECK）

- 必须满足本文件 `§2（COMMON）`、`§3（RUNNABLE_DEMO_GATE）`、`§4（SESSION4_PROTOCOL_FIELDS）` 的共同条款（结构/槽位/证据/禁止项/协议字段），并能用 `§10（POST_BUILD_MECHANICAL_CHECKS）` 的机械检查得到 PASS。
- 关键抽取点（必需口径必须覆盖）：
  - 标准结构与必需标题（§2.2）
  - SUBPLAN_START_PROTOCOL / SUBPLAN_COMPLETION_PROTOCOL（§4）
  - Traceability Contract 必需字段（§2.2 / §10.6）
  - 禁止完成态宣告与占位符清零（§2.4/§2.5）

## §9 模板索引（TEMPLATE_INDEX）

> 模板文件仅做“可复制骨架”，SSOT 仍以本文件条款为准。

- slice：`_sys/agentic_coding/templates/ExecSpec_Template_SliceSubPlan.md`

## §10 编译后机械检查（Inspector/Builder 共用，弱模型兜底）（POST_BUILD_MECHANICAL_CHECKS）

> 说明：以下检查点强调“机械可判定”，用于编译后 Gate 与执行前 Preflight；不依赖语义理解。

### §10.1 必需标题存在性（REQUIRED_TITLES_CHECK）

- SubPlan 必须包含并保持顺序：见 `§2.2（REQUIRED_STRUCTURE）`（缺失任一标题 → FAIL）。

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`exec_spec_sub_plan.md`）
- 判定规则（机械匹配即可）：
  - 必需标题（按顺序）必须全部出现，且它们的首次出现位置必须严格递增（乱序/缺失任一 → FAIL）：
    - `## 元信息`
    - `## 📚 必读文档`
    - `## Goal（目标）`
    - `## Strategy（手段）`
    - `## Acceptance（验收）`
    - `## User Story (expanded)`
    - `## Acceptance Criteria (expanded)`
    - `## Scenario Collection (expanded)`
    - `## Runnable Demo Gate`
    - `## SSOT Backfill`
    - `## GOAL_COVERAGE + 注释指引`
    - `## Code Trace Guidance`
    - `## Code Trace（Session 4）`
    - `## Runtime Variables Binding（Session 4）`
    - `## Code Size Gate（Session 4）`
    - `## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL`
    - `## Round 计划`
    - `## 交付工件 × Evidence`（或等价标题，但必须含 `Evidence` 字样）
    - `## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL`

### §10.2 占位符清零（禁止“假完成”）（PLACEHOLDER_PURGE_CHECK）

- SubPlan 不允许出现 `<待Step X生成>` 一类“假完成”占位符。
- 推荐检索：关键字 `<待Step`（对 `_exec_specs/_current/` 权威文件全量检索）

**检查算法（声明式，工具无关）**：
- 输入：`_exec_specs/_current/` 权威文件全集合（master + _subplans_* + _iteration_control）
- 判定规则（机械匹配即可）：
  - 命中任意一个“明显模板未填充”标记即 FAIL（不区分文件类型）：
    - `<待Step`
    - `<TBD`
    - `{{...}}`

### §10.3 禁止完成态宣告（防误导）（NO_COMPLETION_CLAIMS_CHECK）

- SubPlan 文末禁止宣告：`集成通过`、`开始 Phase`、`SubPlan <数字> 完成` 等完成态。
- 推荐检索：
  - 关键字：`集成通过`、`开始 Phase`
  - 模式：`SubPlan <数字> 完成`（允许空格变体）

**检查算法（声明式，工具无关）**：
- 输入：`_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
- 判定规则（机械匹配即可）：
  - 命中任意一种完成态宣告即 FAIL：
    - 包含文本：`集成通过`
    - 包含文本：`开始 Phase`（允许空格变体）
    - 匹配模式：`SubPlan <数字> 完成`

### §10.4 执行期协议槽位标签（必须可命中）（PROTOCOL_SLOT_LABELS_CHECK）

- `SUBPLAN_COMPLETION_PROTOCOL` 必须包含五项槽位标签：
  `DASHBOARD_UPDATE:`/`TESTS:`/`EVIDENCE:`/`TRACEABILITY:`/`NEXT:`（缺失任一 → FAIL）。
- `SUBPLAN_START_PROTOCOL` 必须包含：
  - “未提交变更收尾提交（如可提交）”
  - “既有实现 delta 自检（DRY 守卫）”
  - “Dashboard Start 记录”

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`exec_spec_sub_plan.md`）
- 判定规则（机械匹配即可）：
  - completion 协议必须命中五项槽位标签（缺任一 → FAIL）：
    - `DASHBOARD_UPDATE:`
    - `TESTS:`
    - `EVIDENCE:`
    - `TRACEABILITY:`
    - `NEXT:`
  - 五项槽位标签的“值”不得为空（例如不能是 `DASHBOARD_UPDATE:` 后直接换行；允许 `📌 待补` 但必须明确）。
  - start 协议必须包含以下提示（缺任一 → FAIL）：
    - “未提交变更收尾提交（如可提交）”
    - “既有实现 delta 自检（DRY 守卫）”
    - “Dashboard Start 记录”
  - DRY 守卫槽位不得为空；必须包含 `保留/新增/移除` 中任一关键词，或显式写 `NO_DELTA`（占位符/空行 → FAIL）。

### §10.5 expanded 快照槽位完整性（EXPANDED_SNAPSHOT_CHECK）

- `User Story (expanded)` 必须包含 `Source:` 行，且其后至少 1 行正文。
- `Acceptance Criteria (expanded)` 必须包含 `Source:` 行，且至少 1 条 AC（`-` 或 `1.`）。
- `Scenario Collection (expanded)` 必须包含 `Source:` 行，且至少 1 个 `### Scenario:`，
  并包含 Given/When/Then（每个至少 1 行）。
- `Code Trace Guidance` 必须包含 `GOAL/TRACE`，并出现 `primary_us/source_us/sc_ref` 中任一字段。

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`exec_spec_sub_plan.md`）
- 判定规则（机械匹配即可）：
  - `User Story (expanded)`：
    - 命中 `Source:`，且该 section 内存在至少 1 行非空正文
  - `Acceptance Criteria (expanded)`：
    - 命中 `Source:`，且该 section 内存在至少 1 行以 `- ` 或 `1.` 开头的条目
  - `Scenario Collection (expanded)`：
    - 命中 `Source:`，且该 section 内存在 `### Scenario:` + `Given` + `When` + `Then`
  - `Code Trace Guidance`：
    - 命中 `GOAL/TRACE`，且命中 `primary_us` 或 `source_us` 或 `sc_ref`

### §10.6 Traceability Contract 完整性（TRACEABILITY_CONTRACT_CHECK）

- `Code Trace（Session 4）` 内必须包含 `Traceability Contract` 标题或固定 token。
- 必需键：`SUBPLAN_REF` / `US_LIST` / `AC_LIST` / `GOAL_ID` / `SC_REF` / `SLICE_ID` / `TARGET_FILES`
- `US_LIST` 与 `AC_LIST` 必须至少包含 1 条（可多行）
- 任一缺失 → FAIL
