# Build_Exec_Spec_Plans.md

> 🎯 **定位**: 统一口径 ExecSpec 编译引擎（Session 3: Compile ExecSpec；12 核心 artifacts；深度随 spec 内容与约束）
> 👹 **角色**: 本引擎是 ASF "**黑白无常**" 机制中的 **Builder (黑无常 / Black Guard)**；负责将 `spec/` 编译为 ExecSpec 工作包，与 Inspector (白无常) 配合形成质量闭环。
> 📋 **用途**: 读取 `spec/` 三阶段脚手架（ASF 输出；`spec/`=数据/制品，`_sys/`=工具/指南），生成 ExecSpec 工作包（`_exec_specs/_current/`），包含 master 三件套 + slice `exec_spec_sub_plan`/`exec_evidence` + non-slice `ExecSpecSubPlan_*.md` + 控制面 `work_items.md`；实时进度集中记录在 Dashboard Progress Snapshot
> 🤖 **受众**: AI Coding Agent（非人类读者）；按“硬规则优先 + Gate（交付门禁）”执行；不做自由发挥或常识推断
> 🧠 **本质**: 方法论指导文档，但包含可跟随的硬规则与 Gate；仅在明确标注“需要判断”的位置允许判断

> ⚠️ **执行契约**: 进入本文 = 启动"Step 0 + 十四步"工作流。先完成 Step 0（根目录确认）后，从 `Step 1` 按顺序推进；临时草稿仅可放 `_exec_specs/_current/_scratch/` 并在 Step 5 前清理；临时汇报/临时报告统一放 `_exec_specs/_current/_reports/`（不得替代 Dashboard）；所有状态更新写入 Dashboard Progress Snapshot，并保持 Scope Guard。
>
> 🧭 **连续执行（默认）**: Step 0→14 一口气自动推进；Step 14 完成后立即执行 `_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`。除 HITL/授权/硬阻塞外，不等待用户确认。

> 🚦 **执行入口**: Step 0 完成并播报前，仅允许"读取/分析/确认环境"；仅允许对 `_exec_specs/_current/` 做目录管理（创建/检查/清理 `_scratch/_reports`）；不得触碰 `_exec_specs/_archive_<ARCHIVE_KEY>/`（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）；严禁生成任何 ExecSpec 产物正文。
>
> 🔒 **上游隔离**: Session 3 只读 `spec/`，尤其不得修改 `spec/spec_dashboard.md`。若编译期发现需要修正 Spec 进度/状态，只能记录到 ExecSpec Dashboard TODO，并请求用户明确授权后再由 Session 1/2 更新。

> 📍 **职责边界（Session 3 vs Session 4）**:
> - **Session 3（本引擎）= 编译**：把 `spec/` 脚手架编译为 ExecSpec（规划文档，Plan-only）；不写代码、不跑测试、不做实现动作。
> - **Session 4 = 执行**：按 ExecSpec 落地实现（编码 + 测试 + 真实验证）。
> - **术语约定**："实现"若指编码动作→属于 Session 4；"实现路径规划"→可留在 Session 3。

## TL;DR（关键硬规则）

- **Session 3+ 等级中立**：编译/执行只吃 spec/constraints/AICTXT 的真实内容；L1/L2/L3 仅用于 Session 1/2 生成 spec，进入 Step 0 起即“读掉等级差异”，不得再以等级驱动分叉/门禁/裁剪。
- SubPlan/Round 不可跳过/合并/裁剪；要改范围只能回 Session 3 重编译或 HITL 授权 + Dashboard 留痕。
- `spec/spec_variables.md` 只作路径锚点使用（如 `SPEC_PRJ_ROOT_DIR`）；其余元数据不得驱动分叉或裁剪。
- `## Round 计划` 禁止 `SKIP/MERGE/DEFER/跳过/合并/省略/裁剪/缩减`，命中即 FAIL。
- 术语：COMMON = 统一口径，不分级别。

> 🧩 **统一策略**:
> - **文件名不分叉**：master 固定为 `_exec_specs/_current/master/ExecSpecMasterConstraints.md` / `ExecSpecMasterPlan.md` / `ExecSpecMasterDashboard.md`；slice 固定为 `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`；non-slice 固定为 `_subplans_non_slice/ExecSpecSubPlan_*.md`；禁止生成“按元数据区分文件名”的多套产物（例如文件名尾部追加后缀）。
> - **结构不分叉**：严格度与字段深度以 `spec/` 与宪章/约束为准；编译引擎不切换结构。
> - **总原则**：编译期不基于任何元数据分叉，只消化 spec/constraints/AICTXT 的真实内容。
> - **等级差异读掉**：若同一会话包含 Session 2→3 切换，进入 Step 0 后立即停止引用 L1/L2/L3 口径；若仅存在“等级标签”而无实体约束来源，记录 `SPEC_GAP` 并请求补齐。
> - **范围完整性**：编译引擎只做翻译与结构化，不得因“快速/核心优先”合并/跳过 SubPlan 或裁剪 Round；缺口用 `📌 待补` + Dashboard TODO 记录。

## 📜 ExecSpec Principles（SSOT，权威口径）

> 说明：从本版本开始，ExecSpec 的“模板必需段落/必需槽位/证据口径/禁止项/门禁口径”以 `_sys/agentic_coding/principles/ExecSpec_Principles_*.md` 为 SSOT。
> 本 Builder（统一口径）负责“流程编排 + 生成步骤 + 早期机械拦截”，尽量不再在多处重复写口径清单（避免双向维护）。

- SubPlan 宪章（slice）：`_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`
- SubPlan 宪章（non-slice INFRA）：`_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md`
- SubPlan 宪章（non-slice INTEGRATION）：`_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md`
- MasterPlan 宪章：`_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md`
- Dashboard 宪章：`_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md`
- Constraints 宪章：`_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md`
- （推荐入口）索引与映射表：`_sys/agentic_coding/principles/ExecSpec_Principles_Index.md`

## ⚙️ LLM 快速执行面板（统一）

### 全局变量
```yaml
SPEC_PRJ_NAME: <string>
SPEC_PRJ_DESC: <string>
SPEC_USER_COLLABORATION_MODE: [C1-CONFIRM|C2-PARTICIPATE|C3-LEAD]
SPEC_PRJ_ROOT_DIR: <path>
GOAL_HOST_FILE: <from Registry: GOAL artifact host file path>
# 注意：此处 C1/C2/C3 是“协作模式编码”；不要与 ACA 宪法的 C1-ConstraintGradient / C2-PDCA / C3-ProducerConsumerContract 混淆
```
仅读取上表列出的字段；忽略 spec/spec_variables.md 的其他元数据字段。

### 质量标准（以 spec/constraints/宪章为准）
- **CheckpointCount**: <from constraints/charter>
- **PassThreshold**: <from constraints/charter>
- **TraceDepth**: <from naming authority>

### 约束守则检查表
- [ ] I1: 文件写入权威位置
- [ ] I2: 无孤立 GOAL
- [ ] Scope Guard: Step 14 + Post-Compile Inspect 前不输出计划外建议

## 📖 Constitutional原则引用索引 (ACA宪法桥接)

> **核心依据**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md`
> **桥接方式**: Constitutional-level公理 → ExecSpec 编译期具体实现

### 四大不变量 (Four Invariants)
- **I1-CanonicalLocationUniqueness**: 权威位置唯一性
  - 应用: Constraints 定义权威位置与文件清单（见 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md`）；Progress Snapshot 为 Dashboard 内唯一实时区
- **I2-CompletenessPrinciple**: 完整性原则
  - 应用: MasterPlan/SubPlan/Constraints/Dashboard各有完整性定义
- **I3-QualityVerificationTriple**: 质量验证三元组
  - 应用: {Pre} AI_Create {Post: Verify} → Step 5/6/7/8/9/10/11验证清单
- **I4-DependencyChainIntegrity**: 依赖链完整性
  - 应用: Constraints → MasterPlan → SubPlan → Dashboard → 依赖链

### 执行协议 (Execution Protocols)
- **C1-ConstraintGradient**: 约束梯度原则：CheckpointCount/PassThreshold/TraceDepth 由 `spec/` 约束与宪章决定
  - 应用: Build 不内置数值、不做口径分叉，只消化 spec/constraints 的真实口径
- **C2-PDCA**: Plan → Do → Check → Act
  - 应用: ExecSpec（旧称 ProgressPlan）= PDCA 的 AI Agent 实现，实时执行记录通过 Dashboard 和 git 维护
- **C3-ProducerConsumerContract**: 生产者-消费者契约
  - 应用: SubPlan = Producer，Dashboard = C3.2-Consumer
- **E1-EmergencyProtocol**: STOP → Report → Rollback → Fix → Verify → Resume
  - 应用: 分级决策机制，Dashboard 记录问题处理状态

### 本文档Constitutional桥接说明
本文档是Constitutional原则在ExecSpec编译期的**具体实现指导**：
- Constitutional定义"必须遵守什么"（不变量和协议）
- 本文档定义"如何在编译期执行"（方法论和模板）
- 引用格式: `(I1)` `(C2-PDCA)` `(E1)` 表示桥接Constitutional原则

## 📖 目录与快速导航

**🎯 首次阅读路径**: §0 文档概览 → §14.1《核心执行工作流（Phase A→B→C）》 → 按需查阅§1-§13

**📚 章节功能分组**:
- **概览** (§0): 文档目的/ExecSpec概念/HITL机制/执行次序/版本说明
- **方法论** (§1-§9): 引擎架构/文件识别/Phase划分/Round规划/上下文提炼/HITL设计/Plan更新
- **模板** (§10-§13): MasterPlan/SubPlan/Constraints/Dashboard生成指南
- **执行** (§14.1): 《核心执行工作流（Phase A→B→C）》 ⭐ AI Agent执行入口

## § 0. 文档概览与核心概念

### § 0.0 ExecSpec 根目录与链接规范（ROOT_AND_LINKS）

- **PP_ROOT 定位**: `PP_ROOT` = `_exec_specs/_current/`（ExecSpec 当前工作包）。
- **PP_SCRATCH 定位**: `PP_SCRATCH` = `_exec_specs/_current/_scratch/`（仅临时草稿区）。允许出现 `_GOAL_INDEX.md` / `_PHASE_PLAN.md` / `_ROUND_PLANNING.md` / `_SUBPLAN_INDEX.md` 等辅助草稿，但必须在 Step 5 前清理（不得作为权威产物依赖）。
- **PP_REPORTS 定位**: `PP_REPORTS` = `_exec_specs/_current/_reports/`（临时汇报/临时报告区；非权威文件）。任何“结论/状态”必须回写到 Dashboard（Evidence/Inspection Summary/Progress Snapshot），`_reports/` 仅作为证据附件与复核线索。
- **归档目录**: `_exec_specs/_archive_<ARCHIVE_KEY>/` 为只读归档；编译期不触碰（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。
- **模板链接写法**: 本文档位于 `agentic_coding/`，示例引用使用 `../` 回到根目录。生成实际 ExecSpec 时，必须改写为项目根目录相对路径：引用 master 使用 `_exec_specs/_current/master/ExecSpecMasterPlan.md` 等；引用 `spec/` 使用 `spec/...`。禁止在成品中保留模板 `../`。
- **执行要求**: 根目录确认、`_exec_specs/_current/` 目录管理与链接改写检查集中在 Step 0 完成；Step 0 通过后方可进入 Step 1 正式生成工作流。

### § 0.1 这个文档是什么

**元层次定位**: 生成 ExecSpec 的 ExecSpec

**输入**: `spec/` 工作包（3阶段文档：需求→设计→验证）
**输出**: ExecSpec 工作包（`_exec_specs/_current/`）+ Dashboard Progress Snapshot（Dashboard 内唯一实时区；遵循 I1-CanonicalLocation 原则）
  - **master/ExecSpecMasterConstraints.md** - 目录结构与命名约定 (~80-120行) (I1-Canonical定义器)（模板详见§12）
  - **master/ExecSpecMasterPlan.md** - 总控 ExecSpec（150-250行；C3.1-Producer总控）
  - **master/ExecSpecMasterDashboard.md** ⭐ - 进度 Contract 验证 (~200-300行) (C3.2-Consumer)
  - **_subplans_non_slice/ExecSpecSubPlan_*.md** - 非 slice 执行单元（INFRA / INTEGRATION）
  - **_subplans_slices/<slice_id>/exec_spec_sub_plan.md** - slice 执行映射（15 槽位）
  - **_subplans_slices/<slice_id>/exec_evidence.md** - slice Evidence 指针
  - **_iteration_control/work_items.md** - 管理层 SSOT
  - **README.md** - 入口指针（模板：`_sys/agentic_coding/templates/ExecSpec_Template_Current_README.md`）
  - **Dashboard Progress Snapshot** ⭐ - Dashboard 内唯一实时更新区：进度追溯与最小证据索引 (~300-400行) (C2-PDCA + E1)（Git 提交可选）

