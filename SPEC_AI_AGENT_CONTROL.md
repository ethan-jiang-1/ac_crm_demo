# SPEC AI Agent 控制中心

> 📌 **文件属性**: 🔒 只读文件 - 本文件由脚手架生成后保持静态，不应被修改
> 📊 **实时进度**:
> - Session 1/2：查看 [项目进度仪表盘](spec/spec_dashboard.md)
> - ExecSpec 阶段：查看 ExecSpec 工作包 README；若未生成则从 `_sys/ENTRY_BUILD_EXEC_SPECS.md` 进入
> - ExecSpec 质量门禁：`_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`（Post-Compile Gate + Preflight）
> 🧭 **术语约定**: AGENTIC SPEC FORGE（ASF）= 本项目脚手架生成工具与工作流体系；本文后续统一简称 ASF


## ⚠️ 运行环境约束 (CRITICAL)

> **用户须知**: 本文件必须位于项目根目录 (与 `spec/`, `_sys/` 同级)，请勿移动，否则无法正确加载上下文。

**🤖 AI Agent 强制执行协议**:
在处理任何意图前，**必须**优先执行以下自检：
1.  **定位项目根目录**: 
    - 通过 `SPEC_AI_AGENT_CONTROL.md` 文件路径确定项目根目录（该文件所在目录即为项目根目录）
    - 或通过用户打开/引用的文件路径推断项目根目录
    - 或搜索 `SPEC_AI_AGENT_CONTROL.md` 文件，找到后以其所在目录为项目根目录
2.  **检查锚点**: 确认项目根目录下是否存在 `spec/` 和 `_sys/` 目录。
3.  **Git 前置（Session 2+ 强制）**：
    - 在执行任何意图前，必须完成 Git 可用性与初始化自检（worktree 同样可用）
    - 若 `git --version` 不可用：直接提示安装并 `GIT_READY: BLOCKED`
    - 判断以 `git rev-parse --is-inside-work-tree` 为准，不检查 `.git/` 目录
    - 若 Git 未就绪：**必须阻断**并先执行 `_sys/agentic_coding/Engineering_Git_Bootstrap.md`
    - 除非用户显式拒绝并承担风险，否则不得进入任何 Stage/ExecSpec
4.  **失败阻断**: 若任一目录缺失，**禁止执行后续步骤**，并输出错误指导：
    *   🚫 **位置错误**: 明确告知用户 `SPEC_AI_AGENT_CONTROL.md` 文件所在目录下缺少 `spec/` 或 `_sys/` 目录。
    *   💡 **行动指南**: 提示用户"请确认项目根目录结构完整，或切换到正确的项目根目录"。
    *   若疑似不在脚手架输出项目根目录：提示用户切换到正确的项目根目录后再继续。

---

## 🎯 意图识别入口

### 意图路由表（5个意图）

> **识别原则**: 理解用户想做什么，而非机械匹配关键词。下方"常见表达"仅为示例，用户可能用不同措辞表达相同意图。

| 意图 | 用户想做什么 | 常见表达示例 |
|-----|-------------|-------------|
| 📝 **需求推敲** | 明确要做什么、写用户故事、定验收标准 | "需求" "用户故事" "AC" "我要做什么功能" |
| 🏗️ **设计推敲** | 决定怎么做、架构选型、技术方案 | "设计" "架构" "技术选型" "怎么实现" |
| ⚡ **验证推敲** | 规划开发策略、TDD、任务拆分 | "验证" "TDD" "测试策略" "开发顺序" |
| 🧩 **编译 ExecSpec** | 生成可执行规范（ExecSpec）工作包 | "编译执行规范" "生成ExecSpec" |
| 🧪 **落实 ExecSpec** | 按 ExecSpec 生产/补充代码与测试 | "开始编码" "实现功能" "开始TDD" |

---

## 🤖 AI Agent 执行协议（Router-only）

> 本文件只负责“识别意图 → 路由到对应入口文件”，不承载同步/编译/执行细节。

### 通用前置步骤（所有意图共享）
1. **执行环境自检（CRITICAL）**：
   - 先执行文档开头的 [⚠️ 环境验证] 章节
   - 确认项目根目录存在 `spec/` 与 `_sys/`
