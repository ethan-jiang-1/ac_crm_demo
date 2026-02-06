# ExecSpec Execution Runbook（Session 4 总控）

> 📌 **定位**: Session 4（落实 ExecSpec）执行期总控与恢复协议（Start / Resume / Finish）
> 🔒 **文件属性**: 工具文档（建议只读）；由 ASF 复制到 `{SPEC_PRJ_ROOT_DIR}/_sys/agentic_coding/`
> 🎯 **目标**: 让 ExecSpec 执行“可暂停、可恢复、可收尾”，并把状态与证据统一落在 Dashboard（SSOT）

## § 0. 核心原则（SSOT + 少选择）

### TL;DR（执行期硬规则）
- **Session 3+ 等级中立**：执行只吃 spec/constraints/AICTXT 的真实内容；L1/L2/L3 仅用于 Session 1/2 生成 spec，进入 Session 3 后即“读掉等级差异”，不得以等级驱动门禁或裁剪。
- SubPlan/Round 不可跳过/合并/裁剪；要改范围只能回 Session 3 重编译或 HITL 授权 + Dashboard 留痕。
- `spec/spec_variables.md` 只作路径锚点使用（如 `SPEC_PRJ_ROOT_DIR`）；其余元数据不得驱动分叉或裁剪。
 - **执行前推荐**：运行 `///execspec-execution-readiness-audit`（Fail-Closed），未通过禁止开始/恢复执行。

### § 0.1 单一状态源（SSOT）
- **执行侧状态 SSOT**：`_exec_specs/_current/master/ExecSpecMasterDashboard.md` 的 `## Progress Snapshot`
- **计划 SSOT**：`_exec_specs/_current/master/ExecSpecMasterPlan.md`（索引/依赖/节奏）
- **执行单元 SSOT**：
  - non-slice：`_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md`
  - slice：`_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`（同目录含 `exec_evidence.md` 证据指针）

### § 0.2 少选择（默认只给 1 个推荐下一步）
- 默认输出 1 个推荐动作：`Proceed: <Next SubPlan file> (Round N)`
- 只有在需要用户授权型动作或存在硬阻塞时才触发 HITL

### § 0.2.1 范围完整性（禁止自裁）
- Session 3/4 只按 spec/constraints/AICTXT 的真实内容执行；忽略任何元数据分叉（含 L1/L2/L3 等级标签），不得借“快速/核心优先”缩小范围。
- MasterPlan 的 SubPlan 顺序只用于排序；不得合并、跳过或私自裁剪 Round。
- 任何范围调整（新增/删除/合并/延期）都必须回到 Session 3 重新编译，或触发 HITL 获得用户明确授权并写入 Dashboard。
  - 例：若要延后某 Round → 回 Session 3 重编译，或 HITL 授权后写 Dashboard TODO；不得在 SubPlan 内写“跳过 Round 2”。

### § 0.3 证据优先（Git 优先；无 Git 可容错）
- 优先用 Git commit/PR 作为 Evidence；若未初始化 Git 或无法提交，则用 `Evidence ID + 证据指针` 写入 Dashboard
- 禁止新增“第二份流水账文件”替代 Dashboard（进度与证据统一进 `Progress Snapshot`）
- 临时汇报/临时报告（例如执行期抽样核对、测试摘要、复检输出）统一写入 `_exec_specs/_current/_reports/`，并把“结论 + 指针”写回 Dashboard
- 关键点：**无论是否使用 Git，每个 SubPlan 完结都必须更新 Dashboard `Progress Snapshot`**（否则无法 Resume/交接）

### § 0.3.1 排他资源与端口绑定（Session 4）
- **SSOT**：仅使用 AICTXT `## Config Contract (Env Vars)` 中的键（端口/主机/资源）。
- **环境策略**：Prod 端口固定；Dev/Test 允许范围（在范围内选择空闲端口）。
- **并发策略**：如 AICTXT 声明“按 agent 编号映射槽位”，按规则取值；冲突则在范围内顺延，并记录实际选用值。
- **记录要求**：实际选用值写入 Dashboard `Progress Snapshot`（Evidence/Runtime Variables 相关条目）。
- **冲突处理**：Prod 固定端口不可用 → STOP + HITL（不自动换端口）。
- **非阻塞启动**：长驻服务不得阻塞主进程；优先用后台/独立进程方式启动，并记录停止/清理方式。若只能阻塞 → STOP + HITL。