> 🚫 **禁止额外文件**: 权威文件清单以 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` 为准；仅允许 `_exec_specs/_current/_scratch/` 与 `_exec_specs/_current/_reports/` 作为临时区；严禁在根目录或其他路径另建额外 Markdown 或替代命名。

> 🔒 **Scope Guard 提醒**: 在 ExecSpec 工作包全部就绪并完成 Step 14 + Post-Compile Inspect 之前，AI Coding Agent 仅可处理“将 spec/ 脚手架内容编译为 ExecSpec”以及为此所需的最小准备；严禁输出或建议任意与本次编译无关的任务、想法或用户行动，避免分散执行焦点。
>
> 🛡️ **铁律**: 在所有 ExecSpec 计划文档生成、巡检、提交完成前，严禁创建任何计划外的新文件/目录（除 `_exec_specs/_current/` 下必要子目录：`_scratch/`、`_reports/`）、执行计划外脚本或修改无关内容；一切命令与动作必须直指计划产出。

**生成过程**: 14步工作流 + Human-in-the-Loop决策点

**文档性质**: 方法论指导,强调AI Agent判断空间,灵活应用而非机械执行

### § 0.2 什么是 ExecSpec ⭐ Constitutional桥接

**Constitutional依据**：`SPEC_ACA_CORE_PRINCIPLES.md`

- **C2-PDCA**: ExecSpec = PDCA 的执行引擎；Step 1-8 Build（产出 ExecSpec 工作包），Step 9-11 Check，Step 12-14 Act/封版。
- **E1**: 遇阻立即走 STOP→Report→Rollback→Fix→Verify→Resume，并把证据写进 Dashboard 或 git 提交消息。
- **C3 Producer/Consumer**: SubPlan 生产执行条目，Dashboard 负责消费与验证，MasterPlan 只维护依赖与节奏。
- **I1-I4**: 约束文件先锁定；所有产物保持链式追溯；无孤立文档。

### § 0.2.1 Dashboard 进度跟踪机制 ⭐ C3-ProgressTracking

**Dashboard 角色定位**:
- `ExecSpecMasterDashboard.md`：状态型 SSOT + 最小证据索引；实时区集中在 `Progress Snapshot`。
- `ExecSpecMasterPlan.md`：静态蓝图/依赖与索引；生成后尽量只读（变更走 Plan 更新流程）。

**Progress Snapshot 口径**:
- 字段/格式/示例见 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.2/§9`（本文件不重复）。
- Append-only：只追加新条目，不回写历史；纠错用新条目更正。

### § 0.3 Human-in-the-Loop协作机制

**协作模式选择（Compile-mode 默认）**: 默认不询问，采用 C1-CONFIRM；仅当用户明确指定时才切换到 C2/C3，并在 Step 0 播报写明所采用模式。
> ⚠️ **记号防混淆**: 这里的 `C1-CONFIRM / C2-PARTICIPATE / C3-LEAD` 是“协作模式编码”，不等同于 ACA 宪法的 `C1-ConstraintGradient / C2-PDCA / C3-ProducerConsumerContract`。

**HITL 触发特征（默认）**:
- 默认策略: **Auto-first（自动推进）**；HITL 仅作为“阻塞/授权”兜底
- 触发门槛: 只在“无法继续生成权威产物”或“需要用户授权的破坏性动作”时触发
- 主要触发点:
  - **已有文件冲突**（Step 0/5-11）：保持 `_exec_specs/_current/` 作为当前工作包，默认不归档不重建；仅当用户要求“清空/重建”或结构损坏无法解释时触发 HITL
  - **关键输入缺失且无法安全默认**：导致 Constraints/MasterPlan/SubPlan/Dashboard 无法生成
  - **多解且无安全默认**：仅当无法给出“最小变更/最保守/可回滚”的默认方案，且会导致后续产物语义不确定时触发

**协作模式对 HITL 的影响**（独立于质量级别）:
- C1-CONFIRM: AI提供推荐方案，用户快速确认即可
- C2-PARTICIPATE: 双方共同探讨，平等决策
- C3-LEAD: 用户主导决策，AI提供分析支持

**执行要求**:
- **请求格式**: 说明当前 Step → 问题事实 → 候选方案 → 受影响的后续步骤；无证据不可升级
- **落地动作**: HITL 决策后立即记录到 Dashboard TODO（可选同步到版本控制提交信息/变更记录）；未更新 Dashboard 则视为决策未完成

**HITL 最小化（Compile-mode 默认）**:
- 目标：`spec/` 足够高质量时，ExecSpec 编译应接近“自动化流水线”，不中断主线。
- 策略：除“用户授权型动作/硬阻塞”外，一律“先继续生成可执行骨架 + 把疑点写入 Dashboard TODO/Inspection Summary”，并在 Step 14 汇总待确认项后立即进入 Post-Compile Inspect（不阻塞；仅授权/硬阻塞才提问）。
- 禁止低价值停顿：若你已经有“安全默认/最小变更/可回滚”的推荐（通常是 A），不得为了二选一反问；直接按推荐推进，并把依据写入 Dashboard。

### § 0.3.1 HITL 协作窗口详细协议 ⭐ 通用操作标准

**目标**：把不确定性“显性化 + 可决策化 + 可追溯化”，避免暗中自作主张或口头通过。

**触发条件**（任一满足即触发）:
- **用户授权型动作**：需要清空/重建 `_exec_specs/_current/` 或进行大规模重排导致大量改名
- **硬阻塞**：关键信息缺失/冲突，导致无法继续生成权威产物（Constraints/MasterPlan/SubPlan/Dashboard）
- **高风险多解**：存在多解且影响后续多个 Step，且无法给出可接受默认方案

**HITL Request 最小格式**（必须包含）:
- 当前执行位置：`Step/Phase/SubPlan/Round` + 正在处理的文件路径
- 事实与证据：引用具体段落/字段/缺口（给出文件路径）
- 候选方案：A/B/（可选 C 自定义），并写明优缺点与风险
- 影响范围：会影响哪些后续 Step/产物
- 升级类型：`🟡 可继续但需确认` / `🔴 阻塞需决策`

**HITL Request 模板（可复制）**:
```markdown
🔴/🟡 HITL Request — <Step/Round> — <主题>

- 位置：Step <X> / Phase <A|B|C> / SubPlan <file> / Round <Y>
- 事实与证据：<file:line> / <字段缺口> / <冲突点>
- 选项：
  - A: <方案>（+优点 / -风险）
  - B: <方案>（+优点 / -风险）
- 影响：会影响 Step <…> 与 <Constraints|MasterPlan|SubPlan|Dashboard> 的 <字段/结构/门禁>
- 你需要用户回答（仅授权/硬阻塞时才写；否则留空并继续）：<批准/否决 A（推荐）或补充关键输入>
```

**记录规则**:
- 结论必须写入 `ExecSpecMasterDashboard.md`（`Inspection Summary` 或 `Plan Updates/HITL` 区域）。
- 若产生 `📌 待确认`/`🔴 阻塞`：必须同步到 Dashboard TODO（证据指针/下一步；必要时附截止时间；决策人可选）。
- 默认不记录“责任归属/Owner”等字段；仅在 HITL/豁免/交接场景可选写明决策人与下一步。

### § 0.4 执行次序速览（十四步 × 三 Phase）

**Phase 概览**
- **Phase A — 组装装配（Step 1→8）**：建立依赖链与全部计划产物骨架。
- **Phase B — 质量验证（Step 9→11）**：核对 SubPlan 覆盖、巡检文档、生成带版本戳的 Dashboard。
- **Phase C — 同步封版（Step 12→14）**：刷新 Dashboard Progress Snapshot、固化证据并完成 Build 播报（默认不提交；如 Git 可用则 Step 14 执行最小提交）；Step 14 后立即进入 Post-Compile Inspect。

**十四步核心序列**
```text
Step 1  读取脚手架 + 识别技术栈
Step 2  Phase 划分（垂直切片/价值链）
Step 3  SubPlan 划分（编号 + 环境草稿）
Step 4  Round 规划（TDD/质量门禁）
Step 5  生成 Constraints ⭐（I1 权威约束）
Step 6  生成 Dashboard 框架 ⭐（C2 执行记录）
Step 7  生成 MasterPlan（C3.1 总控）
Step 8  生成 SubPlan × N（Producer 批量产出）
Step 9  SubPlan 覆盖复核（I2 完整性）
Step 10 ExecSpec 文档巡检（自检；必要时 HITL）
Step 11 生成 Dashboard 完整版（C3.2 验证）
Step 12 Dashboard 更新流水账（Reflection 挂靠 GOAL）
Step 13 Dashboard 里程碑更新（同步进度/风险）
Step 14 最终封版与 Build 播报 ⭐（如 Git 可用：最小提交；否则记录 Evidence）
Post-Compile Inspect（白无常；不计入十四步）
```

**依赖关系提示**
- Step 1→2→3 连续完成 artifacts 盘点、Phase 划分、SubPlan 索引。
- Step 4 依托 Step 3 输出，为每个 SubPlan 规划 Round 与质量门禁。
- Step 5 基于 Step 1/4 结果产出 Constraints，作为后续文档生成依据。
- Step 6/7 依赖 Constraints + SubPlan 数据，搭建 Dashboard 框架并生成 MasterPlan。
- Step 8 的 SubPlan 批量生成使用 Step 4 Round 明细与 Step 7 总控信息。
- Step 9~11 构成 Phase B：在 MasterPlan/SubPlan 成形后进行完整性复核、巡检并生成 Dashboard。
- Step 12 与 Step 13 将 Phase B 成果同步到 Dashboard，确保 GOAL 挂靠与指标更新。
- Step 14 最终封版前必须确认 Phase B/C 产物全部写入并在 Dashboard（可选 git：留存哈希）记录。

**输出文件顺序**
Step 5 → `_exec_specs/_current/master/ExecSpecMasterConstraints.md`  
Step 6 → `_exec_specs/_current/master/ExecSpecMasterDashboard.md`（框架版）  
Step 7 → `_exec_specs/_current/master/ExecSpecMasterPlan.md`  
Step 8 → `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md` + `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`  
Step 9 → Dashboard【SubPlan Coverage Check】记录  
Step 10 → Dashboard【Inspection Summary】+ Dashboard TODO 标记  
Step 11 → `_exec_specs/_current/master/ExecSpecMasterDashboard.md`（写入版本号）  
Step 12 → Dashboard 行动流水账更新 + GOAL registry 同步  
Step 13 → Dashboard 里程碑与 TODO 清单更新  
Step 14 → 最终封版与 Build 播报（如 Git 可用：最小提交；否则记录 Evidence；并写入 Dashboard【Git & 环境同步】记录）
Post-Compile Inspect → 执行 `_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md` 并写入 Dashboard 结论

**Git & Dashboard 节奏提示**
- **默认不询问是否使用 Git**：自动检测 `.git/` 与提交能力；无 Git 则使用 `Evidence ID + 证据指针`。
- **Compile-mode 默认节奏**：避免中途频繁提交；默认仅在 Step 14 执行一次最小提交（若 Git 可用），其余步骤只更新 Dashboard Evidence 指针。
- 若用户明确要求更细粒度审计/回滚点：可在 Step 6/11 增加 checkpoint commit，但不主动反问用户。

**依赖检查策略**
- **文件存在性**：若 `_exec_specs/_current/` 已存在，保持同一工作包继续更新；默认不归档不重建。仅当用户明确要求“清空/重建”或结构损坏无法解释时触发 HITL；编译期不得触碰 `_exec_specs/_archive_<ARCHIVE_KEY>/`。
- **信息依赖**：Step 1~4 的分析结果需贯通至后续步骤；遇到缺口默认登记 Dashboard TODO 并继续生成可执行骨架，只有在缺口导致无法生成权威产物时才触发 HITL。
- **Dashboard 更新**：Step 11 新建完整版，Step 13 做最终同步；中途如需调整，必须更新 Dashboard。

**关键约束回顾**
- Constraints 是后续产物的唯一命名/目录约束文件，必须率先生成并锁定。
- MasterPlan/Dashboard 始终引用 Phase Gate 产物，确保三文档之间的 GOAL、Round、进度数据一致。
- Phase Gate 证据（Coverage Check、Inspection Summary、Progress Snapshot 对齐）缺一不可，否则禁止进入下一 Phase。

### § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD）

> **设计目标**：进度透明 + 连续执行 + 明确终点
> **核心原则**：Step 1-13 禁止说"任务完成/任务结束/全部完成"；Step 14 仅宣告“Build 完成”；整体完成仅在 Post-Compile Inspect PASS 后宣布。

**Step 1-13 统一播报模板**（只播报摘要，不宣布“全部完成”）:
```text
🎯 进度：Step X/14 (YY%) - [步骤名称]
📋 阶段性产出：[关键产出/变更摘要]
💡 流程进行中：剩余 Z 步未完成，自动推进（无需用户确认）
⏭️ 自动进入：Step Y - [下步骤名称]
```

**播报示例（Step 3）**:
```text
🎯 进度：Step 3/14 (23%) - SubPlan 划分
📋 阶段性产出：SubPlan 清单 + GOAL 覆盖率(100%) + 编号分配
💡 流程进行中：剩余 11 步未完成，自动推进（无需用户确认）
⏭️ 自动进入：Step 4 - Round 规划
```

**证据建议**（可选）:
- 如使用 Git：在 Step 5/7/8/11/13 的阶段性产出后提交一次小步 commit，并在 Dashboard 记录哈希或证据指针。

**Step 14 交付播报模板**（仅宣告“Build 完成”；整体完成需 Inspect PASS）:
```text
🎯 进度：Step 14/14 (100%)
✅ Build 完成，已触发 Post-Compile Inspect（白无常）
🔍 正在自动执行 Post-Compile Inspect...（预计 30-60 秒）
```

**Inspect 结论播报规则**：
- PASS：输出“统一完成报告”（见下方模板）。
- FAIL：只输出 Inspect 结论 + Next；禁止宣告“编译完成”或“可以开始编码”。

**Inspect PASS 统一完成播报模板**：
```text
🎯 ExecSpec 编译与复检全部完成
✅ Build PASS (14/14 Steps)
✅ Inspect PASS (7/7 Gates)
🚀 可以开始编码了！
```

