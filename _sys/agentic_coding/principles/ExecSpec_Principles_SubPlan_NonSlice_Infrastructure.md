# ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md

## §0 范围与目标（SCOPE_AND_GOAL）

- 范围：只管 `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_{NN}_INFRASTRUCTURE.md` 的结构、槽位、证据口径与禁止项。
- 目标：让 INFRA SubPlan 成为“可执行的执行蓝图”，并让 Inspector (白无常) 能用 **机械判定** 做 PASS/FAIL 与最小骨架修补。
- 依赖：允许引用 `ExecSpec_Principles_Dashboard.md` 与 `ExecSpec_Principles_MasterPlan.md` 的“字段/格式口径”，但不引用它们的实现细节。

## §1 额外要求处理规则（SPEC/Constraints/AICTXT）

- 本文件只定义“必需口径”。任何额外门禁/字段要求，以 spec/constraints/AICTXT 为准并直接并入对应条款。
- 禁止把额外要求放到“待补齐/占位”；必须落盘并标注来源（`[来源: ...]`）。
- 若本文件缺少细化条款，以 spec/constraints/AICTXT 为 SSOT 自行补写，并在 Dashboard 留痕来源。
- 任何“可运行示范/最小启动验证”的证据，必须最终写回 Dashboard `Progress Snapshot`（Dashboard 为执行期状态 SSOT）。

## §2 COMMON 共同条款（INFRA 必须满足）（COMMON）

- COMMON = 统一口径，不分级别。

### §2.1 文件命名与类型识别（NAMING_AND_TYPE）

- non-slice 文件名格式：`ExecSpecSubPlan_{两位序号}_INFRASTRUCTURE.md`。
- 类型识别：以文件名 `INFRASTRUCTURE` 为准。

### §2.2 必需结构（保持顺序）（REQUIRED_STRUCTURE）

> 说明：以下是“必须出现”的结构槽位；具体写法可以自由，但不得缺失或整段空白。

- `## 元信息`
- `## 📚 必读文档`
- `## Goal（目标）`
- `## Strategy（手段）`
- `## Acceptance（验收）`
- `## Runnable Demo Gate`
- `## SSOT Backfill`
- `## STRUCT Snapshot (expanded)`
- `## AICTXT Snapshot (expanded)`
- `## Config Contract Snapshot (expanded)`
- `## Toolchain Baseline Snapshot (expanded)`
- `## GOAL_COVERAGE + 注释指引`
- `## Code Trace（Session 4）`
- `## Runtime Variables Binding（Session 4）`
- `## Code Size Gate（Session 4）`
- `## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL`
- `## Round 计划`
- `## 交付工件 × Evidence`
- `## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL`

**各槽位最低内容要求（用于机械判定“非空且可执行”）**：
- `## 元信息`：至少包含 SubPlan `type`、`phase`、`primary_goal`（建议 `INFRA`/`STRUCT`）与 `estimated_rounds`。
- `## 📚 必读文档`：至少列出 STRUCT/AICTXT 的宿主文件路径（以 Registry 为准）；必要时补充 Requirements/Design 入口；缺失必须标 `📌 待补`。
- `## Goal（目标）`：至少包含 What/Why/Boundary（明确“建立哪些基础能力”，以及不做什么）；
  必须覆盖 **所选技术栈的工具链与测试环境就绪**（以 AICTXT/STRUCT 为准）。
- `## Strategy（手段）`：至少包含切分/依赖/风险信号的口径（声明式，避免脚本化）；
  必须说明 **工具链 Verify/Provision/Validate** 与 **TDD 环境注入/测试数据** 的落地顺序与依赖（对齐 AICTXT）。
- `## Acceptance（验收）`：至少包含 DoD + Evidence 形态（Git 或 Evidence ID）+ 失败信号；
  必须包含 **工具链已验证可运行**、**TDD 运行入口可用** 与 **测试环境注入路径明确** 的验收要点。
- `## Runnable Demo Gate`：INFRA 强制填写 Run/Observe/Evidence（见 §3.1）；
  Run 必须包含 **TDD 最小运行验证**（若 AICTXT 有明确指令则优先使用），且与所选技术栈一致。