### § 0.4 🔧 SKILL 能力挂载（Session 4 懒加载）

- SKILL 路由阶段(Skill_Routing_Stage): EXECSPEC_FULFILL
- 工作目录: `{项目根目录}/_exec_specs/_current/`
- 懒加载：默认不读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`（避免上下文干扰）。
- 显式触发：当用户第一次输入以 `///` 开头的命令时：
  1) 读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`（一次即可）
  2) 调用 `ASL_CONTEXT_DETECTOR` 准备上下文
  3) 按加载器协议执行该条 `///` 命令
- 语义询问：用户问“有什么SKILL/工具/技能”等（无 `///`）→ 提示输入 `///help`（不展开列表）。
- 索引入口：`_sys/spec_stage_skill/_INDEX_EXECSPEC_FULFILL.md`（按执行场景筛选）。
- SKILL 处理完成后，继续当前执行流程（不改变 SSOT 与 Evidence 规则）。

**⭐ 持续监听模式**:
> 读取本文件后，AI Agent 必须在整个执行期间持续监听：
> - 在处理每个用户输入时，**首先检查**是否以 `///` 开头
> - 如检测到 `///` 且尚未加载加载器：先读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md` 再执行该条命令
> - 如检测到 `///` 且加载器已加载：直接按加载器协议执行
> - SKILL 处理完成后，再继续当前执行流程

**⚠️ 执行要求**: SKILL 监听为后台机制，自动生效；默认持续启用（除非用户明确要求停用）。是否推进当前任务，遵循本文件的流程规则（入口类不主动推进、流程类继续推进）。

**🆘 困惑检测（Smart Helper）**:
> 执行期是你真正动手写代码的阶段，时间较长，遇到困惑很正常。
>
> **不知所措时**：
> - "我现在该干啥" / "卡住了" / "从哪开始" → 系统会定位你的进度，告诉你下一步
>
> **做完一个 SubPlan 后**：
> - 建议把你写的测试和代码给我看看，我帮你检查
> - "帮我看看这个测试" / "代码写得对吗" / "还差什么"
>
> **测试相关**：
> - "测试怎么写" / "写多少测试" / "测试失败了" → 系统会给出具体指导
>
> **进度相关**：
> - "做完了吗" / "还剩多少" / "下一个是什么" → 系统会告诉你进度
>
> **恢复执行**：
> - "之前做到哪了" / "怎么继续" → 系统会帮你定位并恢复
>
> 检测到困惑后，自动路由到 `confusion-helper-execspec-fulfill` 提供指导。
> 💡 **小提示**：每完成一个 SubPlan，建议把 deliverable 给我验证一下，确保质量。

## § 1. 快速入口（用户常见意图）

### § 1.0 我不知所措/需要帮助（Help）
> 💡 **适用场景**: 执行期是一个漫长的过程，遇到困惑很正常。直接说出你的困惑即可。

**你可以直接说**（无需任何命令）：
- "我现在该干啥？" → 系统会定位你的进度，告诉你下一步
- "这个代码对不对？" → 系统会帮你检查，给出明确结论
- "Round 是什么意思？" → 系统会用人话解释
- "测试失败了怎么办？" → 系统会诊断问题，给出解决方案

**或者使用命令**：
- `///help` → 查看所有可用的 SKILL 工具
- `///confusion-helper-execspec-fulfill` → 直接调用执行期解惑助手

**常见困惑速查**：
| 你的困惑 | 说什么 | 系统会做什么 |
|---------|-------|------------|
| 不知道从哪开始 | "我该从哪开始？" | 读取 Dashboard，告诉你第一个 SubPlan |
| 不知道当前进度 | "我跑到哪了？" | 定位最新 Progress Snapshot，告诉你位置 |
| 不确定代码质量 | "这样写对吗？" | 检查代码，给出 ✅/⚠️/❌ 结论 |
| 不理解 TDD 流程 | "TDD 怎么做？" | 解释：先写测试 → 运行失败 → 写代码 → 测试通过 |
| 测试跑不过 | "测试失败了" | 诊断原因，给出修复建议 |
| 不知道怎么收集证据 | "Evidence 怎么写？" | 告诉你需要什么（测试结果、代码截图等） |

