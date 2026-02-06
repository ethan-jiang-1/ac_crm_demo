# ExecSpec_Principles_SubPlan_NonSlice_Integration.md

## §0 范围与目标（SCOPE_AND_GOAL）

- 范围：只管 `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_{NN}_INTEGRATION_PHASE{N}.md` 与 `ExecSpecSubPlan_{NN}_INTEGRATION_FINAL.md` 的结构、槽位、证据口径与禁止项。
- 目标：让 Integration SubPlan 成为“可执行的执行蓝图”，并让 Inspector (白无常) 能用 **机械判定** 做 PASS/FAIL 与最小骨架修补。
- 依赖：允许引用 `ExecSpec_Principles_Dashboard.md` 与 `ExecSpec_Principles_MasterPlan.md` 的“字段/格式口径”，但不引用它们的实现细节。

## §1 额外要求处理规则（SPEC/Constraints/AICTXT）

- 本文件只定义“必需口径”。任何额外门禁/字段要求，以 spec/constraints/AICTXT 为准并直接并入对应条款。
- 禁止把额外要求放到“待补齐/占位”；必须落盘并标注来源（`[来源: ...]`）。
- 若本文件缺少细化条款，以 spec/constraints/AICTXT 为 SSOT 自行补写，并在 Dashboard 留痕来源。
- 任何“可运行示范/最小启动验证”的证据，必须最终写回 Dashboard `Progress Snapshot`（Dashboard 为执行期状态 SSOT）。

## §2 COMMON 共同条款（Integration 必须满足）（COMMON）

- COMMON = 统一口径，不分级别。

### §2.1 文件命名与类型识别（NAMING_AND_TYPE）

- non-slice 文件名格式：`ExecSpecSubPlan_{两位序号}_{TYPE}.md`（仅用于 INTEGRATION_PHASE/INTEGRATION_FINAL）。
- 类型识别：
  - `..._INTEGRATION_PHASE{N}_...` → INTEGRATION_PHASE{N}
  - `..._INTEGRATION_FINAL_...` → INTEGRATION_FINAL

### §2.2 必需结构（保持顺序）（REQUIRED_STRUCTURE）

> 说明：以下是“必须出现”的结构槽位；具体写法可以自由，但不得缺失或整段空白。

- `## 元信息`
- `## 📚 必读文档`
- `## Goal（目标）`
- `## Strategy（手段）`
- `## Acceptance（验收）`
- `## Runnable Demo Gate`
- `## SSOT Backfill`
- `## Integrated Slice Snapshot (expanded)`
- `## Run Entry Snapshot (expanded)`
- `## Quality Gate Snapshot (expanded)`
- `## GOAL_COVERAGE + 注释指引`
- `## Code Trace（Session 4）`
- `## Runtime Variables Binding（Session 4）`
- `## Code Size Gate（Session 4）`
- `## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL`
- `## Round 计划`
- `## 交付工件 × Evidence`
- `## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL`

**各槽位最低内容要求（用于机械判定“非空且可执行”）**：
- `## 元信息`：至少包含 SubPlan `type`、`phase`、`primary_goal`（建议 `INTEGRATION_PHASE{N}` 或 `INTEGRATION_FINAL`）与 `estimated_rounds`。
- `## 📚 必读文档`：至少列出 STRUCT/AICTXT 与关键 slice 的入口路径；缺失必须标 `📌 待补`。
- `## Goal（目标）`：至少包含 What/Why/Boundary（明确“整合哪些能力、保证哪些入口可运行”）。
- `## Strategy（手段）`：至少包含集成顺序/依赖/风险信号的口径（声明式，避免脚本化）。
- `## Acceptance（验收）`：至少包含 DoD + Evidence 形态（Git 或 Evidence ID）+ 失败信号。
- `## Runnable Demo Gate`：Integration 强制填写 Run/Observe/Evidence（见 §3.1）。
- `## SSOT Backfill`：当“启动方式/配置事实/入口命令”等关键事实在 STRUCT/AICTXT 缺失时必须补齐，并声明证据落点在 Dashboard。
- `## Integrated Slice Snapshot (expanded)`：展开本次集成覆盖的 slice/GOAL/US/SC 入口清单；
  必须包含 `Source:`，必要时可压缩但需保留可执行清单。