- `## SSOT Backfill`：当“启动方式/配置事实/入口命令/TDD 环境要求”等关键事实在 STRUCT/AICTXT
  缺失时必须补齐，并声明证据落点在 Dashboard。
- `## STRUCT Snapshot (expanded)`：展开 STRUCT 中的运行入口/目录结构/关键依赖或路径；
  必须包含 `Source:`，必要时可压缩但需保留关键入口与检索线索。
- `## AICTXT Snapshot (expanded)`：展开 AICTXT 的测试框架/运行命令/环境注入方式；
  必须包含 `Source:`，必要时可压缩但需保留关键命令与约束。
- `## Config Contract Snapshot (expanded)`：展开 Config Contract 的 Key/Meaning/Fail-fast；
  必须包含 `Source:`，禁止敏感值；可压缩但必须保留关键键集合。
  来源优先 AICTXT；若仅能从 Constraints 获取，必须标 `SPEC_GAP` 并写入 Dashboard TODO。
- `## Toolchain Baseline Snapshot (expanded)`：展开工具链基线（语言/框架/版本/验证入口）；
  必须包含 `Source:`，可压缩但需保留 Verify/Provision/Validate 入口。
- `## GOAL_COVERAGE + 注释指引`：至少包含 `related_goal/related_vs`（多目标集合）；可补充 `related_us/related_sc`，但禁止伪造 `primary_us/source_us`。
- `## Code Trace（Session 4）`：至少包含 `Core files:`（≥1实现+≥1测试）与 Canonical Block（Multi；允许 `N/A` 但必须显式出现）。
- `## Runtime Variables Binding（Session 4）`：必须引用 Dashboard `EFFECTIVE_POLICY`（禁止复制变量值）且 `Policy Actions Table` 不为空，行集合需与 AICTXT `Config Contract (Env Vars)` 的键一致（含 `NO_DEDICATED_PORTS` Sentinel）。
- **排他资源口径**：端口等排他资源在 Prod 必须固定；Dev/Test 用范围并允许选择空闲值；如有“agent 编号映射槽位”规则需遵循；实际值写入 Dashboard/Evidence；Prod 冲突 → STOP + HITL。若需启动长驻服务，必须采用非阻塞启动并记录停止/清理方式。
- `## Code Size Gate（Session 4）`：必须包含 `>600` 评估与 `>800` 必须分拆阈值口径。
- `## Round 计划`：必须 ≥2 个 Round（含 **工具链 Verify/Provision/Validate** + TDD 初始化 + TDD 最小运行验证/冒烟测试）。
- `## 交付工件 × Evidence`：至少 1 行（可以先写“计划项”，执行期再回填证据）。
- **自说明要求**：除 `## 📚 必读文档` 外，槽位内容必须自说明（可执行要点 + 验收/边界/风险）；允许附引用，但禁止“只写引用/只写路径”。

### §2.2.1 槽位填充来源与消化规则（DIGEST_SOURCE_RULES）

> 目标：从 `spec/` 抽取并**消化**为可执行要点（2-7条要点），而不是复读或只留引用。

- `## 元信息`：来自 `spec/spec_variables.md` + MasterPlan（Phase/Estimated Rounds/INFRA 覆盖）。
- `## 📚 必读文档`：优先 Registry 的 STRUCT/AICTXT 宿主文件；必要时补充 Requirements/Design 的系统级入口。
- `## Goal（目标）`：消化 STRUCT/AICTXT 中的基础能力要求（目录/测试/配置/运行入口）；
  必须提炼 **所选技术栈的工具链与测试环境要求**。
- `## Strategy（手段）`：提炼基础设施的关键决策、依赖顺序、风险信号与回滚点；
  必须说明 **工具链 Verify/Provision/Validate** 与 **TDD 环境注入/测试数据** 的落地路径。
- `## Acceptance（验收）`：聚焦可运行与可验证的 DoD（环境搭建完成、最小验证可运行），
  必须包含 **工具链已验证可运行** 与 **TDD 最小运行验证**。
