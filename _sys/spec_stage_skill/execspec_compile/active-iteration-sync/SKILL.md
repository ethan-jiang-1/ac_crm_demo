---
name: active-iteration-sync
description: 当当前迭代映射漂移但不想归档时使用，同步 spec/verification 与 _exec_specs/_current 索引。
---

# Active Iteration Sync

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2025-02-03

---

## 1. 描述

用于“当前迭代内的常态同步”，只处理 `_current` 与 `spec/verification/` 的映射对齐，
**不进入归档、不生成 ARCHIVE_KEY（YYYYMMDD_HHMM）、不触碰历史目录**。

---

## 2. 适用场景

- 推敲或编译阶段中，slice 发生增删改
- ExecSpec 已生成，但需要与最新 spec 对齐
- 用户明确“继续当前迭代，不进入下一轮”

---

## 3. 输入

- `spec/verification/`
- `_exec_specs/_current/_subplans_slices/`
- `_exec_specs/_current/master/ExecSpecMasterPlan.md`
- `_exec_specs/_current/master/ExecSpecMasterDashboard.md`

---

## 4. 输出

- 映射对齐报告（写入 Dashboard `Inspection Summary` 或 `_exec_specs/_current/_reports/`）
- MasterPlan 索引更新（仅补齐缺失路径）
- 唯一 Next（只给 1 个推荐动作）

---

## 5. 执行步骤（最小化）

1. **确认模式**：当前为 ACTIVE（不触发归档、不生成 YYYYMMDD_HHMM 归档键）。
2. **slice 对齐**：调用 `execspec_compile/slice-alignment/SKILL.md`。
3. **索引修补**：确保 MasterPlan 索引包含全部 `exec_spec_sub_plan` 路径。
4. **记录留痕**：在 Dashboard `Inspection Summary` 记录对齐结果与证据指针。
5. **Next**：给出唯一 Next（例如“继续当前迭代推敲”或“重新编译缺失的 slice 映射”）。

---

## 6. 禁止项

- 禁止触碰 `_exec_specs/_archive_<ARCHIVE_KEY>/`
- 禁止移动 `spec/_verification_archive_<ARCHIVE_KEY>/`
- 禁止清空 `_exec_specs/_current/`

---

## 7. 快速开始

1. 确认处于当前迭代
2. 执行 slice 对齐
3. 写入 Dashboard 留痕并给唯一 Next