- `## Run Entry Snapshot (expanded)`：展开系统运行入口与最小可观察信号（来自 STRUCT/AICTXT）；
  必须包含 `Source:`，必要时可压缩但需保留 Run/Observe。
- `## Quality Gate Snapshot (expanded)`：展开关键门禁阈值/失败信号摘要（来自 constraints/AICTXT）；
  必须包含 `Source:`，必要时可压缩但需保留 Gate 关键点。
- `## GOAL_COVERAGE + 注释指引`：至少包含 `related_goal/related_vs`（多目标集合）；可补充 `related_us/related_sc`。
- `## Code Trace（Session 4）`：至少包含 `Core files:`（≥1实现+≥1测试）与 Canonical Block（Multi；允许 `N/A` 但必须显式出现）。
- `## Runtime Variables Binding（Session 4）`：必须引用 Dashboard `EFFECTIVE_POLICY`（禁止复制变量值）且 `Policy Actions Table` 不为空，行集合需与 AICTXT `Config Contract (Env Vars)` 的键一致（含 `NO_DEDICATED_PORTS` Sentinel）。
- **排他资源口径**：端口等排他资源在 Prod 必须固定；Dev/Test 用范围并允许选择空闲值；如有“agent 编号映射槽位”规则需遵循；实际值写入 Dashboard/Evidence；Prod 冲突 → STOP + HITL。若需启动长驻服务，必须采用非阻塞启动并记录停止/清理方式。
- `## Code Size Gate（Session 4）`：必须包含 `>600` 评估与 `>800` 必须分拆阈值口径。
- `## Round 计划`：至少 1 个 Round 行（集成中常见 2-4 轮）。
- `## 交付工件 × Evidence`：至少 1 行（可以先写“计划项”，执行期再回填证据）。
- **自说明要求**：除 `## 📚 必读文档` 外，槽位内容必须自说明（可执行要点 + 验收/边界/风险）；允许附引用，但禁止“只写引用/只写路径”。

### §2.2.1 槽位填充来源与消化规则（DIGEST_SOURCE_RULES）

> 目标：从 `spec/` 抽取并**消化**为可执行要点（2-7条要点），而不是复读或只留引用。

- `## 元信息`：来自 `spec/spec_variables.md` + MasterPlan（Phase/Estimated Rounds/Integration 覆盖）。
- `## 📚 必读文档`：优先 Registry 的 STRUCT/AICTXT；补充被集成的 slice 入口。
- `## Goal（目标）`：消化已完成的 slice 交付物与系统级验收要求。
- `## Strategy（手段）`：提炼集成顺序、冲突点与回滚信号。
- `## Acceptance（验收）`：聚焦“能跑起来/能通过最小回归”的 DoD。
- `## Runnable Demo Gate`：必须给出 Run/Observe/Evidence（见 §3.1）。
- `## SSOT Backfill`：STRUCT/AICTXT 缺失的运行/配置事实，写“补什么 + 证据落点”。
- `## Integrated Slice Snapshot (expanded)`：汇总被集成的 slice/GOAL/US/SC 入口（可压缩但必须标 Source）。
- `## Run Entry Snapshot (expanded)`：复制系统运行入口/观察信号（可压缩但必须标 Source）。
- `## Quality Gate Snapshot (expanded)`：复制门禁阈值/失败信号摘要（可压缩但必须标 Source）。
- `## GOAL_COVERAGE + 注释指引`：使用 `related_goal/related_vs`，必要时补充 `related_us/related_sc`。
- `## Code Trace（Session 4）`：给出“计划改动的核心文件 + 测试文件”，并声明 GOAL/TRACE 注释要落盘。
- `## Runtime Variables Binding（Session 4）`：引用 Dashboard `EFFECTIVE_POLICY`，给出 Policy Actions（不复制变量值），并注明这些动作对应 AICTXT `Config Contract (Env Vars)` 中的键（若 AICTXT 声明 `NO_DEDICATED_PORTS`，需写清楚“复用系统端口/外部配置”而非自造变量名）。
- **排他资源口径**：按环境选择端口（Prod 固定、Dev/Test 范围内选空闲）；如有“agent 编号映射槽位”规则需遵循；并把实际值写入 Dashboard/Evidence。若需启动长驻服务，采用非阻塞启动并记录停止/清理方式。
- `## Round 计划`：拆分为集成前置、集成验证、回归修复等 2-4 轮。
- `## 交付工件 × Evidence`：把验收要点映射为交付物，写证据形态（commit/PR/Evidence ID）。

