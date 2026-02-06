# ENTRY_REFINE_VERIFICATION - 验证推敲入口 (TDD 主场)

> ⚠️ **AI Agent 行为约束**: 本文件为推敲上下文参考，读取后**等待用户具体指示**，不要主动开始执行哼将/哈将任务
> 📘 **文件性质**: Stage Entry Control Manual（系统入口控制手册；固定在项目 `_sys/` 目录）
> 📍 **文件角色**: ENTRY 桥梁文件，由 `SPEC_AI_AGENT_CONTROL.md` 调用，或独立使用，连接用户意图与深层资源
> **阶段边界**: Verification 为 Plan-only：只推敲并产出验证策略与测试驱动计划；禁止编写任何项目代码或真实测试
> **覆盖范围**: STRUCT/AICTXT/GOAL/SC；其余只引用 Stage 1/2 产物
> **口径槽位**: AC/DoD → GOAL；Verification Mapping → AICTXT；Evidence → SC；Gate → STRUCT
> **阶段驻留**: 进入本阶段后，默认只推进本阶段文档推敲；除非用户明确要求切换，否则**禁止**进入编码/实现环节
> **禁止越界**: 不安装依赖/不运行服务/不部署/不打包；不执行任何“生产型动作”，仅处理 `spec/` 下权威文档与登记类元数据
> **临时输出纪律**: 默认不落盘；如必须落盘：临时草稿仅写 `{项目根目录}/_temp/_*.md`，报告仅写 `{项目根目录}/_reports/_*.md`；文件名必须 `_` 前缀；禁止在 `spec/` 目录树下创建任何临时文件/目录（含 `spec/**/_scratch/`）。

> **协作模式**: 哼将提供TDD视角策略，哈将执行质量门禁，严格遵循 Level Charter
> **深层资源**: `_sys/spec_stage_crafting/CRAFT_L1_VERIFICATION.md` · `_sys/spec_stage_constraints/CONSTRAINT_L1_VERIFICATION.md`

---

## 使用须知
- 先快速浏览本指南，锁定文档结构与质量门禁，再展开具体推敲  
- 任何详尽条文一律回看 CRAFT/CONSTRAINT 原文；本指南只保存高密度摘要  

## 🔒 Git 前置（Session 2+ 强制门禁）

**必须满足（缺一不可）**：
- `git` 命令可用（`git --version` 可执行）
- `git rev-parse --is-inside-work-tree` 返回 true（支持普通仓库与 worktree；不要检查 `.git/` 目录）
- 项目根目录存在 `.gitignore`
- 仓库至少 1 个 commit（`git rev-parse --verify HEAD` 成功）

**不满足 → 立即停止并执行**：`_sys/agentic_coding/Engineering_Git_Bootstrap.md`  
> 说明：即使 `SPEC_AI_AGENT_CONTROL.md` 未提示，本入口也必须独立执行该门禁。


## 推敲上下文恢复指令（声明式）

- **目的**: 在推敲阶段恢复并统一项目上下文变量（等价于从脚手架生成期上下文恢复）。
- **读取源**: 只读 `spec/spec_variables.md`
- **恢复变量**: `SPEC_PRJ_NAME` / `SPEC_PRJ_LEVEL` / `SPEC_USER_COLLABORATION_MODE` / `SPEC_PRJ_DESC`
- **注入目标**: 本会话上下文（System Variables / System Context）

- **核心概念必须先读**: `_sys/spec_stage_constraints/CONSTRAINT_CORE_CONCEPTS.md`

---

## 阶段开始/结束握手（必读）

### 开始握手
- 只读 `spec/spec_dashboard.md`，确认 Stage 1/2 已 `REFINED/LOCKED` 且 Stage 3 状态清晰
- 若 Stage 1/2 未 `REFINED/LOCKED`，必须提示风险并征求用户明确确认后再继续
- 若 Stage 3 已 `REFINED/LOCKED`，必须向用户确认是否继续推敲或重开本阶段

### 结束握手
- 仅在用户确认完成后，将 Stage 3 状态更新为 `REFINED`（非 `LOCKED`）并写入时间戳
- 如 Git 可用，建议在用户同意下进行一次小提交；如无 Git，在 Dashboard 记录证据摘要/变更范围