- `## Runnable Demo Gate`：必须给出 Run/Observe/Evidence（见 §3.1）；
  Run 必须包含 **TDD 最小运行验证**（优先采用 AICTXT 指令），且与所选技术栈一致。
- `## SSOT Backfill`：STRUCT/AICTXT 缺失的运行/配置/TDD 事实，写“补什么 + 证据落点”。
- `## STRUCT Snapshot (expanded)`：从 STRUCT 宿主文件复制关键入口/目录/依赖（可压缩但必须标 Source）。
- `## AICTXT Snapshot (expanded)`：从 AICTXT 宿主文件复制测试/运行/注入口径（可压缩但必须标 Source）。
- `## Config Contract Snapshot (expanded)`：优先从 AICTXT 复制 Key/Meaning/Fail-fast；
  若仅能从 Constraints 获取，必须标 `SPEC_GAP` 并写入 Dashboard TODO（可压缩但必须标 Source）。
- `## Toolchain Baseline Snapshot (expanded)`：复制工具链基线与验证入口（可压缩但必须标 Source）。
- `## GOAL_COVERAGE + 注释指引`：使用 `related_goal/related_vs`，必要时补充 `related_us/related_sc`。
- `## Code Trace（Session 4）`：给出“计划改动的核心文件 + 测试文件”，并声明 GOAL/TRACE 注释要落盘。
- `## Runtime Variables Binding（Session 4）`：引用 Dashboard `EFFECTIVE_POLICY`，给出 Policy Actions（不复制变量值），并注明这些动作对应 AICTXT `Config Contract (Env Vars)` 的具体键（若 AICTXT 声明 `NO_DEDICATED_PORTS`，需写“复用系统端口/外部配置”而非自造变量）。
- **排他资源口径**：按环境选择端口（Prod 固定、Dev/Test 范围内选空闲）；如有“agent 编号映射槽位”规则需遵循；并把实际值写入 Dashboard/Evidence。若需启动长驻服务，采用非阻塞启动并记录停止/清理方式。
- `## Round 计划`：至少 2-6 个 Round，必须包含 **工具链 Verify/Provision/Validate**、
  **TDD 工具链/环境初始化** 与 **TDD 最小运行验证** 的轮次安排。
- `## 交付工件 × Evidence`：把验收要点映射为交付物，写证据形态（commit/PR/Evidence ID）。

### §2.2.2 TDD 环境与工具链对齐（AICTXT 驱动）（TDD_ENV_ALIGNMENT）

- 必须从 AICTXT 提取 TDD 相关要求：测试框架/Runner、环境注入方式、测试数据策略与隔离要求。
- 工具链范围必须尊重项目已选技术栈；不得默认/替换技术栈，也不得引入未声明的新工具链。
- 仅允许 **引用或消化** AICTXT 的事实；不得凭空发明命令或环境变量；
  缺失时必须在 `SSOT Backfill` 标记 `SPEC_GAP` 并写入 Dashboard。
- 若 AICTXT 明确给出 TDD 命令/环境入口：必须写入 `Runnable Demo Gate` 与 `Round 计划`。

### §2.2.3 Trajectory 工具链完全责任（TOOLCHAIN_OWNERSHIP）

- INFRASTRUCTURE（WS00/Trajectory）是工具链**完全责任方**：必须覆盖
  **Verify → Provision → Validate** 全链路，后续 SubPlan 默认工具链已就绪。
- 工具链清单与验收口径必须来源于 `spec/`/STRUCT/AICTXT 的**项目技术栈选择**；
  不允许替换、升级或引入未声明的栈组件（若冲突/缺失，写 `SPEC_GAP` + Dashboard）。
- 设计期只写**可执行入口指针**或**AICTXT 明确命令引用**，避免凭空造命令；
  执行期验证失败必须阻断进入后续 SubPlan，并在 Dashboard 记录证据与 Next。

### §2.2.4 Expanded Snapshot 压缩规则（CONDENSED_SNAPSHOT_RULES）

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

