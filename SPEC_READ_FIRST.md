# intelligent_crm_mgmt 项目导航（从这里开始）

## 项目基本信息

| 项目信息 | 值 |
|---------|-----|
| **项目名称** | intelligent_crm_mgmt |
| **规格级别** | L1-STREAMLINED |
| **协作模式** | C2-PARTICIPATE |
| **框架版本** | v0.9.7 |
| **生成时间** | 2026-02-09 00:23:03 |

## 项目描述
面向软件集成商的 B2B CRM 系统，支持全国分布式销售团队管理，涵盖多品类软件产品目录、复杂收费模型管理；集成 AI 能力实现销售辅助决策、客户风险管控、应收应付账款追踪、业务预测分析等企业级功能

---

## **重要须知（请先看）**

本文件（`SPEC_READ_FIRST.md`）是你打开这个项目后应该看的**第一个文件**。

- **必须位于根目录**：文档里的链接都按项目根目录定位（如 `./spec/`, `./_sys/`）。
- **请勿移动**：移动到子目录会导致链接失效、AI 上下文加载错误。

## **两个入口文件（很重要）**

本脚手架会生成两个"入口文件"，面向不同使用方式：

- `SPEC_READ_FIRST.md`：给人看的"导航页"（你正在读的这个）。
- `SPEC_AI_AGENT_CONTROL.md`：给 AI/Agent 用的"控制面板"（强烈建议用它来驱动 AI 协作）。

> 📌 只记住一句就够：**跟 AI 协作就打开 `SPEC_AI_AGENT_CONTROL.md`；自己阅读就看 `SPEC_READ_FIRST.md`。**

**`SPEC_AI_AGENT_CONTROL.md` 的意义**：
- 它告诉 AI：项目根目录在哪里、当前有哪些可做的事情、每种意图该加载哪些材料。
- 它能把你的自然语言意图（例如"我要推敲需求"）可靠地路由到正确入口，避免 AI 自由发挥跑偏。
- 它是"AI 使用说明书"，通常**只读**：你只需要打开它，让 AI 按它的协议执行。

## **可移交性（重要）**

`spec/` 目录是一个**可单独交付/移交**的工作包：就算对方不使用 `_sys/` 里的工具与规则，也可以只凭
`spec/` 阅读与推敲。

- **依赖边界**：对方只能假定 `spec/` 存在；不要要求对方加载 `_sys/`。
- **建议阅读顺序**：`spec/spec_variables.md`（项目背景）→ `spec/spec_artifacts_registry.md`（文档索引）→
  `spec/spec_dashboard.md`（进度与状态，仅 Stage 1/2/3）。
- **交付建议**：对外移交时，直接打包/拷贝 `spec/` 目录即可。

## 快速开始（三种方式）

### 方式A：让 AI 带你走（推荐）

打开 `SPEC_AI_AGENT_CONTROL.md`，然后直接对 AI 说"你想做什么"即可（它会自动加载该读的文件）。  
你不需要读懂 `SPEC_AI_AGENT_CONTROL.md` 的细节，它更像是给 AI 的"操作说明"。

| 意图 | 说什么 | AI 会做什么 |
|-----|-------|------------|
| 需求推敲 | "我要推敲需求" | 加载阶段 1 指导，引导你完善 User Story 和验收标准 |
| 设计推敲 | "我要推敲设计" | 加载阶段 2 指导，引导你做架构和系统设计 |
| 验证推敲 | "我要推敲验证" | 加载阶段 3 指导，引导你做测试策略（TDD）和开发规划 |
| 编译 ExecSpec | "编译 ExecSpec" | 引导你打开 `_sys/ENTRY_BUILD_EXEC_SPECS.md` 生成 ExecSpec 工作包 |
| 落实 ExecSpec | "落实 ExecSpec" | 引导你打开 `_sys/ENTRY_FULFILL_EXEC_SPECS.md` 执行 ExecSpec（前置：已生成 ExecSpec） |

> 如果你不确定"现在到哪一步了 / 接下来做什么"，也可以直接问 AI：  
> "现在处于哪个状态？下一步是什么？"（它会读取 dashboard 给出结论）

### 方式B：只把 `spec/` 交给别人（交接/外包/第三方 AI）

当你把 `spec/` 单独移交给其他工具或其他团队时，对方建议按以下顺序进入上下文：