### §2.2.2 Expanded Snapshot 压缩规则（CONDENSED_SNAPSHOT_RULES）

- 默认完整展开；仅在内容过长且影响执行阅读时允许压缩。
- 压缩格式必须包含：`Condensed: yes + reason`、`Key Facts`、`Detail Pointers`、`Source:`
- `Detail Pointers` 必须给出原始文件路径 + 章节名/检索关键词。
- 任何不确定 → 不压缩，保留原文。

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
  - 例外：若命令/代码块出现在 expanded snapshot 章节且包含 `Source:`（或 `Condensed:`），视为只读快照，允许通过。
- 范围完整性门禁（NO_SKIP_MERGE）：
  - `## Round 计划` 不允许出现 `SKIP/MERGE/DEFER` 或 `跳过/合并/省略/裁剪/缩减` 等字样。
  - 如需调整范围：必须回到 Session 3 重新编译或触发 HITL 获得授权（不得在 SubPlan 内自裁）。
  - 允许出现于明确的 **Session 4** 小节或标注“示例，不可执行”的说明段。

### §2.6 代码/测试注释纪律（GOAL + TRACE，面向 Session 4）（GOAL_TRACE_COMMENT_DISCIPLINE）

- 最小要求（所有语言）：在核心代码/测试/配置附近写 `GOAL: INTEGRATION`（或语言等效注释语法）。
- `TRACE:`（推荐，关键文件）：用 key/value 形式给出 `related_*` 的可审阅入口（不替代 spec/front matter 的权威追溯字段）。
- 天然多来源文件（Integration/共享 utils）：
  - `GOAL:` 写 `INTEGRATION`；用 `related_goal/related_vs/related_us/related_sc` 表达集合。
- 无注释语法的文件（例如 JSON）：不得硬写伪注释；改在同目录 README/说明文件记录 `GOAL/TRACE`，并在 Dashboard 留证据指针。
- 代码体量门槛（执行期纪律）：单文件 `>600` 必须评估分拆；`>800` 必须分拆后再进入下一 Round/提交（与 `Code Size Gate（Session 4）` 槽位一致）。

## §3 Runnable Demo Gate（Integration 强制）（RUNNABLE_DEMO_GATE）

### §3.1 INTEGRATION_PHASE / INTEGRATION_FINAL：可运行示范（必需槽位）（INTEGRATION_RUNNABLE_DEMO_REQUIREMENT）

- 明确项目形态：UI / API / Job / Library（至少命中其一）
- 至少 1 条“怎么验证示范成功”的可执行描述（可命令、可步骤、可脚本入口）
- Evidence 必须写回 Dashboard `Progress Snapshot`
- 若存在并发 slice：Runnable Demo Gate 必须包含前置条件“Drift Convergence 清单已裁决并同步到 SSOT”（Evidence 指向 Dashboard）

## §4 执行期协议字段（编译期必须存在）（SESSION4_PROTOCOL_FIELDS）

### §4.1 SUBPLAN_START_PROTOCOL（启动协议）（SUBPLAN_START_PROTOCOL）

- 必须包含“未提交变更收尾提交（如可提交）”的动作槽位：
  - 若 `.git/` 可用且可提交：检测是否存在未提交变更；若存在则做一次 `carryover commit` 后再开始本 SubPlan
  - 若不可提交/无 Git：跳过提交，但必须写回 Dashboard（原因 + Evidence 口径）
