# Engineering Git Bootstrap（工程化前置：Git）

> 📌 **定位**: 这是“脚手架交付后”的工程化前置任务说明，用于让项目进入可持续推进的版本控制节奏。
> ⚠️ **边界**: 本文只处理 Git 初始化与最小 `.gitignore`；不进入编码/实现/ExecSpec。

## ✅ Session 2+ 强制门禁（Fail-Closed）

- 自 Session 2 起（推敲/编译/落实），**Git 必须就绪**：worktree 检测通过 + `.gitignore` + 至少 1 个 commit  
- 若未就绪：**一律阻断后续入口**（ENTRY_REFINE_* / ENTRY_BUILD_EXEC_SPECS / ExecSpec 执行）  
- 容错机制：即使 `SPEC_AI_AGENT_CONTROL.md` 未提示，**每个 ENTRY 入口也必须独立执行此门禁**

## ✅ 触发条件（何时需要执行）

当满足任一条件时，都需要执行本任务（不要因为“已是 worktree/有历史”就跳过）：

- `git` 命令不可用（需先安装）
- `git rev-parse --is-inside-work-tree` 为 false（未初始化/不在仓库）
- 或项目根目录不存在 `.gitignore`（缺少忽略规则，容易污染提交历史）
- 或仓库尚无任何提交（`git rev-parse --verify HEAD` 失败；缺少可追溯基线）

## 🎯 一句话目标

把脚手架项目变成一个可追踪、可协作、可回滚的 Git 仓库：`git init` + 最小 `.gitignore` + 初始提交。

## 🧭 执行步骤（按顺序，必须全部完成）

### Step 1) 确认工作目录（CRITICAL）

确保你在“脚手架项目根目录”（与 `spec/`、`_sys/` 同级）。

### Step 2) 确保 Git 仓库可用（worktree 通过则跳过 init）

```bash
# 若 git rev-parse --is-inside-work-tree 为 false
#   → 初始化仓库
# 若为 true
#   → 跳过本步

git init
```

### Step 2.1) 确保可提交（自动补齐 user.name / user.email；只写 local config）

> 目的：避免 `git commit` 因缺少作者信息而中断（提示输入 name/email）。
> 约束：**只允许写入本仓库 local config**，禁止修改 global。

```bash
# 若缺失则自动写入本仓库 local config（可后续再改成真实身份）

git config --local user.name  || git config --local user.name  "ASF Agent"
git config --local user.email || git config --local user.email "asf-agent@local"
```

- 若用户明确要求使用其真实身份：再用 `git config --local user.name/email` 覆盖即可。

### Step 3) 生成“匹配项目特点”的 `.gitignore`（优先 `spec/README.md`；必要时用代码迹象推断）

> 原则：`.gitignore` 应该“足够针对”，避免把构建产物/依赖/缓存提交进仓库；同时**不得**误伤脚手架资产（`spec/`、`_sys/`、`_exec_specs/` 等）。

#### Step 3.1) 读取项目特点（只读；允许多语言/MonoRepo）

目标：识别“本项目实际会用到的语言/技术栈集合”（可能是多种），为 `.gitignore` 追加**所有匹配块**。

1) 优先读规格（只读）：
- `{项目根目录}/spec/README.md`
- 若仍不足：`{项目根目录}/spec/design/` 内“技术栈/架构”相关文档

2) 再用“代码迹象”做保守推断（只用于补齐，避免漏语言；不要凭空全加）：
- Node/JS/TS：`package.json` / `pnpm-lock.yaml` / `yarn.lock` / `package-lock.json`
- Python：`pyproject.toml` / `requirements.txt` / `poetry.lock`
- Java/JVM：`pom.xml` / `build.gradle` / `settings.gradle`
- Go：`go.mod`
- Rust：`Cargo.toml`
- .NET：`*.sln` / `*.csproj`

3) 规则：
- 若检测到多种语言/技术栈：在 Step 3.2 中**逐块追加全部匹配块**（允许多块并存；去重即可）。
- 若仍无法判断：**不要卡住** —— 仍然必须生成 `.gitignore` 的“基础块”，并在文件顶部写一行：
  - `# TODO: append stack-specific ignore blocks once stack is confirmed`

#### Step 3.2) 写入 `.gitignore`（按“基础块 + 选配块”组合）

先写**基础块**（所有项目通用），再根据上一步识别到的技术栈追加对应**选配块**。

创建/更新 `{项目根目录}/.gitignore`，基础块建议如下：

```gitignore
# OS / Editor
.DS_Store
Thumbs.db
.idea/
.vscode/

# Secrets / Env
.env
.env.*
!.env.example

# Logs
*.log

# Local tooling caches (generic)
.cache/
tmp/
```

按项目特征选配（可同时追加多种语言块；仅追加匹配的块；不要凭空全加）：

**Node / 前端构建**：
```gitignore
node_modules/
dist/
build/
.next/
.nuxt/
.turbo/
```

**Python**：
```gitignore
__pycache__/
*.py[cod]
.venv/
venv/
.pytest_cache/
.mypy_cache/
.ruff_cache/
coverage/
.coverage
```

**Java / JVM**：
```gitignore
target/
.gradle/
build/
```

**Go**：
```gitignore
bin/
```

**Rust**：
```gitignore
target/
```

**.NET**：
```gitignore
bin/
obj/
```

⚠️ **MonoRepo 提醒**：若项目包含多个子包/子服务，上述忽略规则仍应写在根目录 `.gitignore` 中；`node_modules/`、`dist/`、`target/`、`bin/` 等目录名规则会自动匹配任意层级同名目录。

**强制保护（不要忽略脚手架资产）**：
> 若你看到任何规则会忽略以下内容，必须删除该规则：
> - `spec/`
> - `_sys/`
> - `_exec_specs/`
> - `SPEC_READ_FIRST.md`
> - `SPEC_AI_AGENT_CONTROL.md`

### Step 4) 提交基线（确保存在可追溯起点）

> 目标：让脚手架交付点有明确 baseline commit；后续所有 Evidence 都可引用 commit hash。

1) **先确保 `.gitignore` 已存在**（本任务 Step 3）。
2) **再提交**：

```bash
git add -A

# 若这是首次提交：建立 baseline
# 若已存在提交：把本次补齐的 .gitignore / 其它工程化文件纳入一次小提交

git commit -m "chore: bootstrap scaffold"
```

- 若 commit 失败并提示作者信息缺失：回到 Step 2.1 先补齐 local config。

## ✅ 验收标准（必须全部满足）

- `git --version` 可执行
- `git rev-parse --is-inside-work-tree` 返回 true（支持普通仓库与 worktree）
- 项目根目录存在 `.gitignore`
- 仓库存在至少 1 个 commit（`git rev-parse --verify HEAD` 成功）
- `git status` 显示工作区干净（无未提交变更）

## 🔁 例外后续（仅当无法从 `spec/README.md` 判断技术栈时）

- 若 `spec/README.md`（必要时再补读 `spec/design/`）仍不足以判断技术栈/运行方式：先只保留“基础块”，并在明确技术栈后追加对应选配块。
- 建议在进入“推敲/编译/落实”长期推进前，保持每个可审阅变更都有 commit 记录。
