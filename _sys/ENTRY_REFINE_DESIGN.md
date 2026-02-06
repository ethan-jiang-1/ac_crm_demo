# ENTRY_REFINE_DESIGN - 设计推敲入口

> ⚠️ **AI Agent 行为约束**: 本文件为推敲上下文参考，读取后**等待用户具体指示**，不要主动开始执行哼将/哈将任务
> 📘 **文件性质**: Stage Entry Control Manual（系统入口控制手册；固定在项目 `_sys/` 目录）
> 📍 **文件角色**: ENTRY 桥梁文件，由 `SPEC_AI_AGENT_CONTROL.md` 调用，或独立使用，连接用户意图与深层资源
> **阶段边界**: 架构/设计推敲阶段，聚焦决策与协作策略，**禁止**实现代码与底层调优
> **阶段驻留**: 进入本阶段后，默认只推进本阶段文档推敲；除非用户明确要求切换，否则**禁止**跳到下一阶段或进入编码/实现环节
> **禁止越界**: 不安装依赖/不运行服务/不部署/不打包；不执行任何“生产型动作”，仅处理 `spec/` 下权威文档与登记类元数据
> **临时输出纪律**: 默认不落盘；如必须落盘：临时草稿仅写 `{项目根目录}/_temp/_*.md`，报告仅写 `{项目根目录}/_reports/_*.md`；文件名必须 `_` 前缀；禁止在 `spec/` 目录树下创建任何临时文件/目录（含 `spec/**/_scratch/`）。

> **协作模式**: 哼将提炼设计视角，哈将守护质量门禁，遵循 ACA 宪章与 Level Charter
> **深层资源**: `_sys/spec_stage_crafting/CRAFT_L1_DESIGN.md` · `_sys/spec_stage_constraints/CONSTRAINT_L1_DESIGN.md`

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
- 只读 `spec/spec_dashboard.md`，确认 Stage 1 已 `REFINED/LOCKED` 且 Stage 2 状态清晰
- 若 Stage 1 未 `REFINED/LOCKED`，必须提示风险并征求用户明确确认后再继续
- 若 Stage 2 已 `REFINED/LOCKED`，必须向用户确认是否继续推敲或重开本阶段

### 结束握手
- 仅在用户确认完成后，将 Stage 2 状态更新为 `REFINED`（非 `LOCKED`）并写入时间戳
- 如 Git 可用，建议在用户同意下进行一次小提交；如无 Git，在 Dashboard 记录证据摘要/变更范围

---

## Stage Checklist (短清单)
> 细节与方法只读 SSOT：`_sys/spec_stage_crafting/CRAFT_L1_DESIGN.md` / `_sys/spec_stage_constraints/CONSTRAINT_L1_DESIGN.md`

- 只在 `spec/design/` 推敲设计决策与协作策略；不写代码、不做环境操作、不做性能调优
- 临时落盘：默认不落盘；如必须落盘只允许 `{项目根目录}/_temp/_*.md`（草稿）或 `{项目根目录}/_reports/_*.md`（报告）；文件名必须 `_` 前缀；不得登记 registry；不得作为后续必读输入
- 明确本 Stage 的产物集合与宿主文件位置（以 Level Authority 为准）：VS/SD/DM/CONTRACT/(UID)…
- 生产顺序护栏：先产出 Design 输入制品（SD/DM/…），VS 作为“汇总入口”最后产出与校验（避免循环引用）
- 入口细节 SSOT：VS 的 `entry_points` 字段是唯一权威；需求阶段的 `SPEC_PRJ_ENTRYPOINTS` 只作粗粒度标签输入
- 设计阶段不引入 Verification 的追溯字段（例如 `source_vs` 口径不在本 Stage 写入）
- 追溯与登记：同步 registry/dashboard 的增量更新，确保所有 Artifact ID 可追踪
- 阅读 `CONSTRAINT_L1_DESIGN.md` 执行哈将验收；不通过则 PDCA 真循环
- 阅读 `CRAFT_CORE_PRINCIPLES.md` 的“工作目录读取原则”（UPIR: Underscore-Prefixed Ignore Rule）：跳过 `_` 前缀内容，优先读高信噪比制品

## CRAFT XML 导航协议（仅定位，不解析）
- 本协议是导航（navigation），不是解析（parsing）：只定位 `<craft-...>` 块并阅读，不遍历子标签树
- 打开 `_sys/spec_stage_crafting/CRAFT_L1_DESIGN.md`
- 只读与你当前 Level 匹配的 4 个块（req1-req4）；Level 后缀：L1→`-l1`，L2→`-l2`，L3→`-l3`
- DESIGN 的 tag 族名：`<craft-design-reqN-lX>`（N=1..4）
- 在块内优先定位 `<stage-verbatim-directive>` 并逐字遵循（不得改写）
- 推敲时禁止编辑 `_sys/spec_stage_crafting/*` 与 `_sys/spec_stage_constraints/*`（只读）