- 必须包含“既有实现 delta 自检（DRY 守卫）”动作槽位：
  - 复用已完成 slice/非 slice 的实现，列出“已存在/新增/移除”的集成对象，避免重复造轮子
  - 必须在 Dashboard `Progress Snapshot` 或 `_iteration_control/work_items.md` 写入 Delta 记录（进入 Round 1 前完成）
  - 若仅需验证现有功能，必须写 `NO_DELTA` + 证据，并可直接进入回归验证
- 必须包含“Dashboard Start 记录”的动作槽位：
  - 进入本 SubPlan / Round 1 时，在 Dashboard `Progress Snapshot` 追加 Start 记录（含 Evidence + Next）

### §4.2 SUBPLAN_COMPLETION_PROTOCOL（完结协议）（SUBPLAN_COMPLETION_PROTOCOL）

- 必须命中四项槽位标签（固定 token，便于机械判定）：
  - `DASHBOARD_UPDATE:`
  - `TESTS:`
  - `EVIDENCE:`
  - `NEXT:`
- 槽位语义要求（避免空标签）：
  - `DASHBOARD_UPDATE:` 明确写回 `Progress Snapshot`（Evidence + Next）
  - `TESTS:` 至少给出 1 条关键门禁结果的记录口径（PASS/FAIL + 摘要/通过率）
  - `EVIDENCE:` 明确本 SubPlan 的证据形态（commit/PR 或 Evidence ID）
  - `NEXT:` 只给 1 个推荐下一步（`Proceed: <Next SubPlan file> (Round 1)`）

## §5 Integration 类型条款（补充说明）（INTEGRATION_RULES）

### §5.1 INTEGRATION_PHASE{N}（INTEGRATION_PHASE_RULES）

- 必须在 `Strategy/Acceptance` 明确集成目标、边界与失败信号。
- 必须在 Runnable Demo Gate 提供“可运行示范”的可执行验收槽位（见 §3.1）。
- 必须能在 MasterPlan 的 `INTEGRATION_POINTS_TABLE` 中定位到本 Phase（N 递增且不重复；见 `ExecSpec_Principles_MasterPlan.md` `§1.4（INTEGRATION_CADENCE_OUTPUT）`）。

### §5.2 INTEGRATION_FINAL（INTEGRATION_FINAL_RULES）

- 必须以“最终可运行示范 + 最小回归证据”为核心验收口径。
- 必须能被 Dashboard 定位为“最终收尾入口”（最终证据与下一步收尾动作必须可推导）。
- MasterPlan 中必须包含对 FINAL 的静态编排声明，并能在 `Integration Points` 或 `INTEGRATION_POINTS_TABLE` 中定位到最终集成点（见 `ExecSpec_Principles_MasterPlan.md` `§1.2（MASTERPLAN_REQUIRED_SECTIONS）/§1.4（INTEGRATION_CADENCE_OUTPUT）`）。

## §6 预留：执行细化（占位）（RESERVED_EXECUTION_DETAILS）

- 预留给可选执行细化条款，当前不做强制约束。

## §7 预留：审计与指标（占位）（RESERVED_AUDIT_METRICS）

- 预留给审计/指标类可选口径，当前不做强制约束。

## §8 必需口径速览（REQUIRED_QUICK_CHECK）

- 必须满足本文件 `§2（COMMON）`、`§3（RUNNABLE_DEMO_GATE）`、`§4（SESSION4_PROTOCOL_FIELDS）` 的共同条款（结构/槽位/证据/禁止项/协议字段），并能用 `§10（POST_BUILD_MECHANICAL_CHECKS）` 的机械检查得到 PASS。
- 关键抽取点（必需口径必须覆盖）：
  - 标准结构与必需标题（§2.2）
  - Runnable Demo Gate（§3）
  - Expanded Snapshot 自包含（§2.2 / §10.5）
  - SUBPLAN_START_PROTOCOL / SUBPLAN_COMPLETION_PROTOCOL（§4）
  - 禁止完成态宣告与占位符清零（§2.4/§2.5）

## §9 模板索引（TEMPLATE_INDEX）

> 模板文件仅做“可复制骨架”，SSOT 仍以本文件条款为准。