1. **项目背景**: `spec/spec_variables.md`
2. **文档索引**: `spec/spec_artifacts_registry.md`
3. **进度与状态**: `spec/spec_dashboard.md`（Stage 1/2/3）
4. **进入三阶段内容**:
   - `spec/requirements/`（需求）
   - `spec/design/`（设计）
   - `spec/verification/`（验证）

### 方式C：手动阅读和推敲（偏工程师）

1. **查看项目进度**: `spec/spec_dashboard.md`（Stage 1/2/3）
2. **决策追溯**: L3 项目在 DESIGN 阶段的 SD 中维护"关键决策/Trade-offs"（可审计、可检索）
3. **开始推敲**: 打开 `_sys/ENTRY_REFINE_*` 对应阶段的文件（若你只拿到 `spec/`，则跳过本条）

---

## 工作流程（先推敲，再选择是否进入 ExecSpec）

```
需求推敲 →  设计推敲 →  验证推敲
 阶段 1    阶段 2    阶段 3

（可选）编译 ExecSpec（把文档"编译"为可执行任务清单）→（可选）落实 ExecSpec（把任务清单落实为代码与测试）
编译入口：`_sys/ENTRY_BUILD_EXEC_SPECS.md`（生成后会出现 ExecSpec 工作包，AI 会告诉你从哪里开始）
落实入口：`_sys/ENTRY_FULFILL_EXEC_SPECS.md`（执行 ExecSpec 与 Round/TDD）
```

---

## 目录结构

```
intelligent_crm_mgmt/
├── SPEC_READ_FIRST.md                # 本文件 - 人类用户入口
├── SPEC_AI_AGENT_CONTROL.md          # AI "控制面板"（建议用它驱动协作）
├── _DIRECTORY_CONTEXT.md         # 目录上下文锚点
├── spec/                         # 用户工作区
│   ├── requirements/             # 阶段 1: 需求文档
│   ├── design/                   # 阶段 2: 设计文档
│   ├── verification/           # 阶段 3: 验证文档
│   ├── _verification_archive_<ARCHIVE_KEY>/  # 只读归档（<ARCHIVE_KEY>=YYYYMMDD_HHMM；对齐迭代）
│   ├── spec_variables.md         # 项目变量
│   ├── spec_dashboard.md         # 进度仪表盘（Stage 1/2/3）
│   └── spec_artifacts_registry.md # 文档索引（Registry）
├── _exec_specs/                   # （后生产）ExecSpec 输出目录：编译 ExecSpec 后生成
│   ├── _current/                   # 当前工作包（编译入口/落实入口见 ENTRY_BUILD_EXEC_SPECS.md / ENTRY_FULFILL_EXEC_SPECS.md）
│   └── _archive_<ARCHIVE_KEY>/            # 只读归档（<ARCHIVE_KEY>=YYYYMMDD_HHMM；整包）
└── _sys/                         # 系统文件（一般不需要手动修改）
    ├── ENTRY_REFINE_REQUIREMENTS.md
    ├── ENTRY_REFINE_DESIGN.md
    ├── ENTRY_REFINE_VERIFICATION.md
    ├── ENTRY_BUILD_EXEC_SPECS.md     # ExecSpec 编译入口（可选）
    └── ENTRY_FULFILL_EXEC_SPECS.md   # ExecSpec 落实入口（可选）
```

---

## 深入了解

- `SPEC_AI_AGENT_CONTROL.md` - AI 该怎么协作、怎么"别跑偏"的控制协议
- `_sys/spec_stage_skill/` - 各阶段的技能工具

---

## 重要提示

- 主要工作区是 `spec/`；`_sys/` 提供 AI 可读的指导与约束（一般不需要你手动改）。
- 如果要编译 ExecSpec，请从 `_sys/ENTRY_BUILD_EXEC_SPECS.md` 开始（避免跳步骤导致上下文缺失）。
- 如果要落实 ExecSpec，请从 `_sys/ENTRY_FULFILL_EXEC_SPECS.md` 开始（执行前会自动做 Preflight）。
- 项目变量与状态信息在 `spec/` 目录下（`spec_variables.md` / `spec_dashboard.md` 等；仅 Stage 1/2/3）。
- 你要写/改的业务内容，通常都在 `spec/` 里；`SPEC_AI_AGENT_CONTROL.md` 用来"指挥 AI"，不是用来写需求正文。