### § 1.1 我上次跑到哪了？能继续吗？（Resume）
按固定算法（只读）定位“上次位置 + 推荐下一步”，然后最小化确认继续执行：
1. 读取 `spec/spec_variables.md` 的路径锚点字段 → 定位约束/AICTXT/Registry 入口（忽略元数据分叉，尤其是等级差异）
2. 读取 `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
3. 在 `## Progress Snapshot` 找到**最新一条**记录，抽取：
   - `Session / SubPlan / Round / Status / Evidence / Next / Blocker`
4. **Exit Gate 自检（强制）**：
   - 若 `Status: completed`（或用户声称“刚完成一个 SubPlan”），但 Dashboard 最新条目缺少 `Evidence` 或缺少 `Next`：视为“未关门”，必须先补齐 Dashboard（再继续）
   - 若 Git 不可用：`Evidence` 必须写 `Evidence ID + 证据指针`（并说明原因），不可留空
5. 输出固定骨架（避免自由发挥）：
   - `Last:` Session X / SubPlan <...> / Round <...> / Status <...>
   - `Blocker:` <...>
   - `Proceed:` <Next>
6. 进入最小化确认（不提供多选项）：
   - “我建议继续执行：`<Next>`。确认继续吗？（Y/n）”

### § 1.2 我想从头开始跑 ExecSpec（Start）
1. 确认 `_exec_specs/_current/` 已存在（若不存在 → 先回到 Session 3 编译 ExecSpec）
2. 读取 MasterPlan：`_exec_specs/_current/master/ExecSpecMasterPlan.md`
3. 读取 Dashboard：`_exec_specs/_current/master/ExecSpecMasterDashboard.md`
4. 以 MasterPlan 的 SubPlan 顺序为准，选择首个未开始的 SubPlan，写入 Dashboard `Progress Snapshot`：
   - `Status: in_progress`
   - `Next: Proceed: <SubPlan file> (Round 1)`

### § 1.3 我已经跑到尾巴了，怎么收尾？（Finish）
当 Dashboard 显示所有 SubPlan `completed`（或 `SubPlans: done == total`）时：
1. 运行最终集成门禁（如有 `INTEGRATION_FINAL` SubPlan，则以其 Acceptance 为准）
2. 更新 Dashboard `Progress Snapshot`：记录最终证据（commit/PR/Evidence ID）与“结束播报”
3. 如使用 Git：执行一次 finalize commit（建议只包含 Dashboard 与必要的摘要）

## § 2. Session 4 执行循环（SubPlan 驱动）

### § 2.1 SubPlan 启动前的“未提交变更收尾提交（如可提交）”（Git 可用时）

> 🎯 **目的**：容错“上一轮/上一个 SubPlan 漏提交”。只要 Git 可用，**进入任何 SubPlan 前先把工作区收尾到 clean**，避免证据丢失与状态漂移。

**规则（不反问）**：
1. 若项目存在可用 Git（`.git/` 存在，且能执行提交）：
   - 执行 `git status --porcelain`（或等价方式）检查工作区
   - 若为空（clean）：继续执行本 SubPlan
   - 若非空（dirty）：先执行一次“carryover commit”把当前变更提交后再开始本 SubPlan（示例提交信息：`carryover: preflight before <SubPlan file>`）
   - 提交后在 Dashboard `Progress Snapshot` 追加 1 条记录，说明“上一轮漏提交已收尾提交”，并写入 commit hash
2. 若 Git 不可用 / 无法提交（未配置 user.name/email 等）：不阻塞，但必须在 Dashboard 写 `Evidence ID + 证据指针 + 原因`（并继续按 SubPlan 执行）

### § 2.2 既有实现 Delta 自检（DRY 守卫）