2. **工程化前置（Git）**：
   - 统一按 `_sys/agentic_coding/Engineering_Git_Bootstrap.md` 执行
   - 完成后在本次回复开头输出 `GIT_READY: OK | BLOCKED`
   - **GIT_READY 口径**（缺一不可）：
     - `git --version` 可执行
     - `git rev-parse --is-inside-work-tree` 返回 true（支持普通仓库与 worktree；不要检查 `.git/` 目录）
     - 项目根目录存在 `.gitignore`
     - 仓库至少 1 个 commit（`git rev-parse --verify HEAD` 成功）
   - 若为 `BLOCKED`：**停止路由**，等待 Git 就绪后再继续
3. **读取项目变量**：`spec/spec_variables.md`（只读）
4. **阶段起点判断（CRITICAL）**：
   - 只读 `spec/spec_dashboard.md`，确认 Stage 1/2/3 状态
   - 若 Stage 1 未 `REFINED/LOCKED`：默认推荐进入“需求推敲”
   - 若用户仍坚持进入 Stage 2/3：必须获得用户显式确认后再继续
5. **状态查询**：若用户问“现在到哪了/下一步是什么”，只读执行
   `_sys/agentic_coding/Spec_Exec_Status_Runbook.md`（不改文件）
6. **质量门禁（ExecSpec）**：若用户询问“编译质量/是否可执行/质量检查”，必须执行
   `_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`（Post-Compile Gate），写回 Dashboard 后再回答。

### 意图路由（只负责转发）
- **意图1：需求推敲** → 读取 `_sys/ENTRY_REFINE_REQUIREMENTS.md` 并严格遵循
- **意图2：设计推敲** → 读取 `_sys/ENTRY_REFINE_DESIGN.md` 并严格遵循
- **意图3：验证推敲** → 读取 `_sys/ENTRY_REFINE_VERIFICATION.md` 并严格遵循
- **意图4：编译 ExecSpec** → 读取 `_sys/ENTRY_BUILD_EXEC_SPECS.md` 并严格遵循；
  默认执行 Build → Inspect 连续闭环，Inspect PASS 后再宣布“编译完成”；
  编译完成后必须触发 `_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`（Post-Compile Gate）
- **意图5：落实 ExecSpec** → 读取 `_exec_specs/_current/README.md` 与
  `_sys/agentic_coding/ExecSpec_Execution_Runbook.md`；若工作包不存在先走意图4；
  Start/Resume 前必须执行 `_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md` `§7`（Preflight）

> **阶段隔离提醒**：意图1/2/3不触碰 ExecSpec 工作包；仅在意图4/5进入 ExecSpec。

### 兜底: 意图不明确

```
无法匹配上述5个意图时：
→ 回复："我可以帮您进行：
  · 需求推敲 - 明确要做什么（Stage 1）
  · 设计推敲 - 决定怎么做（Stage 2）
  · 验证推敲 - 规划开发策略（Stage 3）
  · 编译 ExecSpec - 生成可执行规范
  · 落实 ExecSpec - 按可执行规范落实代码与测试
  您现在想推进哪一项？"
→ 如用户有项目相关问题，正常协助回答
```

### 🆘 用户表达困惑时

> **触发条件**：用户说"不知道干啥"/"从哪开始"/"迷茫"等时，输出以下引导：

```
正常流程：需求 → 设计 → 验证 → 编译 ExecSpec → 落实 ExecSpec

快速定位：
- 刚拿到项目 → 从「需求推敲」开始
- 需求清楚了 → 「设计推敲」
- 设计定了 → 「验证推敲」
- 三阶段完成 → 「编译 ExecSpec」
- ExecSpec 编译好了 → 「落实 ExecSpec」

不确定在哪？问"我现在到哪了"
```

---

## 📁 系统文件说明

- **`spec/`**: 您的工作区，包含三阶段的所有工作文档
- **`_sys/`**: 系统基础设施，包含指导、约束、工艺、工具文件

---

## 📚 进阶参考

需要深入了解项目结构或系统架构时，可查阅：
- 📖 [项目导航文档](SPEC_READ_FIRST.md) - 完整项目说明
- 📂 [工作目录](spec/) - 三阶段工作文档
- ⚙️ [项目变量](spec/spec_variables.md) - 核心变量定义
- 📦 [产物注册表](spec/spec_artifacts_registry.md) - 全量产物索引与追溯


💡 **提示**：日常推敲工作无需访问这些文件，直接表达您的意图即可（见上方🎯章节）

---

*📋 本文档由 `spec/` 脚手架（ASF 输出）自动生成 | 版本: {{SPEC_FRAMEWORK_VERSION}}*
*🔒 约束级别: 请参阅 `spec/spec_variables.md` | 📅 生成时间: {{SPEC_CURRENT_TIMESTAMP}}*
