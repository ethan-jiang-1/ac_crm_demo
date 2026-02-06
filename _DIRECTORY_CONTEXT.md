# 目录上下文定位说明

> 📌 **主要目的（ASF 的一部分，给 AI Coding Agent 用）**：在两种运行场景下，**准确找到 ASF 的 5 个工具目录放在哪**（工具同名，但落点不同）。
> - 工具目录集合：`agentic_coding/`、`agentic_spec/`、`spec_stage_constraints/`、`spec_stage_crafting/`、`spec_stage_skill/`
> - **Session 1（ASF 源码仓库 / 生成器环境）**：工具目录位于 `AGENTIC_SPEC_FORGE/{目录名}/`
> - **Session 2/3/4（生成后的脚手架项目）**：工具目录位于 `{SPEC_PRJ_ROOT_DIR}/_sys/{目录名}/`（项目根同级应存在 `spec/` 与 `_sys/`）
> - **交付方式**：本文件会随 ASF 脚手架复制到用户项目根目录（`{SPEC_PRJ_ROOT_DIR}/_DIRECTORY_CONTEXT.md`）
> - 次要目的：在已找到工具目录根后，可靠解析 MD 中的相对路径引用（如 `../agentic_spec/...`）
> ⚠️ **优先级**：优先以 `_DIRECTORY_CONTEXT.md` 所在目录做候选根；仅在找不到/不一致时才全局搜索锚点文件。

## 🎯 核心问题

MD 文件中有相对路径引用（如 `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md`），需要先稳定定位“系统目录根”（System Root），才能正确解析下列 5 个系统子目录的位置：

```
agentic_coding/
agentic_spec/
spec_stage_constraints/
spec_stage_crafting/
spec_stage_skill/
```

**运行位置差异**：
- **ASF 源码仓库（生成器工程）**（开发/维护 AGENTIC SPEC FORGE（ASF）本身）：系统子目录位于 `AGENTIC_SPEC_FORGE/{目录名}/`
- **生成的项目脚手架**（使用 ASF 生成的项目）：系统子目录位于 `{SPEC_PRJ_ROOT_DIR}/_sys/{目录名}/`

**何时使用**：AI Agent读取MD文件遇到相对路径引用时（如 `../agentic_spec/...`），先执行本文件的锚定协议确定当前场景，然后正确解析路径。

## 🔍 锚定和搜索协议

**优先锚定文件**: `_DIRECTORY_CONTEXT.md`（本文件；以其所在目录为候选根）
**二级验证锚点**: `SPEC_ACA_CORE_PRINCIPLES.md`（验证特征：内容包含 "Constitutional Axioms"）

### 搜索指令
```text
优先: 搜索文件名 _DIRECTORY_CONTEXT.md，并使用“最近祖先目录”作为候选根
验证A（脚手架项目根）: 候选根同时存在 spec/ 与 _sys/
验证B（ASF 源码根）: 候选根存在 AGENTIC_SPEC_FORGE/agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md
兜底: 再搜索 SPEC_ACA_CORE_PRINCIPLES.md（或 "Constitutional Axioms"）并用其路径判断场景
```

## 🗂️ 目录结构（双场景）

### ASF 源码目录（AGENTIC SPEC FORGE（ASF）源码）

```
AGENTIC_SPEC_FORGE/  ← ASF 源码根目录
├── agentic_coding/
├── agentic_spec/
│   └── SPEC_ACA_CORE_PRINCIPLES.md  🔍
├── spec_stage_constraints/
├── spec_stage_crafting/
└── spec_stage_skill/
```

### 生成的项目脚手架（用户项目）

```
{SPEC_PRJ_ROOT_DIR}/  ← 用户项目根目录
├── spec/             🎯 锚定标识1
└── _sys/             🎯 锚定标识2
    ├── agentic_coding/
    ├── agentic_spec/
    │   └── SPEC_ACA_CORE_PRINCIPLES.md  🔍
    ├── spec_stage_constraints/
    ├── spec_stage_crafting/
    └── spec_stage_skill/
```

## 🧭 锚定协议

### 协议A：ASF 源码目录（开发 ASF 本身）
**识别特征**：当前在 `AGENTIC_SPEC_FORGE/` 目录或子目录中

**执行步骤**：
1. 搜索 `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md`
2. 验证内容包含 "Constitutional Axioms"
3. 向上一级目录 = `AGENTIC_SPEC_FORGE/`

### 协议B：生成的项目脚手架（使用项目 `_sys/`）
**识别特征**：当前在用户项目目录中，同时存在 `spec/` 和 `_sys/` 目录

**执行步骤**：
1. 优先定位 `_DIRECTORY_CONTEXT.md`，以其所在目录作为 `{SPEC_PRJ_ROOT_DIR}` 候选根
2. 确认候选根下 `spec/` 与 `_sys/` 同时存在（缺任一则不是脚手架项目根）
3. 验证 `_sys/agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` 存在且包含 "Constitutional Axioms"
4. 当前目录 = `{SPEC_PRJ_ROOT_DIR}/`（项目根目录）

> 例外提醒：若只存在 `spec/` 但不存在 `_sys/`，这是“spec-only 工作包”，不支持 Session 3/4 工具链；需回到完整脚手架根目录。

## 🧭 路径引用规则

**兄弟目录使用相对路径**:
```markdown
✅ ../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md
❌ AGENTIC_SPEC_FORGE/agentic_spec/... (场景切换失效)
```

**为什么**: ASF 源码目录 + 生成的项目脚手架 两种位置通用

## ⚠️ 文件找不到时的恢复流程

当 AI Agent 尝试读取文件失败（如 `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` 报错）：

1. **优先搜索根锚点**：搜索 `_DIRECTORY_CONTEXT.md` 并以其所在目录为候选根
2. **验证候选根**：
   - 若候选根同时存在 `spec/` 与 `_sys/` → 按协议B定位项目根
   - 若候选根为 `AGENTIC_SPEC_FORGE/` 或其子目录 → 按协议A定位系统根
3. **兜底搜索宪法锚点**：全局搜索 `SPEC_ACA_CORE_PRINCIPLES.md`（或 "Constitutional Axioms"）
4. **确定当前场景**：
   - 文件在 `AGENTIC_SPEC_FORGE/agentic_spec/` → 生产场景（协议A）
   - 文件在 `{某路径}/_sys/agentic_spec/` → 项目脚手架（协议B）
5. **重新构建路径**：使用相对路径重新引用目标文件