> 目的：当 slice/spec 进入迭代或重复执行时，先识别“已经存在的实现/测试/配置”，只落实差值，避免重复造轮子或无意覆盖历史。
> **硬门禁**：任何 SubPlan 的 Round 1 开始前，必须完成 DRY 守卫并写入 Dashboard 或 work_items；未记录不得进入 Round。

**固定动作（所有 SubPlan 都适用）**：

1. **定位既有实现**  
   - 搜索仓库中带有 `GOAL: <ID>` 或 `TRACE: <...>` 注释的代码/测试文件。  
   - 查阅上一轮 Dashboard `Progress Snapshot` 与 `exec_evidence.md`，确认哪些文件/接口/测试已经交付。
2. **比对 spec 与代码**  
   - 对照 `spec/verification/<slice_id>/` 中的最新 `goal.md/sc.md`，梳理“需要增补/修剪/回滚”的清单。  
   - 若新增需求只是对原实现的小改/配置变更，记录“保留项 vs 新增项”列表；如为删减/废弃，则列出“需要移除/降级”的元素。
3. **登记差值**  
   - 在 Dashboard `Progress Snapshot` 或 `_iteration_control/work_items.md` 的 `Now/Next` 中写明“Delta 范围”（例如“保留 A/B，新增 C，移除 D”）。  
   - 若发现 spec 与代码已经一致（无需改动），明确写 `NO_DELTA` 并将 SubPlan 标记为 `completed`，写入证据（无需重新实现）。
   - **最小记录格式（建议）**：
     - `Delta: Keep=<...> | Add=<...> | Remove=<...> | Evidence=<...>`
4. **执行期纪律**  
   - 编码/测试阶段只针对差值动作；复用已有模块、函数或配置，禁止复制粘贴已有逻辑另起文件。  
   - 如需修改既有实现，先阅读文件、理解上下文，再更新；不可先删除后重写，除非 Dashboard/HITL 明确授权。

⚠️ 若上述自检发现“代码与 spec 已严重偏离”或“需要大规模清理才能继续”，将情况写入 Dashboard 并触发 HITL（让用户确认是否开启重构/回滚），避免在未知状态下继续投入。

### § 2.2.1 Traceability 标记落地（强制）

> 目的：确保代码可逆向追溯到 US + 关键 spec 产物（GOAL/SC/VS/AC）。

**固定动作（每个 slice SubPlan 必做）**：
1. 读取 SubPlan 的 `## Code Trace（Session 4）` → Traceability Contract
2. 在 **每个 Core file 文件头** 写入追溯标记（US/AC/GOAL/SC/VS + SUBPLAN_REF）
3. 至少在 **1 个核心函数** 与 **1 个关键测试** 附近追加同源追溯标记
4. 无注释语法文件（如 JSON）用同目录 README/说明文件承载追溯，并在 Dashboard 留证据指针

**证据要求**：
- SubPlan 完结时在 `TRACEABILITY:` 槽位写入：
  - 至少 1 个文件头标记路径
  - 至少 1 个函数/测试标记路径
  - Evidence（commit hash 或 Evidence ID）

### § 2.3 每次只做一件事（推荐节奏）
- 以 SubPlan 为单位推进；SubPlan 内按 Round PDCA 执行
- 每个 Round 结束都要写 Evidence，并刷新 Dashboard `Progress Snapshot`
- 每个 SubPlan 结束必须执行 SubPlan 自带的完结协议（见 § 2.3）

### § 2.4 Round 执行（Round PDCA）
对当前 SubPlan 的当前 Round：
1. **Plan**：只读 SubPlan 中该 Round 的 `目标/产出/质量门禁/缓冲`
2. **Do**：实现代码/测试/配置（保持最小可验证增量）
3. **Check**：运行本 Round 对应的关键测试/门禁（记录 PASS/FAIL 与关键指标）
4. **Act**：固化证据（Git 或 Evidence ID），并更新 Dashboard `Progress Snapshot`：
   - `Latest Round`、`Evidence`、`Next`