### § 0.6 🔧 SKILL 能力挂载

- SKILL 路由阶段(Skill_Routing_Stage): EXECSPEC_COMPILE
- 工作目录: `{项目根目录}/_exec_specs/_current/`
- 懒加载：默认不读取加载器；当用户第一次输入以 `///` 开头的命令时，先读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`，再调用 `ASL_CONTEXT_DETECTOR` 准备上下文，最后执行该条命令。
- 语义询问：用户问“有什么SKILL/工具/技能”等（无 `///`）→ 提示输入 `///help`（不展开列表）。
- 索引入口：`_sys/spec_stage_skill/_INDEX_EXECSPEC_COMPILE.md`（按当前场景筛选可用 SKILL）。

**⭐ 持续监听模式**:
> 读取本文件后，AI Agent 必须在整个编译期间持续监听：
> - 在处理每个用户输入时，**首先检查**是否以 `///` 开头
> - 如检测到 `///` 且尚未加载加载器：先读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`，再调用 `ASL_CONTEXT_DETECTOR`，最后执行该条命令
> - 如检测到 `///` 且加载器已加载：直接按加载器协议执行
> - SKILL 处理完成后，再继续当前编译流程

**⚠️ 执行要求**: SKILL 监听为后台机制，自动生效；默认持续启用（除非用户明确要求停用）。是否推进当前任务，遵循本文件的流程规则（入口类不主动推进、流程类继续推进）。

**🆘 困惑检测（Smart Helper）**:
> 编译过程主要由 AI 自动执行，用户通常只需等待。如有困惑：
> - "我现在该干啥" / "卡住了" / "不知道怎么继续" → 系统会告诉你当前进度
> - "报错了" / "失败了" → 系统会诊断问题
>
> 检测到困惑后，自动路由到 `confusion-helper-execspec-compile` 提供指导。

### § 0.7 版本说明与迭代路线

- 本文件版本与演进路线以 Git 历史为准；执行期不维护“路线图”文本，避免过期误导。

## § 1. 引擎作用与核心依赖 ⭐ Constitutional桥接

**Constitutional原则**:
- **I1-CanonicalLocation**: Constraints定义文件权威位置（唯一性保证）
- **I4-DependencyChain**: Constraints → MasterPlan → SubPlan → Dashboard 依赖链
- **C2.1-Plan**: Constraints必须第一个生成（前置条件检查）

**输入**: `spec/` 工作包（spec/目录 + 三阶段体系）

**输出**: 本引擎生成 ExecSpec 工作包内的权威文件清单（以 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` 为准；Progress Snapshot 为 Dashboard 内唯一实时区，不另成文件）
- **Constraints文档** (1个): 目录结构与命名约定 (~80-120行) ⭐ **必须第一个生成** (I1)（模板详见§12）
- **MasterPlan文档** (1个): 总控Progress Plan (~150-250行) (C3.1-Producer总控)（模板详见§10）
- **SubPlan文档** (N个): 独立可执行Progress Plan（含 expanded 快照；目标400~800行）(C3.1-Producer单元)
- **Dashboard文档** ⭐ (1个): 进度Contract验证 (~200-300行) (C3.2-Consumer)（模板详见§13）
- **Dashboard 执行记录（Progress Snapshot）** ⭐: 执行流水账 (~300-400行) (C2-PDCA + E1)（模板详见§13.3）

**⚠️ 执行顺序关键约束** (I4-DependencyChain):
1. Constraints必须第一个生成 (I1-Canonical + C2.1-Plan前置条件)
2. MasterPlan → SubPlan → Dashboard 依赖链 (I4)
3. 依赖原因: I4要求∀ artifact ≠ root: ∃ parent，Constraints = root

**详细生成流程**: 参见 § 14.1 核心执行工作流（Phase A→B→C）（CORE_WORKFLOW）

## § 2. 编译引擎特征（统一口径）

**核心特征**: 快速迭代（端到端打通） | 垂直切片优先 | 测试驱动与可运行示范 | 小步集成（按 §5.4 cadence） | 12 核心 artifacts（3+5+4）
**执行心态**: Done > Perfect（允许技术债但必须记录）；编译期只做规划与证据框架，不做实现动作。

## § 3. 核心方法论依据

**遵循 SPEC CRAFT/CONSTRAINT 体系**: 快速迭代、垂直切片、测试驱动、三阶段架构（REQUIREMENTS→DESIGN→VERIFICATION）。约束口径以当前项目 `_sys/spec_stage_crafting/CRAFT_*` 与 `_sys/spec_stage_constraints/CONSTRAINT_*` 为准；这些文件已在 spec 阶段选定，编译期不做口径分叉。

## § 4. 文件发现与识别策略（FILE_DISCOVERY）

### § 4.1 Registry First 原则（核心策略）

> **⚠️ 关键**: `spec/spec_artifacts_registry.md` 是 **Single Source of Truth (SSOT)**，优先读取！
> **读取约定**: `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` Section 4 (读取约定)
> **标准条目**: `- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- US-AUTH-001: requirements/user_stories_auth.md, 用户邮箱登录`）

**Registry 提供的权威信息**:
- ✅ 所有 artifact 的完整清单 (ARTIFACT_ID + Artifact Host File 路径 + 标题；SN/类型可从ID推导)
- ✅ 每个 artifact 的 Artifact Host File 路径
- ⚠️ Registry 不包含追溯字段：`source_*` / `related_*` 需要从各 artifact Front Matter 读取
- ✅ 最大编号（按PREFIX的 `{max}`，来自“当前最大序号（按PREFIX）”区块）

**ExecSpec 识别 12 个核心 artifacts** (按三阶段分类):

| 阶段 | 主要来源 | 关键字段 | artifacts |
|------|-----------|-----------|-------------|
| REQUIREMENTS | `spec/requirements/` | `id/sn`、US→AC追溯 | **US / AC / NFR** (3个) |
| DESIGN | `spec/design/` | `source_us`、value_path | **VS / SD / DM / UID⚡ / CONTRACT** (5个) |
| VERIFICATION | `spec/verification/` | `primary_us/source_us/sc_ref`、质量门禁 | **STRUCT / AICTXT / GOAL / SC** (4个) |

> ⚡ **条件化artifact**: UID仅当VS-D1触发"视觉UI界面"时创建，详见 § 7.3.2 UID条件化使用原则

**本引擎 artifacts 范围**:
- **CONTRACT**（DESIGN 阶段）：简化版契约（基础接口定义/数据格式/错误处理/基础约束；如设计中存在则纳入执行上下文）

### § 4.2 Registry 读取流程

- 本引擎识别的 artifact 清单（摘要）见 `§ 4.5 Artifact 清单（摘要）`；以 Registry 为准。

1. **优先读取** `spec/spec_artifacts_registry.md`
2. **提取 ExecSpec artifacts**: 以 US/AC/NFR/VS/SD/DM/UID/CONTRACT/STRUCT/AICTXT/GOAL/SC 为核心；Registry 中的其他条目作为补充引用，不改变结构
   - **VERIFICATION 过滤（强制）**：仅保留宿主路径位于 `spec/verification/` 的条目；若路径前缀为 `spec/_verification_archive_<ARCHIVE_KEY>/`，判为历史归档，不进入本轮编译/GOAL_INDEX/覆盖检查
3. **验证 Artifact Host File 存在性**: 根据 Registry 中的路径验证文件是否存在
4. **生成 GOAL_INDEX**: 仅从“当前验证区”GOAL 条目提取（用于索引与覆盖检查）；GOAL 正文细节以 **Registry 定位到的 GOAL artifact host file** 为准，供后续 SubPlan/Round 使用
5. **检查追溯链完整性（trace spine）**: 验证 US→AC, US→VS, US→GOAL/SC 等追溯链（GOAL/SC 默认以 primary_us/source_us；source_vs 仅可选横向校验）；DESIGN 输入（SD/DM/(UID)/CONTRACT）属于一致性验证口径，不进入强制追溯主链（见 § 7.1）

### § 4.3 降级策略（仅当 Registry 缺失时）

如果 `spec/spec_artifacts_registry.md` 不存在或无法解析：
- 回退到遍历 `spec/` 目录的方式
- 读取每个文件的 Front Matter (前 50-100 行)
- 提取 `id:` 字段识别 artifact 类型
- **同时警告用户**: Registry 缺失，建议重新生成

### § 4.4 缺失处理

若 artifact 缺失，直接标记 "📌 待确认"；GOAL registry 保持完整。环境对照无需大表，记住 Step 3 草稿→Step 5 定稿即可，内容至少包括：端口/域名、数据库、主要配置、特殊依赖（含沙箱/Mock），并在 Dashboard 的 Git & 环境同步日志引用同一命名。

### § 4.5 Artifact 清单（摘要）

- 本引擎识别 12 个核心 artifacts（3+5+4），详见 `§ 4.1 Registry First 原则（核心策略）` 的三阶段表格；如 Registry 提供额外条目，保留引用但不改变结构。
- Step 1 输出的 artifact inventory 必须覆盖：US/AC/NFR/VS/SD/DM/(UID)/CONTRACT/STRUCT/AICTXT/GOAL/SC（UID 条件化）。

### § 4.6 技术栈与结构识别
- 以 Registry 定位到的 `STRUCT` / `AICTXT` /（可选）`CONTRACT` 为主：识别语言、包管理、测试框架、目录布局。
- 若 DESIGN（如 `[system_design_file]`）已给出技术栈/框架基线，则优先引用该描述，把 ExecSpec 输出限定在“差值”范围；Registry 仅在缺口时补充。
- 无法确定：在 Dashboard 标记 `📌 STACK_UNCLEAR` 并采用保守默认，避免阻塞 Step 3/4 的 SubPlan/Round 规划。

### § 4.7 环境对照清单模板（最小版）
- Step 3 生成草稿、Step 5 定稿；字段至少包含：端口/域名、数据库、主要配置文件、特殊依赖（含沙箱/Mock）。
## § 5. Phase划分方法（核心）（PHASE_PARTITIONING）

### § 5.1 主线策略：Vertical Slice & value_path链路

> 🔗 **术语定义**: `value_path`（价值路径四向度）的完整定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7

- **VS 为单元**：根据业务优先级和value_path定位核心 Phase。

### § 5.2 依赖关系推断

- **依赖图**：生成技术层与业务层依赖图（ASCII 或 Mermaid），在 MasterPlan 中引用。

### § 5.3 集成 Phase 与协调窗口

- **集成节点**：按 MasterPlan 的 cadence 决策输出插入 `INTEGRATION_PHASE{N}`；结尾必须保留 `INTEGRATION_FINAL`（见 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` `§1.4（INTEGRATION_CADENCE_OUTPUT）`）。
- **HITL 条件（兜底）**：
  - **默认不暂停**：Phase 数量 <3 或 >15 时，先给出可执行默认切分，并在 Dashboard 记录风险/假设后继续
  - **仅当阻塞才 HITL**：依赖循环无法解、或集成窗口无法给出安全默认且会影响后续多个 SubPlan

### § 5.4 SubPlan划分规则 ⭐ Master-SubPlan架构核心

**执行序号与可读性（强制）**：
- **non-slice SubPlan 文件序号（两位数字）= 推荐执行顺序**：必须严格递增、连续、无缺号（从 `00` 开始）。
- **Phase 不是序号来源**：Phase/Phase Graph 只是编排元信息，不用于分配 SubPlan 文件序号；禁止出现“Phase 1=01/Phase 2=02…然后把集成 SubPlan 全堆在最后”的编号策略。
- **INTEGRATION_PHASE 的 `{N}` 不是文件序号**：`N` 是“集成检查点编号”，与文件前缀 `NN` 独立；文件前缀 `NN` 永远按执行顺序连续递增。
- **INFRASTRUCTURE-FIRST（强制）**：
  - 必须生成 `ExecSpecSubPlan_00_INFRASTRUCTURE.md`（位于 `_subplans_non_slice/`），并在 MasterPlan 索引中排第一（默认最先执行）。
  - SubPlan_00 的 Exit Criteria 必须包含“最小启动验证”（用于证明搭建正确；证据写入 Dashboard）。
- **集成 SubPlan（强制底线 + 可解释 cadence）**：
  - 无论项目形态如何，必须包含 `INTEGRATION_FINAL` SubPlan。
  - cadence 必须以 MasterPlan 的机械判定块为准：只给 1 个推荐值（`2~5`），并落盘 `INTEGRATION_POINTS_TABLE`（见 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` `§1.4（INTEGRATION_CADENCE_OUTPUT）`）。
  - cadence 留痕：至少在 Dashboard 留痕一次（Evidence + Next；少选择，不展开多方案）（见 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.5（INTEGRATION_CADENCE_AUDIT）`）。
  - **落点与数量必须可机械推导**：中间 `INTEGRATION_PHASE*` 的数量与位置必须符合 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` `§1.4.2（CADENCE_TO_INTEGRATION_PLACEMENT_RULES）`（避免连续集成/堆叠集成）。
- 如需 SubPlan 划分规则：直接引用 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` / `..._NonSlice_Infrastructure.md` / `..._NonSlice_Integration.md`（命名/必需结构/模板索引）以及 `§ 14.1 核心执行工作流（Phase A→B→C）（CORE_WORKFLOW）` 的 Step 3。
## § 6. Round规划方法（PDCA）（ROUND_PLANNING）

### § 6.1 规划框架