---

## Stage Checklist (短清单)
> 细节与方法只读 SSOT：`_sys/spec_stage_crafting/CRAFT_L1_VERIFICATION.md` / `_sys/spec_stage_constraints/CONSTRAINT_L1_VERIFICATION.md`

- 只在 `spec/verification/` 生成验证策略与测试驱动计划；禁止写任何项目代码或真实测试
- 临时落盘：默认不落盘；如必须落盘只允许 `{项目根目录}/_temp/_*.md`（草稿）或 `{项目根目录}/_reports/_*.md`（报告）；文件名必须 `_` 前缀；不得登记 registry；不得作为后续必读输入
- 明确本 Stage 的推敲对象与宿主形态：GOAL/SC 默认按 VS 切片组织为 slice_dir（`spec/verification/[slice_id]/`），与 VS 切法一致；固定文件名为 `goal.md` + `sc.md`（1 dir ↔ 1 GOAL+SC）
- 命名与可读性：每个 `spec/verification/[slice_id]/sc.md` 的 H2 标题必须写全称 `Scenario Collection`（例如：`## Scenario Collection - <name>`），避免误读
- GOAL→SC 配对 SSOT：每个 `spec/verification/[slice_id]/goal.md` 的 Front Matter 必须包含 `sc_ref: SC-<SN>-<NNN>`，并且同一 slice_dir 内必须存在对应的 `sc.md`（SC 不反向引用 GOAL）
- SC（Scenario Collection）最小结构门禁：必须包含 `## Scenarios`，至少 1 个 `### Scenario:`，且每个 Scenario 至少具备 Given/When/Then；场景充分性以 US/AC 驱动，建议用 `## Coverage (AC/DoD → Scenario)` 表做可审计映射
- 追溯口径：GOAL/SC 的 Front Matter **必须**填写 `primary_us` + `source_us`；GOAL 还必须填写 `sc_ref`；`source_vs` 仅可选用于横向校验（STRUCT/AICTXT 默认不使用 `source_*`，需要关联时用正文引用/文件组织）
- GOAL 正文必须包含 `## Source US Snapshot`（verbatim; non-SSOT），覆盖本 VS slice 的全部 US 原文（来自 Requirements 宿主）
- 合约关系：读取 Stage 2 的 CONTRACT/VS 作为输入；Stage 3 仅引用与验证，不新建 CONTRACT
- TDD 主场：目标/手段/验收优先（Goal/Strategy/Acceptance），过程只写必要的推荐与门禁
- 追溯与登记：同步 registry/dashboard 的增量更新，确保所有 Artifact ID 可追踪
- 阅读 `CONSTRAINT_L1_VERIFICATION.md` 执行哈将验收；不通过则 PDCA 真循环
- 阅读 `CRAFT_CORE_PRINCIPLES.md` 的“工作目录读取原则”（UPIR: Underscore-Prefixed Ignore Rule）：跳过 `_` 前缀内容，优先读高信噪比制品

## CRAFT XML 导航协议（仅定位，不解析）
- 本协议是导航（navigation），不是解析（parsing）：只定位 `<craft-...>` 块并阅读，不遍历子标签树
- 打开 `_sys/spec_stage_crafting/CRAFT_L1_VERIFICATION.md`
- 只读与你当前 Level 匹配的 4 个块（req1-req4）；Level 后缀：L1→`-l1`，L2→`-l2`，L3→`-l3`
- VERIFICATION 的 tag 族名：`<craft-verification-reqN-lX>`（N=1..4）
- 在块内优先定位 `<stage-verbatim-directive>` 并逐字遵循（不得改写）
- 推敲时禁止编辑 `_sys/spec_stage_crafting/*` 与 `_sys/spec_stage_constraints/*`（只读）

---

## 哈将质量门禁（执行顺序）
1. 依据 `_sys/spec_stage_constraints/CONSTRAINT_L1_VERIFICATION.md` 完成分组验收（含TDD专属检查）  
2. 验收报告必须包含测试责任、质量门禁、回滚策略等证据  
3. 通过率低于 0.95 → 触发真循环；三轮失败升级 Human-in-the-loop  
4. 禁止在此阶段生成真实代码；如遇需求缺失先回到 Stage 1/2

