---
name: sys-entry-manuals-regenerate
description: 迁移工具：在刷新 `_sys/AGENTIC_SPEC_FORGE/` 框架后，重生现成项目 `{SPEC_PRJ_ROOT_DIR}/_sys/ENTRY_*.md` 入口文件（ENTRY_REFINE_* + ENTRY_BUILD_EXEC_SPECS），确保入口协议与最新模板一致（强 HITL、可回滚）。
---

# Sys Entry Manuals Regenerate（入口文件重生）

> **Scope**: MIGRATION — regenerate `_sys/ENTRY_*.md` manuals after ASF framework refresh
>
> **风险等级**: MEDIUM（覆盖入口协议文件；不会直接改 `spec/`，但会影响后续执行行为）

## 1. 目标

当你把现成项目的 `_sys/AGENTIC_SPEC_FORGE/` 框架升级后，必须同步升级 `_sys/ENTRY_*.md`：

- 避免入口文件仍然引用旧流程/旧 SSOT，导致 AI 按旧协议执行（漂移、冲突、漏项）
- 保证“入口协议”与最新模板一致（可审计、可重复执行）

## 2. 输出范围（固定 4 个文件）

将被重生（覆盖写入）的目标文件：

- `{SPEC_PRJ_ROOT_DIR}/_sys/ENTRY_REFINE_REQUIREMENTS.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/ENTRY_REFINE_DESIGN.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/ENTRY_REFINE_VERIFICATION.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/ENTRY_BUILD_EXEC_SPECS.md`

## 3. 模板 SSOT（二选一，必须存在）

优先使用目标项目内的模板（通常在框架刷新后已具备）：

- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/_stage_guide_template/ENTRY_REFINE_REQUIREMENTS_TEMPLATE.jinja2.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/_stage_guide_template/ENTRY_REFINE_DESIGN_TEMPLATE.jinja2.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/_stage_guide_template/ENTRY_REFINE_VERIFICATION_TEMPLATE.jinja2.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/_stage_guide_template/ENTRY_BUILD_EXEC_SPECS_TEMPLATE.jinja2.md`

若目标项目内不存在模板，则改用源 ASF 模板：

- `{SOURCE_ASF_ROOT}/_stage_guide_template/<same_files_as_above>`

## 4. 执行协议（强 HITL）

### Step 0: HITL 参数确认（必须）

逐条确认：
1. `{SPEC_PRJ_ROOT_DIR}`（目标项目根目录）
2. 模板来源选择：`TARGET_SYS` 或 `SOURCE_ASF_ROOT`
3. 是否允许覆盖写入上述 4 个 `_sys/ENTRY_*.md` 文件

### Step 1: Preflight（列清单，不动手）

- 生成 `ARCHIVE_KEY = YYYYMMDD_HHMM`（本地时间；SSOT 见 `../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
- 从 `spec/spec_variables.md` 恢复渲染所需变量（只读）：
  - `SPEC_PRJ_LEVEL`（例如 `L1`/`L2`/`L3`）
  - `SPEC_PRJ_NAME`
  - `SPEC_PRJ_LEVEL_CODE_UPPER`（通常等于 `SPEC_PRJ_LEVEL`，用于替换 `{{SPEC_PRJ_LEVEL_CODE_UPPER}}`）
- 生成 `GENERATION_TIMESTAMP`（可读时间戳；用于替换 `{{ GENERATION_TIMESTAMP }}`）
- 检查 `{SPEC_PRJ_ROOT_DIR}/_sys/` 存在
- 检查 4 个模板文件存在（按你选定的模板来源）
- 列出目标侧 4 个入口文件是否存在（存在/缺失）
- 规划备份目录（UPIR）：
  - `{SPEC_PRJ_ROOT_DIR}/_sys/_migration_backup_{ARCHIVE_KEY}/ENTRY_MANUALS/`

### Step 2: 备份（可回滚）

对目标侧 4 个入口文件逐个处理：

- 若文件存在：拷贝到备份目录（保留文件名）
- 若文件缺失：记录为“缺失，跳过备份”

### Step 3: 重生（从模板生成目标文件）

对 4 个入口文件逐个处理：

- 读取对应模板 `.jinja2.md`
- 将模板内容写入目标文件路径（覆盖写入）
- 做“确定性的占位符替换”（不运行模板引擎；只做字符串替换）：
  - 对 3 个 `ENTRY_REFINE_*_TEMPLATE.jinja2.md`：
    - 替换 `{{SPEC_PRJ_LEVEL_CODE_UPPER}}` → `SPEC_PRJ_LEVEL_CODE_UPPER`
  - 对 `ENTRY_BUILD_EXEC_SPECS_TEMPLATE.jinja2.md`：
    - 替换 `{{ SPEC_PRJ_LEVEL }}` → `SPEC_PRJ_LEVEL`
    - 替换 `{{ SPEC_PRJ_NAME }}` → `SPEC_PRJ_NAME`
    - 替换 `{{ GENERATION_TIMESTAMP }}` → `GENERATION_TIMESTAMP`
  - 保留 `{项目根目录}` 这类中文占位符（它们是协议文本的一部分，不是必须替换的变量）
- 纪律：不在入口文件中嵌入 `spec/` 正文（保持薄协议）

> 说明：ASF 为纯 Markdown，不要求实际运行 Jinja2 引擎；以“人工/Agent 替换占位符”方式生成即可。

### Step 4: Post-check（最小正确性检查）

- 4 个目标文件都存在且可读
- 每个文件顶部明确其入口定位（Refine Requirements/Design/Verification/Build ExecSpec）
- 文件内引用路径为相对路径或明确的 `{SPEC_PRJ_ROOT_DIR}` 约定，不出现明显的旧入口名（如 `ENTRY_STAGE_`）

## 5. 输出（必须）

- 在对话中回显：
  - `{SPEC_PRJ_ROOT_DIR}`
  - 模板来源（`TARGET_SYS` / `SOURCE_ASF_ROOT`）
  - `{ARCHIVE_KEY}`
  - 备份目录路径
  - 4 个入口文件的重生结果（OK/Skipped/Fail）
- 如用户要求落盘报告：写入 `{SPEC_PRJ_ROOT_DIR}/_reports/_sys_entry_manuals_regenerate_{ARCHIVE_KEY}.md`（UPIR）