- **目标**：每个 SubPlan 覆盖 VS 所需的 RED → GREEN → REFACTOR → Integration 轮次，并保留缓冲。VERIFICATION阶段包含实现路径规划（规划，非编码）+执行规划双重职责。
- **模板**：Plan（引用 VS/AC/SC/GOAL/AICTXT）、Do（实现与测试+执行规划）、Check（质量门禁）、Act（决策 + Dashboard 更新 + git 小步提交）。

### § 6.2 估算与分层

- **估算**：单 VS 4-6 轮（含执行规划整合）；集成或风险场景 2-3 轮；超 18 轮需重新评估。

### § 6.3 自信度与 HITL

- **HITL**：value_path 缺失、门禁目标不明确、团队协调冲突等。

### § 6.4 Round 完成后的强制动作
- **质量门禁目标**：以 `spec/verification` 与对应约束/宪章为准（由 spec/constraints/AICTXT 的具体内容决定；Build 不内置数值）。
- **度量方式**：按 AICTXT/Constraints 记录的测试工具与口径执行；若缺口则登记 `SPEC_GAP`。
- **失败处理（Auto-first）**:
  - 默认：Round 标记为 RED + Dashboard TODO 登记补测/修复任务 + 继续生成计划（不阻塞）
  - 仅当需要“回滚/覆盖既有产物/改变追溯口径”等用户授权动作时，才触发 HITL 决策

### § 6.5 协调窗口操作协议

- 本级不展开；如遇协作/交接需求，按 `§ 8.2 Round内智能触发`（隶属 `§ 8. HITL检查点设计（HITL_CHECKPOINTS）`）触发 HITL，并在 Dashboard Progress Snapshot 留痕。
## § 7. 上下文提炼与追溯策略（CONTEXT_AND_TRACE）

### § 7.1 追溯字段验证清单 ⭐ 权威SSOT

> **引用**: `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4 + 当前项目 `_sys/spec_stage_*` 中引用的命名权威文件（以实际链接为准）

### § 7.1.1 Artifact 追溯字段的映射（基础主链）

**必填字段（编译期最低要求）**
- **AC**：`source_us`
- **VS**：`source_us`
- **GOAL / SC**：默认 `primary_us/source_us`；GOAL 还必须有 `sc_ref`；`source_vs` 仅可选横向校验

**可选一致性增强（不进入强制追溯主链）**
- **SD / DM / UID / CONTRACT**：使用 `source_us`（主US）或 `related_us`（多US覆盖）锚定需求；由 VS 的
  `### 设计输入索引（Design Inputs Index）` 汇总引用（DESIGN 阶段禁止 `source_vs`）

**基础追溯主链（最小闭环）**:
- **验收线（派生链）**: US→AC（AC.`source_us`）
- **价值主线（派生链）**: US→GOAL/SC（GOAL/SC.`primary_us/source_us`；`source_vs` 仅可选横向校验）
- **设计输入链（正文引用/一致性验证）**: SD/DM/(UID)/CONTRACT 以 `source_us/related_us` 锚定需求，并由 VS 的 Design Inputs Index 汇总引用

### § 7.1.2 追溯链验证脚本（Step 10 可选执行）
本引擎仅要求基础主链闭合，验证方法保持工具无关：

- **抽样核对**：对 AC/VS/GOAL/SC 的 Front Matter 抽样检查必填 `source_*` 是否存在且指向有效 ID
- **证据记录**：把“抽样范围/发现/修复动作/复核结果”写入 Dashboard Progress Snapshot（必要时补充 Evidence ID）
- **失败处理**：发现断链/缺失 → 标 `📌 待补` + 登记 Dashboard TODO；优先回到对应 Step 自修复并继续生成；仅当缺口导致无法生成权威产物或需要用户授权型动作时触发 HITL

### § 7.1.3 GOAL 注释规范执行指导（Step 8 同步操作）
**执行时机**：Step 8 生成/调整 SubPlan 时同步完成；Step 10 巡检时复核闭环。

**最小要求**
- 新增/修改的“核心代码/核心测试/关键配置”附近存在 `GOAL: GOAL-XXX`
-（Session 4 推荐）关键文件额外包含 `TRACE` 注释块（`source_goal/source_vs/source_us/source_sc`；多来源用 `related_*`；`source_goal == GOAL:`）
-（Session 4 执行期纪律）单文件行数 `>600` 评估分拆；`>800` 必须分拆后再继续/提交
- Dashboard 中记录：变更对象（路径）+ 关联 GOAL + Evidence（commit/PR 或 Evidence ID + 证据指针）

### § 7.2 上下文提炼

**核心问题**: 避免上下文爆炸（100+条AC但Round只需3条）

**解决方案**: 精准引用，按需加载

### § 7.2.1 构建文档引用映射表（多维映射）

**映射类型**: US→AC映射 | US→VS映射(value_path) | US→SC映射(Scenario Collection；`source_vs` 可选横向校验)

### § 7.2.2 精准引用路径设计（精准引用）

**Round规划引用格式**: 定位关键词(搜索"US-XXX"/"AC-XXX"/章节名) + 读取范围 → 信任LLM能找到信息

### § 7.2.3 代码 / 测试 注释规范（GOAL + TRACE，面向 Session 4）