- 最小要求（所有语言）：在核心代码/测试/配置附近写 `GOAL: INFRA`（或语言等效注释语法）。
- `TRACE:`（推荐，关键文件）：用 key/value 形式给出 `related_*` 的可审阅入口（不替代 spec/front matter 的权威追溯字段）。
- 天然多来源文件（INFRA/共享 utils）：
  - `GOAL:` 写 `INFRA`/`STRUCT`/`AICTXT` 之一；用 `related_goal/related_vs/related_us/related_sc` 表达集合。
- 无注释语法的文件（例如 JSON）：不得硬写伪注释；改在同目录 README/说明文件记录 `GOAL/TRACE`，并在 Dashboard 留证据指针。
- 代码体量门槛（执行期纪律）：单文件 `>600` 必须评估分拆；`>800` 必须分拆后再进入下一 Round/提交（与 `Code Size Gate（Session 4）` 槽位一致）。

## §3 Runnable Demo Gate（INFRA 强制）（RUNNABLE_DEMO_GATE）

### §3.1 INFRASTRUCTURE：最小启动验证（必需槽位）（INFRA_MIN_STARTUP_VERIFICATION）

- `Run`：至少 1 条可执行命令或可执行入口指针（允许指向 STRUCT/AICTXT 的事实口径），
  且必须与项目技术栈一致（禁止引入未声明的工具链）。
- `Observe`：最小可观察信号（端口/healthcheck/API smoke/job 输出/测试摘要）
- `Evidence`：证据写回口径（Dashboard `Progress Snapshot` 为准；Git 优先）
- Round 最低要求：`Round 计划` 必须 ≥2（环境/工具链含 TDD 初始化 + TDD 最小运行验证/冒烟测试）。

## §4 执行期协议字段（编译期必须存在）（SESSION4_PROTOCOL_FIELDS）

### §4.1 SUBPLAN_START_PROTOCOL（启动协议）（SUBPLAN_START_PROTOCOL）

- 必须包含“未提交变更收尾提交（如可提交）”的动作槽位：
  - 若 `.git/` 可用且可提交：检测是否存在未提交变更；若存在则做一次 `carryover commit` 后再开始本 SubPlan
  - 若不可提交/无 Git：跳过提交，但必须写回 Dashboard（原因 + Evidence 口径）
- 必须包含“既有实现 delta 自检（DRY 守卫）”动作槽位：
  - 枚举当前环境脚本/配置/工具中已有的内容，并说明只处理差值（保留/新增/移除）
  - 必须在 Dashboard `Progress Snapshot` 或 `_iteration_control/work_items.md` 写入 Delta 记录（进入 Round 1 前完成）
  - 若无需增补，必须写 `NO_DELTA` + 证据，并可跳过实现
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

## §5 INFRASTRUCTURE 类型条款（补充说明）（INFRA_RULES）

- `primary_goal` 建议使用 `INFRA`/`STRUCT`，避免伪造 `GOAL-*`。
- `GOAL_COVERAGE` 必须以 `related_*` 为主；不得声称单一 `primary_us/source_us`。
- 若涉及运行/配置事实补齐：必须在 `SSOT Backfill` 明确“补什么 + 证据落点”。

## §6 预留：执行细化（占位）（RESERVED_EXECUTION_DETAILS）

- 预留给可选执行细化条款，当前不做强制约束。

## §7 预留：审计与指标（占位）（RESERVED_AUDIT_METRICS）

- 预留给审计/指标类可选口径，当前不做强制约束。

## §8 必需口径速览（REQUIRED_QUICK_CHECK）

- 必须满足本文件 `§2（COMMON）`、`§3（RUNNABLE_DEMO_GATE）`、`§4（SESSION4_PROTOCOL_FIELDS）` 的共同条款（结构/槽位/证据/禁止项/协议字段），并能用 `§10（POST_BUILD_MECHANICAL_CHECKS）` 的机械检查得到 PASS。
- 关键抽取点（必需口径必须覆盖）：
  - 标准结构与必需标题（§2.2）
  - Runnable Demo Gate（§3）
  - Expanded Snapshot 自包含（§2.2 / §10.6）
  - SUBPLAN_START_PROTOCOL / SUBPLAN_COMPLETION_PROTOCOL（§4）
  - 禁止完成态宣告与占位符清零（§2.4/§2.5）