### § 2.5 SubPlan 完结协议（强制）
当 SubPlan 的最后一个 Round 达成 Exit Criteria 后：
- **必须**执行该 SubPlan 文件末尾的 `## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL`
- 该协议要求（按顺序）：
  1) 主动更新 Dashboard（Progress Snapshot）
  2) 确保合适的测试通过率并留证据
  3) 若为 slice SubPlan：完成 Traceability 标记并在 `TRACEABILITY:` 槽位留证据
  3) 固化证据（Git commit/PR；无 Git 则 Evidence ID + 证据指针）
  4) 进入下一个 SubPlan 前做“最小化 HITL”（只推荐 1 个 Next）

## § 3. 阻塞与恢复（尽量不中断用户）

### § 3.1 阻塞判定
当满足任一条件时，标记 `Status: blocked` 并停止推进：
- 缺少关键输入且无法安全默认（会影响 Acceptance/门禁/范围）
- 需要用户授权型动作（覆盖/归档/回滚/删除/外部系统操作）
- 多解且影响面大（会影响多个 SubPlan 或追溯口径）

### § 3.2 阻塞时怎么写（固定写法）
在 Dashboard `Progress Snapshot` 追加 1 条阻塞记录：
- `Blocker: <what + why>`
- `Evidence: <commit/PR/EVIDENCE_ID or NONE>`
- `Next: HITL Request — <single question> — <recommended default if approved>`

### § 3.3 恢复策略（Resume）
- 一律从 Dashboard 最新 `Progress Snapshot` 的 `Next` 继续
- 若 `Next` 缺失：回到 MasterPlan，按“最先未完成 SubPlan”推导 Next，并补写到 Dashboard

## § 4. 最小化 HITL 规则（只做必要确认）
- HITL 只用于：
  - 用户授权动作
  - 硬阻塞（无法继续）
  - 多解且影响面大（必须由用户拍板）
- HITL 输出要求：
  - 只问 1 个问题
  - 给 1 个推荐默认
  - 结论必须回写 Dashboard（否则视为未决）

## § 5. 相关文件（执行期只认这些）
- 入口（AI 控制中心）：`SPEC_AI_AGENT_CONTROL.md`
- 执行总控（本文件）：`_sys/agentic_coding/ExecSpec_Execution_Runbook.md`
- ExecSpec 工作包：`_exec_specs/_current/`
  - `master/ExecSpecMasterPlan.md`
  - `master/ExecSpecMasterDashboard.md`
  - `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
  - `_subplans_slices/<slice_id>/exec_evidence.md`
  - `_iteration_control/work_items.md`

## § 6. 迭代归档与 ROLLOVER（ARCHIVE_KEY）

### § 6.1 触发条件（必须同时满足）
- 用户明确提出“进入下一迭代”
- Dashboard 已记录本轮 `FINAL`（或等价完成态）
- `work_items.md` 中本轮所有 `slice_id` 均为 `DONE` 且 Evidence 已写入

### § 6.2 机械步骤（一次性；不做复杂兜底）
1. 计算 `ARCHIVE_KEY`（`YYYYMMDD_HHMM`）：
   - 使用本地时间生成归档键（24小时制），例如 `20260122_1430`（SSOT：`../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
   - 若 `_exec_specs/_archive_<ARCHIVE_KEY>/` 或 `spec/_verification_archive_<ARCHIVE_KEY>/` 已存在 → 立即 HITL（避免同分钟冲突）
   - HITL 推荐动作：等待下一分钟再执行；或人工指定新键（需留痕），并确保 spec/exec 双侧使用同一键
2. 归档 ExecSpec：
   - `_exec_specs/_current/` 整包拷贝到 `_exec_specs/_archive_<ARCHIVE_KEY>/`（不漏文件）
3. 归档 spec：
   - `spec/verification/<slice_id>/` → `spec/_verification_archive_<ARCHIVE_KEY>/<slice_id>/`（清空当前区）
4. 重建 `_exec_specs/_current/` 空壳：
   - `README.md` + `master/` + `_subplans_*` + `_iteration_control/work_items.md` 空模板

### § 6.3 纪律
- `_exec_specs/_archive_<ARCHIVE_KEY>/` 与 `spec/_verification_archive_<ARCHIVE_KEY>/` 只读；需要修改时进入新一轮
- Sync 范围必须排除 `spec/_verification_archive_<ARCHIVE_KEY>/` 与所有 `_` 前缀目录