本规则以 SubPlan 宪章为 SSOT（避免在 Builder 里重复维护）：
- slice：见 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` `§2.6`（GOAL/TRACE 注释纪律）与 `§2.2`（必需结构中的 `Code Trace/Code Size Gate` 槽位）。
- non-slice INFRA：见 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` `§2.6` 与 `§2.2`。
- non-slice INTEGRATION：见 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md` `§2.6` 与 `§2.2`。
- 编译期要求：在 SubPlan 中明确“哪些文件需要写 GOAL/TRACE/CodeSize Gate”，
  并填充 Traceability Contract（US/AC/GOAL/SC/VS + SUBPLAN_REF + TARGET_FILES），
  把缺口登记到 Dashboard（编译期不改代码；代码改动属于 Session 4 执行回合）。

### § 7.3 DESIGN Artifacts读取策略 ⭐ UID集成

> **定位**: 指导如何从DESIGN阶段的SPEC artifacts（VS/SD/DM/UID/CONTRACT）读取并提炼为VERIFICATION阶段的执行上下文

### § 7.3.1 Registry First 原则（继承 § 4.1 Registry First 原则（核心策略））

**读取优先级**:
1. **优先**: 从 `spec/spec_artifacts_registry.md` 读取VS/SD/DM/UID清单和路径
2. **解析**:
   - VERIFICATION: 默认通过 `primary_us/source_us` 绑定到 US（GOAL/SC）；`source_vs` 仅可选横向校验
   - DESIGN: 输入文档通过 `source_us/related_us` 锚定需求；与 VS 的关联通过 VS 的 Design Inputs Index（正文）建立
3. **降级**: Registry缺失时，按宿主文件族名扫描 `spec/design/*.md`

**DESIGN artifacts（以 Registry 为准）**: VS (必需) / SD (推荐) / DM (推荐) / UID (条件化) / CONTRACT（如设计中存在则纳入）

### § 7.3.2 UID条件化使用原则

**核心理念**: VERIFICATION阶段**读取并使用已存在的UID**，不推断、不生成

**职责边界**:
- **DESIGN阶段**: 给出 `Visual UI: yes/no/unclear` 判定，并在 VS（DESIGN 最后产出）中显式写清结论 + Design Inputs Index 引用；`unclear` 应在 Session 2 推敲中被收敛为 yes/no
- **VERIFICATION阶段**: 读取Registry中已存在的UID，通过 VS 的 Design Inputs Index 绑定 VS→UID

**执行逻辑**:
1. 从Registry扫描UID artifacts（通过PREFIX: UID识别）
2. 读取每个UID的`source_us`字段，并在 VS 的 Design Inputs Index 中查找该 UID ID，建立VS→UID映射
   - 若索引缺失但存在同 `source_us` 的唯一 VS：可临时绑定并标记 `📌 待补`（要求补齐索引）
   - 若存在多个候选 VS：标记 `📌 TRACE_AMBIGUOUS` + 登记 Dashboard TODO；不做绑定，不猜测，继续生成其余计划内容
3. 若VS无对应UID：
   - 视为"无视觉UI"或"未选择生产"的候选情形；标记 `📌 待确认` + 登记 Dashboard TODO（在 Session 2 收敛）
   - 在 Session 3 不推断、不生成 UID；SubPlan 中仅写明“如需 UI，则需先在 DESIGN 补齐 UID”
4. 明确跳过场景: Backend API / CLI工具 / Headless服务

**反模式** (禁止):
- ❌ 通过关键词（"按钮"/"表单"）推断是否需要UID
- ❌ 在VERIFICATION阶段生成UID内容
- ❌ 硬编码UID文件路径（必须走Registry）

### § 7.3.3 UID内容提炼要点（最小版）

**仅在UID artifact已存在时执行**:

**输入来源**:
- VS的D1维度（UI交互描述）
- UID artifact正文（界面结构+组件+交互）
- VS关联的NFR（响应时间/移动端/无障碍）
- DM（数据模型，如需关联）

**提炼要点**（默认）:
- **界面结构**: 提取布局说明（示例: "登录页面：顶部Logo，中部表单，底部按钮"）
- **关键组件**: 提取UI组件清单（示例: "文本输入框×2、主按钮×1、链接×1"）
- **交互要点**: 提取核心交互流程（示例: "点击登录→loading→成功跳转/失败提示"）

**质量验证**:
- [ ] UID覆盖VS-D1的所有UI交互点（无遗漏）
- [ ] UID无业务逻辑描述（职责边界清晰，VS-D1负责逻辑）
- [ ] Front Matter追溯链完整（`source_us/related_us` 指向有效US；且与对应 VS 的 `source_us` 一致）

**与VS-D1的职责分工**:
- **VS-D1**: 业务交互流程 + 数据流 + 系统响应（What to do）
- **UID**: 界面结构 + 视觉规范 + 组件定义（How to show）

### § 7.3.4 SD/DM读取方法（保持原有）

**System Design (SD)**:
- 从Registry读取SD artifacts
- 提取交互流程，指导集成测试设计
- 以 VS 的 Design Inputs Index 为入口定位对应 SD；必要时用 SD 的 `source_us/related_us` 做一致性核对

**Data Model (DM)**:
- 从Registry读取DM artifacts
- 提取数据结构，指导数据访问层实现
- 以 VS 的 Design Inputs Index 为入口定位对应 DM；必要时用 DM 的 `source_us/related_us` 做一致性核对

**执行时机**: Phase 1初始化时统一读取，SubPlan生成（Step 8）时按GOAL关联的VS提炼相关内容

## § 8. HITL检查点设计（HITL_CHECKPOINTS）

### § 8.1 Phase边界协作检查

- **Phase Gate（不默认触发 HITL）**: Step 8/11/14 的 Gate 由 AI 自检并将 PASS/FAIL + 证据指针写入 Dashboard 后继续；仅在 Gate FAIL 且无法自修复、或需要用户授权型动作（清空/重建 `_exec_specs/_current/`）时触发 HITL。

### § 8.2 Round内智能触发

- **默认策略**: Auto-first（自动推进）。先自修复与补齐证据，再请求 HITL；避免在流程中频繁打断用户。
- **即时触发（仅兜底）**: 多解且影响面大、或必须由用户授权的破坏性动作；否则统一登记 Dashboard TODO 并继续推进可生成部分。
- **输出纪律**: HITL 结果 = 决策 + 下一步（决策人可选）；必须写入 Dashboard（可选同步到版本控制提交信息/变更记录）。

### § 8.3 Git 日志记录规范

- 本级以 Dashboard Progress Snapshot 为唯一实时区；Git 为可选证据载体（不作为前置）。

### § 8.3.1 HITL 决策记录标准格式

- 本级只要求把“决策 + Next + 证据指针（可选 Evidence:）”写入 Dashboard Progress Snapshot。

### § 8.3.2 Git 日志 & Reflection 模板

- 本级 Git 可选；Reflection/日志可直接写入 Dashboard Progress Snapshot，禁止新增独立日志文件。

### § 8.4 测试资产建设与门禁

- 本级门禁目标见 `§ 6. Round规划方法（PDCA）（ROUND_PLANNING）`；测试资产要求与门禁复核在 Phase B（Step 9-11）落地。

## § 9. 动态Plan更新策略（PLAN_UPDATES）

### § 9.1 模板使用说明

> ⚠️ **执行纪律**: 未完成 Step 0 并播报前，禁止复制或生成本节任何模板内容。

**占位符替换**: `{{SPEC_PRJ_NAME}}` `{{SPEC_PRJ_DESC}}` `{{SPEC_USER_COLLABORATION_MODE}}` `{{SPEC_PRJ_ROOT_DIR}}` `{{N/X/MIN/MAX}}`

**核心规则**:
- `[使用§X的模板]` → 完整复制§X内容并填充占位符
- 多实例展开 → 每个Phase/Round完整复制模板，禁止"同上"或"参考"
- 映射关系 → 生成实际映射表，不留空占位符

### § 9.2 动态 Plan 更新策略

**核心理念**: 计划稳定优先，必要时更新。三阶段架构(REQUIREMENTS→DESIGN→VERIFICATION)已稳定。

### § 9.2.1 更新触发
- 架构重大调整
- Phase执行偏差>50%
- 新增/删除Phase

### § 9.2.2 执行流程
- Phase结束评估 → 生成更新建议 → 默认执行“最小必要变更”并更新文件+版本递增；仅当涉及追溯口径变更/大规模重排/破坏性动作（覆盖/删除/归档）时触发 HITL

### § 9.2.3 不触发场景
- Round微调±2轮
- 具体实现调整
- GOAL/AICTXT整合细节调整
- Dashboard 文本小修

### § 9.2.4 追溯要求
- 每次更新在 Dashboard Progress Snapshot 记录变更原因 + Evidence 指针（commit/PR/Evidence ID）

## § 10. ExecSpecMasterPlan.md 生成指南 ⭐ 总控概览（MASTERPLAN_GUIDE）

**定位**: 总控 Progress Plan（约 180~250 行），作为执行蓝图的静态文档；所有实时进度记录请写入 Dashboard。

**生成步骤（保持静态，不写入实时状态）**
- [ ] **直接复制** `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md §5（MASTERPLAN_TEMPLATE_SKELETON）` 并替换占位符；本文件不再描述 slot 细节。
- [ ] 使用同一宪章的 `§1.3/§1.4/§1.5` 校验 **SubPlan 索引、GOAL 覆盖表、integration cadence**；Builder 只需要执行“填充 + 校验”，不另行写规则。
- [ ] 依赖/风险/HITL 等静态区块一律按照宪章引用；若需要扩展字段，请先更新 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md`，再在此引用章节号。

**检查要点**:
- GOAL 静态覆盖 100%；依赖图无冲突；所有字段描述计划期望，无实时数值；引用字段正确并与 Constraints 一致。
- **数量一致性（强制）**：SubPlan 索引表行数必须等于 `TOTAL_SUBPLANS`（non-slice + slice），且与文件系统一致；WS 序号从 `WS00` 起连续无缺号；non-slice `ExecSpecSubPlan_*.md` 编号必须从 `00` 起连续无缺号（从 00 连续编号时：`TOTAL_SUBPLANS_NON_SLICE = MAX_SUBPLAN_ID + 1`）；slice `exec_spec_sub_plan.md` 以 `slice_id` 为主键，不编号。
- 若存在并发 slice：`INTEGRATION_POINTS_TABLE.reason_tags` 必须包含 `DRIFT_CONVERGENCE`，且对应 `runnable_demo_gate` 标注 Drift Convergence 前置条件。

模板骨架不在本文件重复维护，统一以 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` 为准：
- MasterPlan 模板骨架：见 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` `§5（MASTERPLAN_TEMPLATE_SKELETON）`

## § 11. 子计划生成指南（SUBPLAN_GUIDE）

- 命名/结构/执行协议：直接引用 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md`、`..._NonSlice_Infrastructure.md`、`..._NonSlice_Integration.md`。
- 模板：复制 `_sys/agentic_coding/templates/ExecSpec_Template_SliceSubPlan.md`、`ExecSpec_Template_NonSlice_Infrastructure.md`、`ExecSpec_Template_NonSlice_Integration.md` 并按宪章填充（启动/完结协议槽位、Runtime Variables 等）。
- slice：`Strategy` 必须包含 `Shared Decisions Impact`（Impact + Decision Requests；无则写 `NONE`）。
- INTEGRATION：Runnable Demo Gate 若涉及并发 slice，必须写 Drift Convergence 前置条件（证据指向 Dashboard）。
- 其他写作要点（入口地图、Round 规划、GOAL 注释等）随宪章与 `ExecSpec_Execution_Runbook.md` 执行；本节不再重复。

## § 12. ExecSpecMasterConstraints.md 生成指南（CONSTRAINTS_GUIDE）

- 模板入口：复制 `_sys/agentic_coding/templates/ExecSpec_Template_MasterConstraints.md`，按 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` 填充。
- 重点：Canonical Paths、命名/引用规范、Repo Layout、Scope Guard、Shared Decisions (SSOT)、Config Contract（引用 AICTXT host + `NO_DEDICATED_PORTS` Sentinel）与 Change Log。
- 逐项检查：路径集合完整、禁止区域显式、Config Contract 键集合与 AICTXT 一致、变更日志记录证据指针。

## § 13. ExecSpecMasterDashboard.md 生成指南 ⭐ Consumer（DASHBOARD_GUIDE）

- 模板入口：复制 `_sys/agentic_coding/templates/ExecSpec_Template_MasterDashboard.md`，以 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` 为唯一口径（必填板块、Runtime Variables、更新顺序、弱模型兜底）。
- Progress Snapshot 是唯一实时更新区；其余板块保持静态引用（SubPlan 索引、GOAL_STATUS、Inspection Summary 等），Evidence 优先使用 Git。
## § 14. 执行入口与索引（EXECUTION_ENTRY）

### § 14.0 如何使用本章

核心执行流程位于本章的 `§ 14.1 核心执行工作流（Phase A→B→C）（CORE_WORKFLOW）`。建议先完成方法论章节（§0-§13）的准备，再按 `§ 14.1 核心执行工作流（Phase A→B→C）（CORE_WORKFLOW）` 的 Step 行记录逐行推进；每个 Step 的细节说明见 `§ 14.3 逐步核对清单`。

**最小证据样例（Evidence Minimal Example）**：见 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§1.2（PROGRESS_SNAPSHOT_FIELDS）/§9（DASHBOARD_TEMPLATE_SKELETON）`（写入 Dashboard 的 `Progress Snapshot`）。

### § 14.1 核心执行工作流（Phase A→B→C）（CORE_WORKFLOW）

> ⚠️ **核心提醒**：本章节是 ExecSpec 编译的唯一执行入口。除非触发 HITL 升级或 E1 紧急协议，禁止跳步或并行执行。

> 🛡️ **Phase Gate 约束（Auto-first）**：每个 Phase 结束前必须交付指定产物。默认由 AI 完成 Gate 自检并将 PASS/FAIL + 证据指针写入 Dashboard 后继续；仅在 Gate FAIL 或需要用户授权型动作（例如清空/重建 `_exec_specs/_current/`）时触发 HITL（见 `§ 14.4 偏航与恢复`）。

| Step | Name（STEP_KEY） | Inputs | Outputs | Done | Next |
|---|---|---|---|---|---|
| Step 0 | Root & SSOT（STEP_00_ROOT） | Inputs: § 0.0 ExecSpec 根目录与链接规范（ROOT_AND_LINKS） + `_DIRECTORY_CONTEXT.md` | Outputs: root confirmed；`_exec_specs/_current/` 目录就绪（允许创建目录，但禁止创建 ExecSpec 正文） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “根目录与 SSOT 已播报确认” | Next: Step 1 |
| Step 1 | Read scaffold & registry（STEP_01_DISCOVERY） | Inputs: § 4. 文件发现与识别策略（FILE_DISCOVERY） + `spec/spec_artifacts_registry.md` | Outputs: artifact inventory + `GOAL_INDEX`（in-memory；必要时 `Optional: _exec_specs/_current/_scratch/_GOAL_INDEX.md`） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “Registry 已读取，artifacts 识别完成” | Next: Step 2 |
| Step 2 | Phase 划分（STEP_02_PHASE） | Inputs: § 5. Phase划分方法（核心）（PHASE_PARTITIONING） | Outputs: Phase 切分草稿（in-memory；`Optional: _exec_specs/_current/_scratch/_PHASE_PLAN.md`） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “Phase A/B/C 切分完成并能解释依据” | Next: Step 3 |
| Step 3 | SubPlan 划分（STEP_03_SUBPLAN） | Inputs: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_*`（命名/结构/模板索引） + § 6. Round规划方法（PDCA）（ROUND_PLANNING） | Outputs: SubPlan 列表草稿（in-memory；`Optional: _exec_specs/_current/_scratch/_SUBPLAN_INDEX.md`） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “SubPlan 覆盖 VS/GOAL 且无遗漏” | Next: Step 4 |
| Step 4 | Round 规划（STEP_04_ROUND） | Inputs: § 6. Round规划方法（PDCA）（ROUND_PLANNING） | Outputs: Round 规划草稿（in-memory；`Optional: _exec_specs/_current/_scratch/_ROUND_PLANNING.md`） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “每个 SubPlan 的 Round/门禁可执行” | Next: Step 5 |
| Step 5 | Compile Constraints（STEP_05_CONSTRAINTS） | Inputs: § 12. ExecSpecMasterConstraints.md 生成指南（CONSTRAINTS_GUIDE） | Outputs: `_exec_specs/_current/master/ExecSpecMasterConstraints.md` | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “Constraints 已生成且无冲突” | Next: Step 6 |
| Step 6 | Draft Dashboard（STEP_06_DASHBOARD_DRAFT） | Inputs: § 13. ExecSpecMasterDashboard.md 生成指南 ⭐ Consumer（DASHBOARD_GUIDE） | Outputs: `_exec_specs/_current/master/ExecSpecMasterDashboard.md`（框架版） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “Dashboard 框架就绪（含 Progress Snapshot）” | Next: Step 7 |
| Step 7 | Compile MasterPlan（STEP_07_MASTERPLAN） | Inputs: § 10. ExecSpecMasterPlan.md 生成指南 ⭐ 总控概览（MASTERPLAN_GUIDE） | Outputs: `_exec_specs/_current/master/ExecSpecMasterPlan.md` | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “MasterPlan 已生成并索引 SubPlan/Constraints” | Next: Step 8 |
| Step 8 | Compile SubPlans×N（STEP_08_SUBPLANS） | Inputs: `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_*` + `_sys/agentic_coding/templates/ExecSpec_Template_*` + § 7.2 上下文提炼 + § 7.3 DESIGN Artifacts读取策略 | Outputs: `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md` + `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md` | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “全量 SubPlan 已生成且无占位符” | Next: Step 9 |
| Step 9 | Coverage 复核（STEP_09_COVERAGE） | Inputs: Step 8 outputs | Outputs: Dashboard coverage 复核记录 + TODO | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “覆盖缺口已登记并给出修复入口” | Next: Step 10 |
| Step 10 | 文档巡检（STEP_10_INSPECTION） | Inputs: Step 5–8 outputs + Dashboard | Outputs: Dashboard `Inspection Summary` + TODO | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “巡检结论与证据指针已写入 Dashboard” | Next: Step 11 |
| Step 11 | 完整版 Dashboard（STEP_11_DASHBOARD_FINAL） | Inputs: MasterPlan + SubPlans + Dashboard + `GOAL_INDEX` | Outputs: `_exec_specs/_current/master/ExecSpecMasterDashboard.md`（完整版） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “Inspection Summary 与 Progress Snapshot 已对齐” | Next: Step 12 |
| Step 12 | Snapshot & Evidence（STEP_12_EVIDENCE） | Inputs: Dashboard（`Optional: git`） | Outputs: Progress Snapshot 更新 + 证据指针（commit/PR/Evidence ID） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “证据已固化，Next 指向 Step 13” | Next: Step 13 |
| Step 13 | Deliver Dashboard（STEP_13_DELIVER） | Inputs: Dashboard + 最新摘要 | Outputs: Dashboard 终版交付（Snapshot 已更新） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “交付完成且待确认项清单明确” | Next: Step 14 |
| Step 14 | Finalize & broadcast（STEP_14_FINAL） | Inputs: Dashboard（`Optional: git`） | Outputs: 最终封版 + Build 播报（Git 最小提交 / Evidence） | Done: § 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD） + “Build 完成并触发 Inspect” | Next: Post-Compile Inspect（`_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`） |

### § 14.2 产物生成顺序
- Step 5：`_exec_specs/_current/master/ExecSpecMasterConstraints.md`
- Step 6：`_exec_specs/_current/master/ExecSpecMasterDashboard.md`（框架版；含 `Progress Snapshot`）
- Step 7：`_exec_specs/_current/master/ExecSpecMasterPlan.md`
- Step 8：`_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md` + `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
- Step 11：`_exec_specs/_current/master/ExecSpecMasterDashboard.md`（完整版）
- Step 12–14：Dashboard `Progress Snapshot` 更新 + 证据固化（可选 Git）

### § 14.3 逐步核对清单

**Step 0（工作量：轻载）｜根目录确认 + _exec_specs/_current/目录管理**
- **输入**: 仓库目录结构（应同时看到 `_DIRECTORY_CONTEXT.md`、`SPEC_READ_FIRST.md`、`spec/` 规范目录 以及 `_sys/` 生产工具目录）。
- **操作**:
  - **SSOT 入口确认（强制）**: 本次 ExecSpec 编译必须以 `AGENTIC_SPEC_FORGE/agentic_coding/Build_Exec_Spec_Plans.md` 为唯一指南入口（SSOT）。在 Step 0 的对话播报中写明所读取的 SSOT 路径与版本标识（如文档内版本戳/变更日志条目）；禁止“凭记忆/读旧副本”继续生成。
  - **根目录定位**: 读取 `_DIRECTORY_CONTEXT.md` 执行锚定协议，确认当前为编码场景（`spec/` + `_sys/` 存在）。使用当前环境的“工作目录/文件树确认方式”验证已处于项目根目录（能看到 `_DIRECTORY_CONTEXT.md`、`spec/`、`_sys/`）。
  - **_exec_specs/目录管理**:
    - 检查 `_exec_specs/` 目录存在，不存在则创建
    - 检查 `_exec_specs/_current/` 目录存在，不存在则创建基础结构：
      - `_exec_specs/_current/README.md`（仅写入口指针，不写状态；使用 `_sys/agentic_coding/templates/ExecSpec_Template_Current_README.md`）
      - `_exec_specs/_current/master/`
      - `_exec_specs/_current/_subplans_non_slice/`
      - `_exec_specs/_current/_subplans_slices/`
      - `_exec_specs/_current/_iteration_control/`
      - `_exec_specs/_current/_scratch/`
      - `_exec_specs/_current/_reports/`
    - 若 `_exec_specs/_current/_iteration_control/work_items.md` 不存在：创建最小空模板（可保留占位符），例如：
      ```
      # work_items (Iteration Control SSOT)

      ## Current Board (SSOT)
      | slice_id | Status | Now | Next | Evidence | Blocker | Exec Dashboard Ref |
      |---|---|---|---|---|---|---|

      ## Snapshots (append-only; short)
      ```
    - 若 `_exec_specs/_current/` 已存在：保持同一工作包；不归档不重建
  - **路径确认**: 确认后续所有 ExecSpec 产物写入 `_exec_specs/_current/`。模板中的 `../` 链接改写为项目根目录相对路径：master 引用使用 `_exec_specs/_current/master/ExecSpecMasterPlan.md`，引用 `spec/` 使用 `spec/...`。
  - **草稿管理**: 默认不生成临时草稿。如需暂存分析内容，确认 `_exec_specs/_current/_scratch/` 目录存在，仅在该目录下创建文件，并承诺 Step 5 前清理。
- **输出**: 对话播报（根目录确认 + `_exec_specs/_current/` 目录管理 + `work_items.md` 初始化结果）；待 Step 6 Dashboard 创建后，在 `Progress Snapshot` 追加“环境就绪”条目。
- **禁令**: Step 0 完成并播报前，禁止**新建/改写**任何 ExecSpec 产物正文；仅允许 `_exec_specs/_current/` 结构管理（不触碰 `_archive_<ARCHIVE_KEY>/`）。
- **进度提示**: `🧭 Step 0 — 环境就绪，自动进入 Step 1（无需确认）`。

**Phase 总览（Step 1→14，需完成 Step 0 后进入）**
- **Phase A — 组装装配（Step 1→8）**：读取脚手架、划分 Phase 与 SubPlan、规划 Round，生成 Constraints、MasterPlan 与全部 SubPlan。
- **Phase B — 质量验证（Step 9→11）**：复核 SubPlan 覆盖、巡检计划文档、生成带版本戳的 Dashboard。
- **Phase C — 同步封版（Step 12→14）**：刷新 Dashboard Progress Snapshot、证据固化与播报（可选 Git）。

> 🧭 **执行守则**：
- 按 Step 顺序推进，进度播报沿用 `§ 0.5 步骤完成标准格式 ⭐ AI Agent交互规范（STEP_COMPLETION_STANDARD）` 的模板，并附上 `{{COMPLETED_SUBPLANS}}/{{TOTAL_SUBPLANS}}` 与 `{{COMPLETED_ROUNDS}}/{{TOTAL_ROUNDS}}`。
- 所有成果即时写入 ExecSpec 工作包内的权威文档，对话中仅允许播报摘要与检查结果。
- Step 14 + Post-Compile Inspect 完成前禁止提出或执行计划外任务，确保 Scope Guard 生效。
- **文档边界（编译期）**：本工作流仅生成/巡检/封版 ExecSpec 工作包内文档；不执行 SubPlan 中的“代码改动/依赖安装/运行测试/部署发布”等动作。若需做这些动作，必须在 Post-Compile Inspect PASS 后、以 SubPlan 作为入口另开执行回合。

**Step 1（工作量：中载）｜读取脚手架 + 识别技术栈**
- **前置**: Step 0 已完成并播报根目录确认结论。
- **输入**: `spec/` 目录树，**特别是 `spec/spec_artifacts_registry.md` (Registry SSOT)**。

- **操作**:
  - 按 `§ 4.2 Registry 读取流程` 执行：读取 Registry，生成 artifacts 清单、做文件存在性验证、生成 `GOAL_INDEX`。
  - 按 `§ 4.5 Artifact 清单（摘要）` 复核：应识别 12 类 artifacts；UID 条件化规则同节执行。
  - 强制通读 Registry 定位到的 GOAL 宿主文件，并以其“GOAL 与 VS/US/SC 的关系定义”为后续绑定/追溯的权威口径（禁止硬编码路径或凭推断补写）。
  - 技术栈/结构识别：按 `§ 4.6 技术栈与结构识别`；不确定则用保守默认并在 Dashboard 标记 `📌 STACK_UNCLEAR`（不暂停）。
  - AICTXT 提炼（非敏感）：以 Registry 定位 AICTXT 宿主文件，提取 `Coverage Boundary / Project Profile / Config Contract` 的摘要供 Step 5 写入 Constraints；缺口用 `SPEC_GAP` 写回 Dashboard（不阻塞）。
  - **Config Contract（Env Vars）SSOT**：`## Config Contract (Env Vars)` 表是端口/主机/运行时资源键的唯一来源；仅复制 Key/Meaning/Sensitive/Dev/Test/Fail-fast 口径，不在 ExecSpec 自造变量名。若项目写了 `NO_DEDICATED_PORTS`（或等价语句）代表“全部走系统分配/外部配置”，也要把该行带入，以免后续环节自由发挥。若执行期确需新增键，必须先回到 AICTXT 更新并重新抽取，再继续 Step 5 之后的工作。
  - **并发策略口径**：若 AICTXT 在 Config Contract 中写了“端口范围/并发选择规则/非阻塞启动策略/运行期注入（env/CLI，禁止改源码或配置）”，仅将其作为 Constraints/Dashboard 的政策说明搬运；编译期不选择具体端口、不生成启动命令。
  - 复核 Step 0 的“保持同一工作包”策略已生效（`_exec_specs/_current/` 为唯一工作包入口，不应出现平铺 `ExecSpec*.md`）。

- **输出**:
  - Artifact 清单（基于 Registry；12 个核心 artifacts + 额外条目，如有；含 UID 条件化）
  - `GOAL_INDEX`（基于 Registry；用于覆盖检查与索引）
  - 技术栈/项目类型 + Registry 完整性摘要（缺口统一写入 Dashboard）
  - **输入就绪标记（最小 Gate）**：
    - 阻塞性缺口：先自修复（按 `§ 4.3/§ 4.4`）并写回 Dashboard；仍无法生成权威输入才触发 HITL
    - 非阻塞性缺口：标 `📌 待补` + 写明依据 + 登记 Dashboard TODO（不阻塞）

- **进度提示**: `🎯 Step 1/14 (7%) — 分析产出（基于 Registry），自动进入 Step 2（无需确认）`。

**Step 2（工作量：中载）｜Phase 划分**
- **输入**: Step 1 结果、CRAFT Phase 指南（以当前项目对应 CRAFT 为准）。
- **操作**: 按 VS/Story/价值链划分 Phase，并标注集成窗口与风险缓冲；如确需整理草稿，统一写入 `_exec_specs/_current/_scratch/phase_analysis_draft.md` 并标注创建时间。
  - **最小输出字段（建议写入 MasterPlan 供后续引用）**：
    - `PHASE_ID`、`VS_LIST`（或 `VS_RANGE`）、`GOAL_RANGE`（粗粒度即可）、`Integration Window`（按 `§ 5.4` 的早集成 cadence）
    - `Risk/Assumption`（只列 1-3 条最高风险/假设；其余进入 Dashboard TODO）
  - **执行提醒**：Phase 只是“编排骨架”，不要在 Step 2 过早写入实现细节；细节放到 SubPlan Round。
- **输出**: Phase 列表、依赖图草案（ASCII 或 Mermaid 均可）。
- **进度提示**: `🎯 Step 2/14 (14%) — 自动进入 Step 3（无需确认）`。

**Step 3（工作量：中载）｜SubPlan 划分**
- **输入**: Phase 结果、`GOAL_INDEX`。
- **当前 slice 范围（强制）**：仅枚举 `spec/verification/` 目录下的 slice_dir（排除 `_` 前缀目录与 `spec/_verification_archive_*/`）；归档目录不纳入本轮 SubPlan 规划
- **操作**: 绑定 GOAL/VS → SubPlan，编号并登记前置依赖；统计 `{{TOTAL_SUBPLANS}}`；草拟环境对照清单（端口、数据库、配置、数据刷新、凭证托管、健康检查脚本）；如确需辅助表格，统一写入 `_exec_specs/_current/_scratch/subplan_index_draft.md`。
  - **Config Contract 环境映射**：环境对照清单的字段必须 1:1 引用 AICTXT `Config Contract` 中的键（含 `NO_DEDICATED_PORTS` Sentinel）；若发现所需端口/主机未在 AICTXT 中注册，立即登记 `SPEC_GAP` 并暂停扩写，待 AICTXT 更新后再继续 Step 5/6/8。
  - **切分经验法则（默认）**（防止 SubPlan 过大/过虚）：
      - 一个业务 SubPlan 优先覆盖“同一 VS 下 1-3 个紧密相关 GOAL”（保持端到端闭环）
      - 每个 SubPlan 目标行数 400-800（含 expanded 快照），Round 数以 2-6 为常见区间
      - 任何“明显跨 VS 的 GOAL”默认先拆分到各自 VS（避免追溯与验收发散）；仅当无法拆分且无安全默认时触发 HITL
- **强制命名**:
  - non-slice 一律使用 `ExecSpecSubPlan_{序号}_{TYPE}.md`（`_subplans_non_slice/`）；禁止其他命名或额外子目录（例如 `spec_exec_subplans/`）。
  - `00` 序号用于 `ExecSpecSubPlan_00_INFRASTRUCTURE.md`（环境与脚手架准备）。
  - `ExecSpecSubPlan_{序号}_INTEGRATION_PHASE{N}.md`：按 `§ 5.4` 的早集成 cadence 插入（默认给出单一推荐并写入 Dashboard 依据）。
  - 最终追加 `ExecSpecSubPlan_{最终序号}_INTEGRATION_FINAL.md` 负责端到端验收与收尾。
  - slice 统一落在 `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`（同目录含 `exec_evidence.md`）。
- **输出**: SubPlan 索引表、环境对照清单草稿。
- **进度提示**: `🎯 Step 3/14 (21%) — 自动进入 Step 4（SubPlan 总数：{{TOTAL_SUBPLANS}}；无需确认）`。

**Step 4（工作量：中载）｜Round 规划 + Smoke Test 构造（可选）**
- **输入**: SubPlan 列表、VS/AC 详情、AICTXT策略摘要（来自Step 1）。
- **操作**:
  1. 为每个 SubPlan 规划 RED/GREEN/REFACTOR/Integration Round，注明质量门禁与缓冲
  2. 确保安排测试资产建设任务
  3. **Smoke Test 构造**（可选，基于 AICTXT 快速验证策略）⭐ Phase 8增强:
     - 若 AICTXT 提供“快速验证/冒烟”策略：从 SC 抽取 1 个 P0 场景形成清单，并在每个 `INTEGRATION_PHASE* / INTEGRATION_FINAL` 前执行一次（对齐 `§ 5.4` cadence）。
     - 证据写入 Dashboard（Git hash/PR/Evidence ID + 证据指针）；无 AICTXT 指导则跳过。
  4. 统计 `{{TOTAL_ROUNDS}}`
  5. 如确需草拟表格，仅可写入 `_exec_specs/_current/_scratch/round_planning_draft.md` 并在 Step 5 前清理
- **输出**: Round 规划明细 + Smoke Test 清单（可选）。
- **进度提示**: `🎯 Step 4/14 (28%) — 自动进入 Step 5（Round 规划进度：{{PLANNED_ROUNDS}}/{{TOTAL_ROUNDS}}；无需确认）`。

**Step 5（工作量：中载）｜生成 Master Constraints + 环境配置与隔离策略**
- **输入**: Round 规划、技术栈信息、环境对照清单草稿、AICTXT策略摘要（来自Step 1）、Smoke Test 清单（可选）。
- **操作**:
  1. 复制 `_sys/agentic_coding/templates/ExecSpec_Template_MasterConstraints.md` 至 `_exec_specs/_current/master/ExecSpecMasterConstraints.md`，按 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` 填充 Canonical Paths / Repo Layout / Scope Guard / Change Log。
  2. 用 AICTXT `## Config Contract (Env Vars)` 表填充模板中的 Config Contract 段落：只写 Key/Meaning/Fail-fast + 环境集合/注入来源，段首注明 AICTXT 宿主文件与 SN；`NO_DEDICATED_PORTS` 行始终保留。若需新增键，先回 Spec 补充后再继续。
  3. 在模板剩余槽位补写 Dev/Test/Prod（或 Team Sandbox）差异、数据初始化、凭证托管，并把环境健康检查结果写入 Dashboard Evidence（或 git commit）。