## §9 模板索引（TEMPLATE_INDEX）

> 模板文件仅做“可复制骨架”，SSOT 仍以本文件条款为准。

- INFRASTRUCTURE：`_sys/agentic_coding/templates/ExecSpec_Template_NonSlice_Infrastructure.md`

## §10 编译后机械检查（Inspector/Builder 共用，弱模型兜底）（POST_BUILD_MECHANICAL_CHECKS）

> 说明：以下检查点强调“机械可判定”，用于编译后 Gate 与执行前 Preflight；不依赖语义理解。

### §10.1 必需标题存在性（REQUIRED_TITLES_CHECK）

- SubPlan 必须包含并保持顺序：见 `§2.2（REQUIRED_STRUCTURE）`（缺失任一标题 → FAIL）。

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`ExecSpecSubPlan_{NN}_INFRASTRUCTURE.md`）
- 判定规则（机械匹配即可）：
  - 必需标题（按顺序）必须全部出现，且它们的首次出现位置必须严格递增（乱序/缺失任一 → FAIL）：
    - `## 元信息`
    - `## 📚 必读文档`
    - `## Goal（目标）`
    - `## Strategy（手段）`
    - `## Acceptance（验收）`
    - `## Runnable Demo Gate`
    - `## SSOT Backfill`
    - `## STRUCT Snapshot (expanded)`
    - `## AICTXT Snapshot (expanded)`
    - `## Config Contract Snapshot (expanded)`
    - `## Toolchain Baseline Snapshot (expanded)`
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
  - “既有实现 delta 自检（DRY 守卫）”
  - “Dashboard Start 记录”

### §10.5 工具链完整性覆盖（TOOLCHAIN_OWNERSHIP_CHECK）

- 必须能机械识别 INFRA SubPlan 覆盖 **Verify/Provision/Validate** 与项目技术栈一致性。

**检查算法（声明式，工具无关）**：
- 输入：单个 INFRA SubPlan 文件
- 判定规则（机械匹配即可）：
  1. `## Round 计划` 段必须出现 “工具链” 或 “Toolchain”。
  2. 文件内必须同时命中三类关键词（至少各 1 个）：
     - Verify：`Verify`/`验证`
     - Provision：`Provision`/`铺设`/`安装`/`补齐`
     - Validate：`Validate`/`测试贯通`/`可运行验证`
  3. 文件内必须出现 “技术栈” 或 “AICTXT”（用于声明来源/一致性）。
  任一不满足 → FAIL（提示：INFRA 必须显式覆盖工具链验证/铺设/测试贯通，并尊重项目技术栈）。

### §10.6 Expanded Snapshot 完整性（INFRA_SNAPSHOT_CHECK）

- 必须包含四个 expanded 章节且非空：STRUCT / AICTXT / Config Contract / Toolchain Baseline。
- 每个 expanded 章节必须包含 `Source:` 行。
- 若使用压缩：必须包含 `Condensed:` + `Key Facts` + `Detail Pointers`。
  - 若 `Condensed: yes`，必须出现 `Reason:` 行。

**检查算法（声明式，工具无关）**：
- 输入：单个 INFRA SubPlan 文件
- 判定规则（机械匹配即可）：
  - 章节标题存在：`STRUCT Snapshot (expanded)`、`AICTXT Snapshot (expanded)`、
    `Config Contract Snapshot (expanded)`、`Toolchain Baseline Snapshot (expanded)`
  - 每个章节至少包含 `Source:` 与 1 行正文
  - 若出现 `Condensed:`，则必须同时出现 `Key Facts` 与 `Detail Pointers`
  - 若出现 `Condensed: yes`，则必须出现 `Reason:`
  - 任一不满足 → FAIL

**检查算法（声明式，工具无关）**：
- 输入：单个 SubPlan 文件（`ExecSpecSubPlan_{NN}_INFRASTRUCTURE.md`）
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
  - DRY 守卫槽位不得为空；必须包含 `保留/新增/移除` 中任一关键词，或显式写 `NO_DELTA`（占位符/空行 → FAIL）。