---

## 数据流与追溯

> 📖 **读取原则**: 遵循 `_sys/spec_stage_crafting/CRAFT_CORE_PRINCIPLES.md` "工作目录读取原则" — 从 `spec/` 目录读取时，跳过 `_` 前缀的文件/目录（原始文件，信噪比低；UPIR）

- **输入**: `spec/requirements/` + `spec/design/` + `spec/verification/` 目录下的内容（跳过 `_` 前缀的文件/目录）+ 已恢复的系统变量（`SPEC_PRJ_*`）+ 设计阶段产出的 VS artifacts（尤其 `entry_points` / `value_path`）
- **产出**: `spec/verification/` 
- **Artifact Host File 命名提醒**: 新建或扩展制品宿主文件时，完全遵循 `_sys/agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.8 的命名映射规则
- **配套登记**:
  - ✅ **更新进度**: 更新 `spec/spec_dashboard.md`（按 Dashboard 更新约定增量更新本阶段区块 + 时间戳）
    - **更新约定**: 显式加载并载入 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md`（关注 Section 3 + Section 5）
  - ✅ **记录决策**: L3 项目需在 DESIGN 阶段 SD 的 `### Key Decisions / Trade-offs`（或等价章节）记录关键架构决策
  - ✅ **登记Artifact**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段所有 Artifact ID + 最大序号 + 时间戳）
    - **更新约定**: 显式加载并载入 `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md`（关注 Section 3 + Section 5）
    - **💡 CONTRACT消费提示**: CONTRACT artifact在Stage 2定义（L1/L2/L3通用），Stage 3仅引用和验证，不新建CONTRACT artifacts

---

## 🎯 推荐推敲路径

> **AI Agent 引导协议**: 当用户表达推敲意图但未明确具体任务时，主动呈现以下3项推荐，帮助用户建立清晰起点。

### [1] 质量保障
确保本阶段文档满足CONSTRAINT验收标准（特别关注测试覆盖与70/20/10金字塔）。参考：`_sys/spec_stage_constraints/CONSTRAINT_L1_VERIFICATION.md`

### [2] 核心聚焦
本阶段最关键制品：Scenario Collection（SC；`spec/verification/[slice_id]/sc.md`）+ GOAL（`spec/verification/[slice_id]/goal.md`）按同一 slice_dir 配对

### [3] 其他推敲
补充非关键制品（如STRUCT、AICTXT、GOAL等），或输入 `///help` 查看完整SKILL工具箱

---

## 🔧 SKILL 能力挂载（后台协议）

**上下文**:
- SKILL 路由阶段(Skill_Routing_Stage): VERIFICATION
- 工作目录: `{项目根目录}/spec/verification/`
- 索引入口: `_sys/spec_stage_skill/_INDEX_STAGE_3.md`

**执行协议**:
1. 默认不读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`（避免上下文干扰）
2. 当用户第一次输入以 `///` 开头的命令时：
   - 读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`（一次即可）
   - 调用 `ASL_CONTEXT_DETECTOR` 准备上下文
   - 按加载器协议执行该条 `///` 命令（AUTO_SKILL_LOADER）

**⭐ 持续监听模式**:
> 读取本文件后，AI Agent 必须在整个推敲期间持续监听：
> - 在处理每个用户输入时，**首先检查**是否以 `///` 开头
> - 如检测到 `///` 且尚未加载加载器：先读取 `_sys/spec_stage_skill/_AUTO_SKILL_LOADER.md`，再调用 `ASL_CONTEXT_DETECTOR`，最后执行该条命令
> - 如检测到 `///` 且加载器已加载：直接按加载器协议执行
> - SKILL 处理完成后，再继续当前推敲任务

**⚠️ 执行要求**: SKILL 监听为后台机制，自动生效；默认持续启用（除非用户明确要求停用）。是否推进当前任务，遵循本文件的流程规则（入口类不主动推进、流程类继续推进）。