- **输出**: 更新后的 Constraints 文件 + 环境配置检查清单摘要。
- **进度提示**: `🎯 Step 5/14 (35%) — 阶段性输出，自动进入 Step 6（无需确认）`。

**Step 6（工作量：轻载）｜生成 Dashboard 框架 ⭐（默认不提交；如 Git 可用则 Step 14 执行最小提交）**
- **输入**: `ExecSpecMasterConstraints.md`（已生成）与 Phase/SubPlan 草稿信息。
- **操作**:
  1. 复制 `_sys/agentic_coding/templates/ExecSpec_Template_MasterDashboard.md`，按 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` 填充 Progress Snapshot/Inspection Summary/SubPlan 索引/GOAL_STATUS。
  2. 在模板的 Runtime Variables 段引用 Step 5 的 Config Contract（不得复制变量值，只写 `cadence/rigor/...` 和 Policy Actions Table），生成 `EFFECTIVE_POLICY` 后标记 `LOCKED`。
  3. 若 AICTXT 记录排他资源策略（端口范围/agent 槽位/非阻塞启动/运行期注入），在 Runtime Variables 补写简短 Policy Notes 并注明来源（仅摘要，不写具体端口值）。
  4. 若需记录阶段证据，可在 Dashboard Progress Snapshot 写“Dashboard 框架生成”并给出 Evidence；Git checkpoint 仍延后至 Step 14。
- **输出**: Dashboard 框架版（含唯一实时区和 Runtime Variables）。
- **进度提示**: `🎯 Step 6/14 (42%) — Dashboard 框架已就绪，自动进入 Step 7（无需确认）`。

**Step 7（工作量：中载）｜生成 MasterPlan**
- **输入**: Constraints、SubPlan/Phase 数据。
- **操作**: 生成 `ExecSpecMasterPlan.md`，补齐索引表、依赖图、GOAL 覆盖、HITL 接触点。
- **输出**: MasterPlan 文件。
- **进度提示**: `🎯 Step 7/14 (50%) — 阶段性输出，自动进入 Step 8（无需确认）`。

**Step 8（工作量：重载）｜生成 SubPlan × N**
- **输入**: MasterPlan、Round 规划、`GOAL_INDEX`。
- **操作**:

  **SubPlan Core Doctrine（核心口径，必须遵守）**
  - 按模板顺序填充；先完成 `Goal/Strategy/Acceptance`，再补齐 Trace/Size Gate 与 Round 计划。
  - `Round` 只是节奏单位（rhythm），不是过程脚本；过程细节留给执行回合展开。
  - 禁止因“快速/核心优先”裁剪 SubPlan/Round；范围调整只能回 Session 3 重编译或 HITL 授权 + Dashboard 留痕。
  - 槽位语义/消化规则/证据口径/禁止项/协议字段以对应 SubPlan 宪章为准（本节不重复）。
  - **Self-Describing Snapshot（slice）**：slice SubPlan 必须包含 expanded US/AC/SC，
    引用可选但不得替代 expanded 槽位；摘要槽位保持精炼。

  **SubPlan 逐个生成协议（强制，防模板漂移）**
  - **一次只生成 1 个 SubPlan 文件**：按 MasterPlan 的 WS 顺序逐个生成；non-slice 文件编号仍从 `00` 开始连续，但不代表全局顺序；生成并自检通过后才允许进入下一个。
  - **禁止并行/subagent**：不得使用并行任务或子代理生成 SubPlan；必须在同一上下文中“读取原文→生成→自检→再进入下一个”。
  - **生成方法（必须）**：每次生成 SubPlan 时，按类型复制模板：
    - INFRASTRUCTURE → `_sys/agentic_coding/templates/ExecSpec_Template_NonSlice_Infrastructure.md`
    - INTEGRATION_PHASE/INTEGRATION_FINAL → `_sys/agentic_coding/templates/ExecSpec_Template_NonSlice_Integration.md`
    - slice → `_sys/agentic_coding/templates/ExecSpec_Template_SliceSubPlan.md`
    再逐段填充槽位；禁止用“凭记忆/自由发挥”写 SubPlan。
  - **模板对齐（必须）**：模板必须覆盖对应宪章 `§2.2` 与 `§4` 的必需标题/协议槽位；
    若模板缺失或漂移，先修模板再编译（避免黑白无常口径分叉）。
  - **即时自检（必须）**：每生成 1 个 SubPlan，立刻执行本 Step 的“模板一致性/Traceability Contract”检查；若失败，必须当场重写该 SubPlan（不允许先生成下一个）。
  - **Runtime Variables Binding 守卫**：`Runtime Variables Binding（Session 4）` 段的 `Policy Actions Table` 只能引用 Dashboard `EFFECTIVE_POLICY` 中的键，而 Dashboard 键集来自 AICTXT `Config Contract (Env Vars)`；发现缺口需返回 AICTXT 补齐并重跑 Step 5→6→8，禁止在 SubPlan 内自造端口/主机名关键字。
  - 若 Dashboard 已记录排他资源 Policy Notes（来自 AICTXT），SubPlan 的 Policy Notes 必须引用同一来源并保持口径一致（可简述，不写具体值）。

  **Self-Describing Snapshot（slice，强制）**
  - **User Story (expanded)**：从 requirements 宿主文件复制完整 US 块（保持原顺序与原文），覆盖本 slice 的 US 集合（按 GOAL `source_us` 列表）。
  - **Acceptance Criteria (expanded)**：从 AC 宿主文件聚合完整 AC 列表（以 AC.source_us 匹配本 slice 的 source_us；
    可能跨多个 AC 文件，保留原编号与分组）。
  - **Scenario Collection (expanded)**：从 `spec/verification/<slice_id>/sc.md` 复制完整 SC（含 Given/When/Then）。
  - 每个 expanded 槽位必须写 `Source:` 路径（以 Registry 定位的宿主文件为准）。
  - `Code Trace Guidance` 必须绑定 `primary_us/source_us/sc_ref` 并强调 GOAL/TRACE 注释落点。
  - `Code Trace（Session 4）` 必须包含 Traceability Contract（US/AC/GOAL/SC/VS + SUBPLAN_REF + TARGET_FILES）。

  **Self-Contained Snapshot（non-slice，强制）**
  - **INFRA** 必须包含：
    - `STRUCT Snapshot (expanded)` / `AICTXT Snapshot (expanded)` /
      `Config Contract Snapshot (expanded)` / `Toolchain Baseline Snapshot (expanded)`
  - **INTEGRATION** 必须包含：
    - `Integrated Slice Snapshot (expanded)` / `Run Entry Snapshot (expanded)` /
      `Quality Gate Snapshot (expanded)`
  - 每个 expanded 槽位必须写 `Source:` 路径；如需压缩，必须含
    `Condensed:` + `Reason:` + `Key Facts` + `Detail Pointers`（并保持可执行要点）。

  **0. ⚡ INFRASTRUCTURE SubPlan 必要性（强制）**

  **触发条件**（满足任一即触发）：
  - ✅ `spec/verification/` 出现 STRUCT/AICTXT
  - ✅ `spec/verification/` 有环境/目录/依赖相关提示

  **执行动作**：
  - 生成 `ExecSpecSubPlan_00_INFRASTRUCTURE.md`，直接复制 `_sys/agentic_coding/templates/ExecSpec_Template_NonSlice_Infrastructure.md` 并填充。
  - 允许无 User Story；内容以 STRUCT/AICTXT/spec hints 为准。
  - 必须从 AICTXT 提取 TDD 工具链与测试环境要求（测试框架/Runner、环境注入方式、测试数据策略）并写入 INFRA SubPlan 的 Goal/Strategy/Acceptance/Runnable Demo Gate/Round 计划；缺失则标记 `SPEC_GAP` 并登记到 Dashboard。

  **失败处理**：
  - 漏生成或内容过薄 → 回到本步补齐，并登记 Dashboard TODO。

  ---

  **1. 批量生成 SubPlan（模板驱动）**

	  逐个生成或更新：
	  - non-slice：按类型复制对应模板并填充
	  - slice：`_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
	  生成后立即核对数量与连续性，并更新：
	  - `TOTAL_SUBPLANS_NON_SLICE`
	  - `TOTAL_SUBPLANS_SLICE`
	  - `TOTAL_SUBPLANS_ACTUAL`

  **必须包含**（检查清单）：
  - ✅ `ExecSpecSubPlan_00_INFRASTRUCTURE.md`（环境脚手架，必须第一个）
  - ✅ `ExecSpecSubPlan_{序号}_INTEGRATION_PHASE{N}.md`（按 cadence 可插入 0..N 个；若 MasterPlan 规划了则必须存在且落点匹配）
  - ✅ `ExecSpecSubPlan_{最终序号}_INTEGRATION_FINAL.md`（端到端验收，必须最后一个）
  - ✅ 每个 `slice_id` 均存在 `exec_spec_sub_plan.md` + `exec_evidence.md`
  - 缺失任何一项 → 回到本步骤补齐

  **SubPlan 模板硬要求（SSOT）**：见 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` / `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` / `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md` 的 `§2.2/§2.5/§10`。

  **Step 8 交付门禁检查（必须执行，不通过就回滚）**
  1. 文件数量：
     - 统计 `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md` 数量，记为 `TOTAL_SUBPLANS_NON_SLICE`
     - 统计 `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md` 数量，记为 `TOTAL_SUBPLANS_SLICE`
     - `TOTAL_SUBPLANS_ACTUAL = TOTAL_SUBPLANS_NON_SLICE + TOTAL_SUBPLANS_SLICE`
  2. 连续性：确认 non-slice SubPlan 编号从 `00` 起连续无缺号（若缺号/重复，必须先修正命名与索引表再继续）
  3. 一致性修正：将 MasterPlan/Dashboard 中的 `TOTAL_SUBPLANS` 统一改为 `TOTAL_SUBPLANS_ACTUAL`
  4. SubPlan 机械兜底检查（强制）：按对应 SubPlan 宪章 `§10（POST_BUILD_MECHANICAL_CHECKS）` 执行（占位符清零/禁止完成态/执行期协议槽位标签可命中）。
  5. SubPlan 结构与 Trace 最低要求（强制）：按对应 SubPlan 宪章 `§2.2（REQUIRED_STRUCTURE）` 的“必需结构 + 最低内容要求”逐个复核；缺失即回到 Step 8 重写该 SubPlan（不允许保留“半模板/旧模板”）。
  6. Round 计划禁词检查（强制）：`## Round 计划` 不得出现 `SKIP/MERGE/DEFER/跳过/合并/省略/裁剪/缩减`；命中即回到 Step 8 重写该 SubPlan。
  7. expanded 快照完整性（slice，强制）：按 `ExecSpec_Principles_SubPlan_Slice.md §10.5` 执行；
     `User Story/Acceptance Criteria/Scenario Collection (expanded)` 必须存在且含 `Source:` 行，且各自至少 1 行正文/1 条 AC/1 个 Scenario；
     仅有 `Source:` 或空骨架 → 视为 FAIL，回到 Step 8 重写该 SubPlan。
  8. 注释指引完整性（slice，强制）：仅对 slice SubPlan 执行（INFRA/INTEGRATION 不要求）。
     `## Code Trace Guidance` 必须出现 `GOAL/TRACE`，且至少命中 `primary_us` / `source_us` / `sc_ref` 任一字段；
     缺失即回到 Step 8 重写该 SubPlan。
  9. Traceability Contract 完整性（slice，强制）：仅对 slice SubPlan 执行。
     `## Code Trace（Session 4）` 必须包含 Traceability Contract，且含
     `US_LIST/AC_LIST/GOAL_ID/SC_REF/SLICE_ID/SUBPLAN_REF/TARGET_FILES`；
     任一缺失 → 回到 Step 8 重写该 SubPlan。
  10. Expanded Snapshot 完整性（non-slice，强制）：仅对 INFRA/INTEGRATION 执行。
      - INFRA：必须含四个 Snapshot 章节且各自含 `Source:` 与正文；
        若 `Condensed:`，必须含 `Reason` + `Key Facts` + `Detail Pointers`。
      - INTEGRATION：必须含三个 Snapshot 章节且各自含 `Source:` 与正文；
        若 `Condensed:`，必须含 `Reason` + `Key Facts` + `Detail Pointers`。
      任一缺失 → 回到 Step 8 重写该 SubPlan。
