---
name: archive-rollover
description: 执行 ARCHIVE_KEY（YYYYMMDD_HHMM）归档与回合切换，整包归档 _exec_specs/_current/ 到 _archive_<ARCHIVE_KEY>，并将 spec/verification 移入 spec/_verification_archive_<ARCHIVE_KEY>，重建 _current 空壳。当本轮完成且用户确认进入下一迭代时使用此 Skill。
---

# Archive Rollover

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2025-02-03

---

## 1. 描述

Archive Rollover 用于迭代收尾与归档，确保 spec 与 exec 两侧的 `ARCHIVE_KEY`（`YYYYMMDD_HHMM`）对齐，并清空当前区进入下一轮（SSOT：`../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。

**核心职责**：
- 计算归档键 `ARCHIVE_KEY`（`YYYYMMDD_HHMM`；机械规则）
- 整包归档 `_exec_specs/_current/`
- 归档 `spec/verification/` 到 `spec/_verification_archive_<ARCHIVE_KEY>/`
- 重建 `_exec_specs/_current/` 空壳结构

---

## 2. 适用场景

- 用户明确提出“进入下一迭代”
- Dashboard 标记本轮 `FINAL`
- `work_items.md` 全部 `DONE` 且 Evidence 已写入

---

## 3. 输入

- `_exec_specs/_current/`
- `_exec_specs/_archive_<ARCHIVE_KEY>/`（历史归档）
- `spec/verification/`
- `spec/_verification_archive_<ARCHIVE_KEY>/`
- `_exec_specs/_current/_iteration_control/work_items.md`

---

## 4. 输出

- `_exec_specs/_archive_<ARCHIVE_KEY>/`（只读归档包）
- `spec/_verification_archive_<ARCHIVE_KEY>/`（只读归档包）
- `spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md`（Registry 归档快照；只读）
- 重建后的 `_exec_specs/_current/` 空壳结构 + `work_items.md` 空模板

---

## 5. 执行步骤

### Step 1: 前置检查
- 确认 Dashboard 已记录 `FINAL`
- 确认 `work_items.md` 所有 `slice_id` 为 `DONE`
- 任一不满足 → HITL（不继续）

### Step 2: 计算 ARCHIVE_KEY（YYYYMMDD_HHMM）
- 使用本地时间生成归档键（24小时制），例如 `20260122_1430`
- 若 `_exec_specs/_archive_<ARCHIVE_KEY>/` 或 `spec/_verification_archive_<ARCHIVE_KEY>/` 已存在 → HITL（避免同分钟冲突）
  - HITL 推荐动作：等待下一分钟并重新生成归档键；或由人工指定一个新的 `ARCHIVE_KEY`（需在 Dashboard 留痕），并确保 spec/exec 双侧使用同一键

### Step 3: 归档 ExecSpec
- `_exec_specs/_current/` 整包拷贝到 `_exec_specs/_archive_<ARCHIVE_KEY>/`
- 归档目录设置为只读（README 写明 `READONLY`）

### Step 4: 归档 spec
- `spec/verification/<slice_id>/` → `spec/_verification_archive_<ARCHIVE_KEY>/<slice_id>/`
- 清空 `spec/verification/` 当前区
 - 归档 Registry 快照：将 `spec/spec_artifacts_registry.md` 复制到
   `spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md`
- 清空 `spec/spec_artifacts_registry.md` 中 `## Stage 3: VERIFICATION` 章节条目
  （保留 Stage 标题与占位符行；不改动 `VERIFICATION` 的 `{max}` 统计）

### Step 5: 重建空壳
- 重建 `_exec_specs/_current/`：`README.md` + `master/` + `_subplans_*` + `_iteration_control/work_items.md`
- `work_items.md` 使用最小空模板（Current Board + Snapshots）

---

## 6. 快速开始

1. 确认本轮完成与用户确认
2. 计算归档时间键
3. 执行 ExecSpec 与 spec 双侧归档
4. 重建 `_exec_specs/_current/` 空壳并进入下一轮
