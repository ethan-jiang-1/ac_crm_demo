---
name: sys-asf-framework-refresh
description: 迁移工具：用指定 SOURCE_ASF_ROOT 替换现有项目 `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/` 下的框架目录（agentic_coding/agentic_spec/spec_stage_constraints/spec_stage_crafting/spec_stage_skill），并先做可回滚备份（HITL 必须确认）。
---

# Sys ASF Framework Refresh（_sys 框架内容替换）

> **Scope**: MIGRATION — refresh embedded ASF framework under `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/`
>
> **风险等级**: HIGH（会覆盖 `_sys/` 下框架文件；如有本地定制需人工合并）

## 1. 目标

把“现成项目”中 `_sys/AGENTIC_SPEC_FORGE/` 的框架内容整体刷新为指定源版本，以便：
- 老项目升级到新框架口径（CROSS_MAJOR）
- 同大版本内按批次刷新框架（INTRA_MAJOR）

## 2. 替换范围（固定 5 个目录）

目标目录（将被替换）：
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/agentic_coding/`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/agentic_spec/`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/spec_stage_constraints/`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/spec_stage_crafting/`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/spec_stage_skill/`

源目录（用于拷贝，必须存在）：
- `{SOURCE_ASF_ROOT}/agentic_coding/`
- `{SOURCE_ASF_ROOT}/agentic_spec/`
- `{SOURCE_ASF_ROOT}/spec_stage_constraints/`
- `{SOURCE_ASF_ROOT}/spec_stage_crafting/`
- `{SOURCE_ASF_ROOT}/spec_stage_skill/`

> 说明：`SOURCE_ASF_ROOT` 指“新版本 ASF 源码根目录”，通常为某个仓库中的 `AGENTIC_SPEC_FORGE/` 目录。

## 3. 执行协议（强 HITL）

### Step 0: HITL 参数确认（必须）

你必须先从用户处确认三件事（逐条确认）：
1. `{SPEC_PRJ_ROOT_DIR}`（目标项目根目录）
2. `{SOURCE_ASF_ROOT}`（源 ASF 根目录；通常是 `<some_repo>/AGENTIC_SPEC_FORGE`）
3. “是否允许覆盖 `_sys/AGENTIC_SPEC_FORGE/` 的上述 5 个目录，并接受需要从备份手工合并定制内容的风险”

### Step 1: Preflight（列清单，不动手）

- 验证目标路径存在：
  - `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/`
- 验证源路径存在：
  - `{SOURCE_ASF_ROOT}/`
- 列出 5 个目录在目标侧是否存在（存在/缺失）
- 生成 `ARCHIVE_KEY = YYYYMMDD_HHMM`（本地时间，24小时制；SSOT 见 `../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
- 规划备份目录（UPIR）：
  - `{SPEC_PRJ_ROOT_DIR}/_sys/_migration_backup_{ARCHIVE_KEY}/AGENTIC_SPEC_FORGE/`
- 若备份目录已存在 → HITL（改用新键或人工指定备份目录名）

### Step 2: 备份（可回滚；先备份再替换）

对目标侧 5 个目录逐个处理：
- 若目录存在：移动到备份目录的对应位置（保留原始层级）
- 若目录缺失：记录为“缺失，跳过备份”

> 纪律：备份必须可用于“完整回滚”；不得只做抽样备份。

### Step 3: 替换（从源拷贝到目标）

对 5 个目录逐个处理：
- 若源目录缺失 → FAIL（停止；需要修正 `{SOURCE_ASF_ROOT}`）
- 从 `{SOURCE_ASF_ROOT}/{dir}/` 拷贝到 `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/{dir}/`
- 拷贝后做最小存在性检查（至少存在 1 个 `.md` 文件或 `_INDEX*.md` 文件）

### Step 4: Post-check（最小正确性检查）

- 目标侧 5 个目录都存在
- 目标侧 `spec_stage_skill/` 内至少存在 `_INDEX_ALL.md` 与 `_AUTO_SKILL_LOADER.md`
- 输出“备份路径 + 替换清单 + 唯一 Next”

## 4. 输出（必须）

- 在对话中回显：
  - `{SPEC_PRJ_ROOT_DIR}`
  - `{SOURCE_ASF_ROOT}`
  - `{ARCHIVE_KEY}`
  - 备份目录路径
  - 5 个目录的替换结果（OK/Skipped/Fail）
- 如用户要求落盘报告：写入 `{SPEC_PRJ_ROOT_DIR}/_reports/_sys_asf_framework_refresh_{ARCHIVE_KEY}.md`（UPIR）
