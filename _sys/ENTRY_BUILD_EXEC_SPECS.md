# ENTRY_BUILD_EXEC_SPECS - ExecSpec 编译入口

> 📍 **文件角色**: ENTRY 桥梁文件，由 `SPEC_AI_AGENT_CONTROL.md` 调用，或独立使用，连接用户意图与代码生成资源
> 🎯 **定位**: `spec/` 工作包 → ExecSpec 工作包（`_exec_specs/_current/`）编译的自动路由器
> 📋 **项目**: intelligent_crm_mgmt

---

## 🤖 AI Agent 执行协议

> 1. **定位项目根目录**: 查找 `_DIRECTORY_CONTEXT.md` 文件(编译场景)，按其锚定协议确定项目根目录（应同时存在 `spec/` 和 `_sys/` 目录）
> 2. **读取项目变量**: 从 `{项目根目录}/spec/spec_variables.md` 读取项目变量（路径锚点等；忽略 L1/L2/L3 等级标签）
> 3. **失败处理**: 若文件不存在或变量缺失，立即告知用户介入修复，不要继续执行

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

## 🚀 一键启动（用户只需1步）

**在AI Coding工具中打开本文件，然后发送：**

```
请读取并执行：_sys/agentic_coding/Build_Exec_Spec_Plans.md
```

**AI会自动完成**：
- ✅ 加载统一的编译工具（不基于等级分叉）
- ✅ 启动 ExecSpec 编译工作流（只吃 spec/constraints/AICTXT 的真实内容）
- ✅ 生成 ExecSpec 工作包（生成在 `_exec_specs/_current/` 目录）
- ✅ 自动执行 Post-Compile Inspect（`_sys/agentic_coding/Inspect_ExecSpec_Post_Build.md`）
- ✅ 统一完成报告（Build + Inspect）

**编译前推荐（Fail-Closed）**：
- 先运行 `///spec-readiness-audit`，确保 `spec/` 质量足够高；未通过则禁止编译。

**生成的文件清单**：
```
{项目根目录}/                          ← 项目根目录（本文件所在目录）
├── _exec_specs/                      ← ExecSpec 目录（编译专用）
│   └── _current/                       ← 当前 ExecSpec 工作包
│       ├── README.md                   ← 入口指针
│       ├── master/                     ← 全局控制文档
│       │   ├── ExecSpecMasterConstraints.md
│       │   ├── ExecSpecMasterPlan.md
│       │   └── ExecSpecMasterDashboard.md
│       ├── _subplans_non_slice/        ← 非 slice 子计划（INFRA/INTEGRATION）
│       │   └── ExecSpecSubPlan_*.md
│       ├── _subplans_slices/           ← slice 子计划映射
│       │   └── <slice_id>/
│       │       ├── exec_spec_sub_plan.md
│       │       └── exec_evidence.md
│       └── _iteration_control/
│           └── work_items.md
├── spec/                             ← 用户推敲工作区
└── _sys/                            ← 系统基础设施
```

> ⭐ **零手动选择设计**: 您不需要选择工具文件；ExecSpec 编译期不再使用 L1/L2/L3 分叉
> 📍 **一键启动**: 打开本文件 = 启动整个编译流程
> 📁 **文件位置**: 所有 ExecSpec 工作包文件集中在 `_exec_specs/_current/` 目录，与用户工作区(`spec/`)隔离

---

## ✅ 默认自动衔接（Build → Inspect）

- Build 完成后立即自动执行 Inspect，不等待用户确认。
- 只有 Inspect PASS 才能宣布"编译完成"。
- Inspect PASS 后，进入 `_sys/ENTRY_FULFILL_EXEC_SPECS.md` 作为执行入口（Session 4）。

**统一完成报告模板**：
```
🎯 ExecSpec 编译与检查全部完成
✅ Build PASS (14/14 Steps)
✅ Inspect PASS (7/7 Gates)
🚀 可以开始编码了！
```

---

## 📖 相关文档参考
**脚手架导航**: `SPEC_READ_FIRST.md`

---

*📋 本文档由 AGENTIC SPEC FORGE（ASF）自动生成*
*📅 生成时间: 2026-02-09 00:23:03*