- **输出**: 完整的 SubPlan 文件集。
- **进度提示**: `🎯 Step 8/14 (57%) — 阶段性输出，自动进入 Step 9（SubPlan 已生成：{{COMPLETED_SUBPLANS}}/{{TOTAL_SUBPLANS}}，剩余 {{REMAINING_SUBPLANS}}；无需确认）`。
- **说明**: `REMAINING_SUBPLANS = TOTAL_SUBPLANS - COMPLETED_SUBPLANS`。

> ✅ **Phase Gate A → B**：Planning 工件完整性确认
>
> **必交付产物**（4项，缺一不可）:
> 1. **SubPlan 文件集完整**:
>    - 存在 `ExecSpecSubPlan_00_INFRASTRUCTURE.md`（环境脚手架）
>    - 若 MasterPlan 的 `INTEGRATION_POINTS_TABLE` 规划了 `INTEGRATION_PHASE*`：对应的 `ExecSpecSubPlan_{序号}_INTEGRATION_PHASE{N}.md` 必须存在且落点匹配（按 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` `§1.4.2（CADENCE_TO_INTEGRATION_PLACEMENT_RULES）`）
>    - 存在 `ExecSpecSubPlan_{最终序号}_INTEGRATION_FINAL.md`（端到端验收）
>    - 每个 `slice_id` 均存在 `exec_spec_sub_plan.md` + `exec_evidence.md`
>    - 文件总数 = `{{TOTAL_SUBPLANS}}`（non-slice + slice，与 Step 3 规划一致）
> 2. **MasterPlan 索引完整**:
>    - `ExecSpecMasterPlan.md` 存在且包含 SubPlan 索引表
>    - 索引表列出所有 SubPlan 的序号、GOAL_COVERAGE、依赖关系
> 3. **Dashboard SubPlan 追踪区已登记**:
>    - `ExecSpecMasterDashboard.md` 的「SubPlan 追踪」章节已填充
>    - 每个 SubPlan 都有对应的追踪条目（non-slice 序号 + slice_id）
> 4. **MasterConstraints 环境配置就绪**:
>    - `ExecSpecMasterConstraints.md` 存在且包含环境对照清单
>    - 健康检查脚本已执行（结果路径记录在 Dashboard）
>
> **验收标准**:
> - ✅ `TOTAL_SUBPLANS_ACTUAL == {{TOTAL_SUBPLANS}}`（non-slice + slice 文件数与 MasterPlan 声明一致）
> - ✅ `00_INFRASTRUCTURE` 和 `INTEGRATION_FINAL` 文件存在
> - ✅ MasterPlan 索引表的 SubPlan 数量 = 文件系统实际文件数
> - ✅ Dashboard「SubPlan 追踪」区条目数 = `{{TOTAL_SUBPLANS}}`
> - **通过率 = 4/4 必交付产物 = 100% ≥ 95% ✅**
>
> **卡点处理（Auto-first）**:
> - 若 SubPlan 文件数不匹配：默认回到 Step 3（重算 `{{TOTAL_SUBPLANS}}`）或 Step 8（补齐缺失 SubPlan 文件）并修复到一致后再继续；不默认触发 HITL。
> - 若索引不一致：默认回到 Step 7 修正 MasterPlan 索引表并同步 Dashboard；不默认触发 HITL。
> - 仅当用户明确要求“带缺口继续/接受技术债”或需要用户授权型动作时，才触发 HITL，并把决策写入 Dashboard（决策人可选）。
>
> **通过后行动**: 方可执行 Step 9（SubPlan 覆盖复核）

**Step 9（工作量：中载）｜SubPlan 覆盖复核**
- **输入**: `_exec_specs/_current/master/ExecSpecMasterPlan.md`、`_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md`、`_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`、`GOAL_INDEX`、`_exec_specs/_current/master/ExecSpecMasterConstraints.md`。
- **操作**:
  1. **目录与命名复核**：
     - 列出 `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md`，确认必备文件存在（`ExecSpecSubPlan_00_INFRASTRUCTURE.md`、所有 `ExecSpecSubPlan_*_INTEGRATION_PHASE*.md`、`ExecSpecSubPlan_{最终序号}_INTEGRATION_FINAL.md`）
     - 确认每个 `slice_id` 均有 `exec_spec_sub_plan.md` + `exec_evidence.md`
     - 总数需与 `{{TOTAL_SUBPLANS}}`、MasterPlan SubPlan 索引一致
  2. **GOAL 覆盖检查**（完整性验证）:
       - **要求**：`GOAL_INDEX` 中每个 GOAL，必须出现在某个 SubPlan 的 `GOAL_COVERAGE` 中（覆盖率 = 100%）。
       - **记录**：在 Dashboard 追加 `SubPlan Coverage Check`（字段：`SubPlan | GOAL | primary_us | sc_ref | 覆盖状态 | 缺口说明 | 修复动作 | 状态`（`source_vs` 可选））。
       - **失败处理**：发现缺口 → 登记 Dashboard TODO，并回到 Step 8 修补；仅当需要用户授权型动作或用户要求“带缺口继续”时触发 HITL。
  3. **模板完整性**：逐一抽查 SubPlan 的 Required 段（目标/Round/质量门禁/HITL/Artifacts），确保无占位符/空段；发现缺失立即返回 Step 8 修补。
  4. **记录缺口**：任何缺失、命名错误或 GOAL 未覆盖情形，先在 Dashboard 记下「问题 → 修复动作 → 状态」，必要时在 Dashboard TODO 登记下一步（决策人可选），之后才继续流程。
  5. **草稿与数量一致性**：若存在 `_exec_specs/_current/_scratch/`，确认无“未合入权威产物”的关键草稿；同时确保 SubPlan 文件数 = MasterPlan 索引数 = Dashboard 追踪条目数，否则回到 Step 8 修复并记录 Dashboard TODO。
    - 默认不允许在 `_exec_specs/_current/_scratch/` 留存 “coverage report / evidence report / 额外计划文档”；若确需保留“临时汇报/临时报告”，统一迁移到 `_exec_specs/_current/_reports/`，并把“结论 + 指针”写入 Dashboard（Evidence/Inspection Summary/Progress Snapshot）后再继续。
- **必交付**: 在 Dashboard「巡检记录」新增 `SubPlan Coverage Check` 表（SubPlan、GOAL、缺口、修复动作、状态），并刷新 `{{COMPLETED_SUBPLANS}}/{{REMAINING_SUBPLANS}}`；若发生返工，注明回滚至 Step 8 的细节。
- **输出**: 覆盖复核记录（Dashboard TODO 更新）。
- **进度提示**: `🎯 Step 9/14 (64%) — ✅ 覆盖确认完成，自动进入 Step 10（文档巡检；无需确认）`。

**Step 10（工作量：中载）｜ExecSpec 文档巡检**

- **输入**: `ExecSpecMasterConstraints.md`、`ExecSpecMasterPlan.md`、全量 SubPlan、`ExecSpecMasterDashboard.md`。
- **操作**:
  1. 按下方清单做巡检（I1/I2/I4/命名规范），可自愈问题立即修复。
  2. 需决策/跨团队的问题标 `📌 待确认`，并登记到 Dashboard TODO（截止时间/证据指针；决策人可选）。

**核心巡检清单（4项）**
- **I1-权威位置唯一性**：无重复 `id`；同类 artifact 不分散在多个权威文件中。
- **I2-完整性**：12 种 artifact 类型均至少出现 1 次（US/AC/NFR/VS/SD/DM/UID/CONTRACT/STRUCT/AICTXT/GOAL/SC）。
- **I4-追溯链完整性**：`AC.source_us`、`VS.source_us`、`GOAL.primary_us/source_us/sc_ref`、`SC.primary_us/source_us` 均存在且指向有效 `id`；`source_vs` 仅可选横向校验。
- **命名规范**：`id` 统一采用 `<PREFIX>-<SN>-NNN`，且 `SN` 不为空。

**验证方式（工具无关）**
- 优先使用项目自带检查脚本/IDE 全局搜索/系统自带文本搜索工具（任选其一）。
- 若缺少工具：采用“抽查 + 统计”兜底（至少：Constraints 1、MasterPlan 1、SubPlan 3、Dashboard 1），并在 Dashboard 记录抽样范围。

**巡检通过标准**（对齐当前约束宪章）：4 项均无阻塞性失败；否则回到对应 Step 修复并更新 Dashboard。

- **额外强制巡检（弱模型兜底，SSOT）**：
  - 数量一致性：见 `_sys/agentic_coding/principles/ExecSpec_Principles_MasterPlan.md` `§1.3（MASTERPLAN_COUNT_CONSISTENCY）`
  - Dashboard Runtime Variables / 占位符兜底：见 `_sys/agentic_coding/principles/ExecSpec_Principles_Dashboard.md` `§2（RUNTIME_VARIABLES_PANEL）/§6（WEAK_MODEL_GUARDS）`
  - SubPlan 占位符/禁止完成态/协议槽位标签：见 `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` / `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` / `_sys/agentic_coding/principles/ExecSpec_Principles_SubPlan_NonSlice_Integration.md` `§10（POST_BUILD_MECHANICAL_CHECKS）`
  - SubPlan expanded 快照完整性（slice）：`User Story/Acceptance Criteria/Scenario Collection (expanded)` 必须出现且含 `Source:`；见 `ExecSpec_Principles_SubPlan_Slice.md` `§2.2（REQUIRED_STRUCTURE）`
  - 权威文件边界与 scratch 约束：见 `_sys/agentic_coding/principles/ExecSpec_Principles_Constraints.md` `§1.1（CANONICAL_PATHS_AND_BOUNDARIES）`

- **必交付**: Dashboard `Inspection Summary` + Dashboard TODO 同步
- **输出**: 巡检记录（Dashboard 更新）
- **进度提示**: `🎯 Step 10/14 (71%) — 📋 巡检完成（4/4 检查通过），自动进入 Step 11（Dashboard 准备就绪；无需确认）`

**Step 11（工作量：重载）｜生成 Dashboard 完整版**
- **输入**: MasterPlan、SubPlan、Dashboard、`GOAL_INDEX`。
- **操作**: 生成 `ExecSpecMasterDashboard.md`，填充 KPI、GOAL_STATUS、预测分析、HITL 决策、测试资产状态；同步 TODO/Next Actions，与 Dashboard 编号一致。
- **硬要求**:
  - Progress Snapshot 的“当前状态/Next”必须与本次生成的 Step 一致（如果声明 Step 11 完成，则 Next 必须是 Step 12）
  - SubPlan 索引表不得出现 `<待Step X生成>` 等占位符；Snapshot 引用列统一写 `PS`（表示“见 Progress Snapshot”）
- **必交付**: Dashboard 完整版已落盘，Inspection Summary + TODO 已同步。
- **输出**: Dashboard 文件。
- **进度提示**: `🎯 Step 11/14 (78%) — 阶段性输出，自动进入 Step 12（Dashboard 进度：SubPlan {{COMPLETED_SUBPLANS}}/{{TOTAL_SUBPLANS}}, Round {{COMPLETED_ROUNDS}}/{{TOTAL_ROUNDS}}；无需确认）`。

> ✅ **Phase Gate B → C**：文档巡检与 Dashboard 就绪
> - **P0**：`ExecSpecSubPlan_00_INFRASTRUCTURE.md` 存在且非空（≥2 Round，引用 STRUCT/AICTXT）。
> - **必交付**：`ExecSpecMasterDashboard.md` 含 `Inspection Summary` 且已同步 TODO。
> - **验收**：Step 10 的 4 项巡检无阻塞；如有阻塞，回到对应 Step 修复并更新 Dashboard。
> - **通过后行动**：进入 Step 12（Dashboard Sync + 证据固化）。

**Step 12（工作量：中载）｜Dashboard Sync + 证据固化（默认不提交；如 Git 可用则 Step 14 执行最小提交）**
- **输入**: MasterPlan、SubPlan、Dashboard、`GOAL_INDEX`。
- **操作**:
  1. **更新 Dashboard Progress Snapshot**: 更新当前 Step/Phase/SubPlan/Round 进度、整体完成百分比
  2. **同步 GOAL registry**: 确保 Dashboard 中的 GOAL 状态与实际执行一致
  3. **复核代码/测试 GOAL 注释**: 验证代码注释与 GOAL 对应关系
  4. **证据固化（Auto-first，不暂停、不反问）**：
     - 本 Step 默认只记录 `Evidence ID + 证据指针` 到 Dashboard（例如“已生成/更新的 ExecSpec 文件清单 + 时间戳 + 校验结果”）。
     - 若 Git 可用：commit 默认延后到 Step 14 一次性执行（由 Step 14「Git 最小提交规则」保证）；避免在 Step 12 因“是否 commit”停顿。
- **输出**: Dashboard Progress Snapshot 更新 + 证据指针已记录（Git commit 如可用则在 Step 14 统一固化）。
- **进度提示**: `🎯 Step 12/14 (85%) — 📊 Dashboard 已同步并记录证据，自动进入 Step 13（无需确认）`。

**Step 13（工作量：轻载）｜Dashboard 交付**
- **输入**: Dashboard、最新 SubPlan 摘要。
- **操作**: 依据最新日志对里程碑、TODO/Triage、证据清单进行必要引用或勾选；所有实时指标仍集中在 Progress Snapshot；明确 `📌 待确认` 的后续动作（决策人可选）。
- **输出**: Dashboard 终版（Progress Snapshot 已更新，其他板块引用最新结果）。
- **进度提示**: `🎯 Step 13/14 (92%) — Dashboard 交付完成，自动进入 Step 14（无需确认）`。

**Step 14（工作量：轻载）｜最终封版与播报（如 Git 可用：最小提交；否则记录 Evidence）**
- **输入**: Dashboard（可选 Git）。
- **操作**:
  1. 最终封版前确认 Phase B/C 产物已写入 Dashboard（含 Progress Snapshot、TODO/Triage、证据指针）
  2. **Git 最小提交规则（Compile-mode，强制（如 Git 可用）；不反问）**：
     - 若检测到项目存在可用 Git（`.git/` 存在，且能执行提交）：**本次编译结束必须保证 `_exec_specs/_current/` 的变更已提交**（避免“编译成果未固化、不可追溯”）
     - 若 `git status` 显示仍有未提交变更：在此 Step 14 执行一次 `git add/commit`（建议只包含 `_exec_specs/_current/` 的变更），示例：`execspec: compile l1`
     - 提交后把 commit hash 写入 Dashboard「Git & 环境同步」或 Progress Snapshot 的 Evidence 字段，并确保 `git status` 干净（若存在非 `_exec_specs/_current/` 变更，视为 Scope Guard 违规，必须 STOP→修复后再继续）
     - 若项目未初始化 Git / 或无法提交（如未配置 user.name/email）：视为“无 Git 环境”，跳过 commit，并用 `Evidence ID + 证据指针 + 原因` 方式写入 Dashboard（不阻塞）
  3. 最后执行“Build 完成播报”（仅此步允许宣告 Build 完成；整体完成需 Inspect PASS）
  4. 立即执行 `_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`（White Guard），把 Inspect 结论写入 Dashboard。
- **输出**: 最终封版 + Build 播报 + 触发 Post-Compile Inspect（如 Git 可用：最小提交；否则记录 Evidence）。
- **进度提示**: `🎯 Step 14/14 (100%) — ✅ Build 完成，已触发 Post-Compile Inspect（如使用 Git：工作区已清理）`。

### § 14.4 偏航与恢复
- **Gate FAIL / 偏航处理（E1）**：STOP→Report→Rollback→Fix→Verify→Resume，并把失败原因/修复动作/证据指针/下一步追加到 Dashboard `Progress Snapshot`。
- **中断恢复**：若过程中断，先核对 Dashboard 最新条目，补齐 Phase Gate 所需产物，再从中断 Step 继续推进。

**End of Build_Exec_Spec_Plans.md**