- INTEGRATION_PHASE/FINAL：`_sys/agentic_coding/templates/ExecSpec_Template_NonSlice_Integration.md`

## §10 编译后机械检查（Inspector/Builder 共用，弱模型兜底）（POST_BUILD_MECHANICAL_CHECKS）

> 说明：以下检查点强调“机械可判定”，用于编译后 Gate 与执行前 Preflight；不依赖语义理解。

### §10.1 必需标题存在性（REQUIRED_TITLES_CHECK）

- SubPlan 必须包含并保持顺序：见 `§2.2（REQUIRED_STRUCTURE）`（缺失任一标题 → FAIL）。

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`ExecSpecSubPlan_{NN}_INTEGRATION_*.md`）
- 判定规则（机械匹配即可）：
  - 必需标题（按顺序）必须全部出现，且它们的首次出现位置必须严格递增（乱序/缺失任一 → FAIL）：
    - `## 元信息`
    - `## 📚 必读文档`
    - `## Goal（目标）`
    - `## Strategy（手段）`
    - `## Acceptance（验收）`
    - `## Runnable Demo Gate`
    - `## SSOT Backfill`
    - `## Integrated Slice Snapshot (expanded)`
    - `## Run Entry Snapshot (expanded)`
    - `## Quality Gate Snapshot (expanded)`
    - `## GOAL_COVERAGE + 注释指引`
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
- 输入：`_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md`
- 判定规则（机械匹配即可）：
  - 命中任意一种完成态宣告即 FAIL：
    - 包含文本：`集成通过`
    - 包含文本：`开始 Phase`（允许空格变体）
    - 匹配模式：`SubPlan <数字> 完成`

### §10.4 执行期协议槽位标签（必须可命中）（PROTOCOL_SLOT_LABELS_CHECK）

- `SUBPLAN_COMPLETION_PROTOCOL` 必须包含四项槽位标签：`DASHBOARD_UPDATE:`/`TESTS:`/`EVIDENCE:`/`NEXT:`（缺失任一 → FAIL）。
- `SUBPLAN_START_PROTOCOL` 必须包含：
  - “未提交变更收尾提交（如可提交）”
  - “Dashboard Start 记录”

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`ExecSpecSubPlan_{NN}_INTEGRATION_*.md`）
- 判定规则（机械匹配即可）：
  - completion 协议必须命中四项槽位标签（缺任一 → FAIL）：
    - `DASHBOARD_UPDATE:`
    - `TESTS:`
    - `EVIDENCE:`
    - `NEXT:`
  - 四项槽位标签的“值”不得为空（例如不能是 `DASHBOARD_UPDATE:` 后直接换行；允许 `📌 待补` 但必须明确）。
  - start 协议必须包含以下提示（缺任一 → FAIL）：
    - “未提交变更收尾提交（如可提交）”
    - “既有实现 delta 自检（DRY 守卫）”
    - “Dashboard Start 记录”

### §10.5 Expanded Snapshot 完整性（INTEGRATION_SNAPSHOT_CHECK）

- 必须包含三个 expanded 章节且非空：Integrated Slice / Run Entry / Quality Gate。
- 每个 expanded 章节必须包含 `Source:` 行。
- 若使用压缩：必须包含 `Condensed:` + `Key Facts` + `Detail Pointers`。
  - 若 `Condensed: yes`，必须出现 `Reason:` 行。

**检查算法（声明式，工具无关）**：
- 输入：单个 Integration SubPlan 文件
- 判定规则（机械匹配即可）：
  - 章节标题存在：`Integrated Slice Snapshot (expanded)`、`Run Entry Snapshot (expanded)`、
    `Quality Gate Snapshot (expanded)`
  - 每个章节至少包含 `Source:` 与 1 行正文
  - 若出现 `Condensed:`，则必须同时出现 `Key Facts` 与 `Detail Pointers`
  - 若出现 `Condensed: yes`，则必须出现 `Reason:`
  - 任一不满足 → FAIL
  - DRY 守卫槽位不得为空；必须包含 `保留/新增/移除` 中任一关键词，或显式写 `NO_DELTA`（占位符/空行 → FAIL）。
