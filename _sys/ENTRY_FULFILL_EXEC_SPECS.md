# ENTRY_FULFILL_EXEC_SPECS - ExecSpec 落实入口

> 📍 **文件角色**: ENTRY 桥梁文件，由 `SPEC_AI_AGENT_CONTROL.md` 调用，或独立使用，连接用户意图与执行协议
> 🎯 **定位**: ExecSpec 工作包（`_exec_specs/_current/`）→ 代码与测试执行（Session 4）
> 📋 **项目**: intelligent_crm_mgmt

---

## 🤖 AI Agent 执行协议

> 1. **定位项目根目录**: 查找 `_DIRECTORY_CONTEXT.md` 文件(执行场景)，按其锚定协议确定项目根目录（应同时存在 `spec/` 和 `_sys/` 目录）
> 2. **读取项目变量**: 从 `{项目根目录}/spec/spec_variables.md` 读取项目变量（路径锚点等；忽略 L1/L2/L3 等级标签）
> 3. **ExecSpec 就绪检查**: `_exec_specs/_current/README.md` 必须存在；若不存在，立即引导到 `_sys/ENTRY_BUILD_EXEC_SPECS.md`
> 4. **失败处理**: 若文件不存在或变量缺失，立即告知用户介入修复，不要继续执行

---

## 🔒 Git 前置（Session 2+ 强制门禁）

**必须满足（缺一不可）**：
- `git` 命令可用（`git --version` 可执行）
- `git rev-parse --is-inside-work-tree` 返回 true（支持普通仓库与 worktree；不要检查 `.git/` 目录）
- 项目根目录存在 `.gitignore`
- 仓库至少 1 个 commit（`git rev-parse --verify HEAD` 成功）

**不满足 → 立即停止并执行**：`_sys/agentic_coding/Engineering_Git_Bootstrap.md`  
> 说明：即使 `SPEC_AI_AGENT_CONTROL.md` 未提示，本入口也必须独立执行该门禁。

---

## ✅ ExecSpec 就绪与 Preflight（强制）

- **Start/Resume 前必须执行**：`_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md` 中的 `§7 Preflight`
- **Preflight FAIL** → 停止执行，先回 Session 3 修复或补齐缺口
- **执行前推荐（Fail-Closed）**：`///execspec-execution-readiness-audit`

---

## 🚀 一键启动（用户只需1步）

**在AI Coding工具中打开本文件，然后发送：**

```
请读取并执行：_sys/agentic_coding/ExecSpec_Execution_Runbook.md
```

**AI会自动完成**：
- ✅ 加载 ExecSpec 执行总控（Runbook）
- ✅ 执行 Preflight（Inspect §7）
- ✅ 读取 ExecSpec Dashboard，定位 Start/Resume
- ✅ 进入 SubPlan/Round 执行循环并持续更新 `Progress Snapshot`
- ✅ 持续监听 `///` SKILL 命令

**执行期工作目录**：
```
{项目根目录}/
├── _exec_specs/_current/    ← ExecSpec 工作包（执行 SSOT）
└── <codebase>               ← 代码与测试实际落地处
```

---

## 📖 相关文档参考

- **脚手架导航**: `SPEC_READ_FIRST.md`
- **ExecSpec 入口**: `_exec_specs/_current/README.md`

---

*📋 本文档由 AGENTIC SPEC FORGE（ASF）自动生成*
*📅 生成时间: 2026-02-09 00:23:03*