---

## 哈将质量门禁（执行顺序）
1. 查阅 `_sys/spec_stage_constraints/CONSTRAINT_L1_DESIGN.md` 的检查点  
2. 验收报告格式：对象 → 判定(✅/❌) → 证据 → 通过率 → 结论  
3. 通过率不足 0.95 → 触发真循环；三轮失败升级 Human-in-the-loop  
4. 将所有设计决策与约束关联记录进 `spec/design/`，确保追溯完整

---

## 数据流与追溯

> 📖 **读取原则**: 遵循 `_sys/spec_stage_crafting/CRAFT_CORE_PRINCIPLES.md` "工作目录读取原则" — 从 `spec/` 目录读取时，跳过 `_` 前缀的文件/目录（原始文件，信噪比低；UPIR）

- **输入**: `spec/requirements/` + `spec/design/` 目录下的内容（跳过 `_` 前缀的文件/目录）+ 已恢复的系统变量（`SPEC_PRJ_*`）+ 需求阶段主宿主文档（Requirements Artifact Host File）顶部 banner（入口类型（SPEC_PRJ_ENTRYPOINTS））
- **产出**: `spec/design/`
- **Artifact Host File 命名提醒**: 新建或扩展制品宿主文件时，完全遵循 `_sys/agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.8 的命名映射规则
- **配套登记**:
  - ✅ **更新进度**: 更新 `spec/spec_dashboard.md`（按 Dashboard 更新约定增量更新本阶段区块 + 时间戳）
    - **更新约定**: 显式加载并载入 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md`（关注 Section 3 + Section 5）
  - ✅ **记录决策**: L3 项目需在 SD 的 `### Key Decisions / Trade-offs`（或等价章节）记录关键架构决策
  - ✅ **登记Artifact**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段所有 Artifact ID + 最大序号 + 时间戳）
    - **更新约定**: 显式加载并载入 `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md`（关注 Section 3 + Section 5）
    - **💡 CONTRACT生产提示**: CONTRACT artifact在DESIGN阶段定义（L1/L2/L3通用），需要在本阶段创建和登记
- **入口类型（Entry Points）**: 读取需求阶段主宿主文档（Requirements Artifact Host File）顶部 banner 的入口类型（SPEC_PRJ_ENTRYPOINTS）作为输入；入口细节以 VS artifact 的 `entry_points` 字段为唯一权威来源（SSOT），在本阶段创建/补齐/维护（若尚无 VS，先创建最小 VS 骨架）
- **⚠️ 推敲场景专属 - 项目类型变更检查**:
  - **触发条件**: 设计推敲过程中，若发现入口类型判定不准确（例如：需求阶段判定为 `API`，设计时发现需要 `WEB_APP`，则应调整为 `MIXED`）
  - **变更动作**:
    1. 重新判定入口类型标签（`WEB_APP`/`API`/`JOB`/`CLI`/`LIB`/`MIXED`/`TBD`）
    2. 更新需求阶段主宿主文档（Requirements Artifact Host File）顶部 banner 的入口类型（SPEC_PRJ_ENTRYPOINTS）标签格式
    3. 同步更新对应 VS artifact 的 `entry_points` 字段记录方式（L1/L2/L3一致：入口细节写在 VS.entry_points；如确实无入口可写 `entry_points: []` 并注释说明）
    4. 如用户明确要求维护变量/登记，先征求确认（Human-in-the-loop），再按 `spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` / `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` 的更新约定同步
  - **无变更**: 若项目类型判定准确，按现有标签继续入口设计
  - **脚手架生产场景**: 直接使用需求阶段生成的标签，无需执行变更检查流程

---

## 🎯 推荐推敲路径

> **AI Agent 引导协议**: 当用户表达推敲意图但未明确具体任务时，主动呈现以下3项推荐，帮助用户建立清晰起点。

### [1] 质量保障
确保本阶段文档满足CONSTRAINT验收标准。参考：`_sys/spec_stage_constraints/CONSTRAINT_L1_DESIGN.md`

### [2] 核心聚焦
本阶段最关键制品：界面设计(UID) 或 垂直切片设计(VS)，取决于项目是否有视觉UI

### [3] 其他推敲
补充非关键制品（如 SD/DM/CONTRACT 等），或输入 `///help` 查看完整SKILL工具箱

---

## 🔧 SKILL 能力挂载（后台协议）

**上下文**:
- SKILL 路由阶段(Skill_Routing_Stage): DESIGN
- 工作目录: `{项目根目录}/spec/design/`
- 索引入口: `_sys/spec_stage_skill/_INDEX_STAGE_2.md`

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
