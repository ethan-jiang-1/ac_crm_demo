---
name: slice-alignment
description: 对齐 spec/verification 的 slice_id 与 _exec_specs/_current/_subplans_slices 的 exec_spec_sub_plan 映射，确保一一对应、SUBPLAN_KEY 可机械对齐，并生成对齐报告。当执行 Sync ExecSpec、发现 slice 增删改或 exec_spec_sub_plan 缺失时使用此 Skill。
---

# Slice Alignment

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2025-02-03

---

## 1. 描述

Slice Alignment 负责把 spec 侧的 slice_id 与 ExecSpec 映射层一一对齐，确保 Sync 可机械校验。

**核心职责**：
- 对齐 `spec/verification/<slice_id>/` 与 `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md`
- 校验 `SUBPLAN_KEY: SLICE:<slice_id>` 与目录名一致
- 生成 Added/Removed/Changed 对齐清单
- 更新 MasterPlan 索引与 Dashboard 对齐记录（不做执行期状态）

---

## 2. 适用场景

- 首次编译 ExecSpec 同步
- spec 侧 slice 新增/修改/删除
- exec_spec_sub_plan 缺失或目录错位

---

## 3. 输入

- `spec/verification/`（当前 slice_dir）
- `spec/spec_artifacts_registry.md`（可选）
- `_exec_specs/_current/_subplans_slices/`
- `_exec_specs/_current/master/ExecSpecMasterPlan.md`
- `_exec_specs/_current/_iteration_control/work_items.md`

---

## 4. 输出

- 对齐报告（建议写入 Dashboard `Inspection Summary` 或 `_exec_specs/_current/_reports/`）
- 修补动作：缺失的 `exec_spec_sub_plan.md` / `exec_evidence.md` 最小骨架
- MasterPlan 索引修补（新增缺失的 `exec_spec_sub_plan` 路径）

---

## 5. 执行步骤

### Step 1: 收集 slice_id
- 从 `spec/verification/` 枚举 slice_dir（排除 `_` 前缀目录与归档目录）
- 若 Registry 条目路径前缀为 `spec/_verification_archive_<ARCHIVE_KEY>/`，视为历史条目，不纳入 `SPEC_SLICES`
- 形成 `SPEC_SLICES = {slice_id}`

### Step 2: 收集 exec 产物
- 从 `_exec_specs/_current/_subplans_slices/` 枚举 `exec_spec_sub_plan.md`
- 同目录检查 `exec_evidence.md` 是否存在，记录缺失清单
- 形成 `EXEC_SLICES = {slice_id}`
- 校验 `SUBPLAN_KEY: SLICE:<slice_id>` 与目录名一致

### Step 3: 计算差异
- Added = `SPEC_SLICES - EXEC_SLICES`
- Removed = `EXEC_SLICES - SPEC_SLICES`
- Changed = `SUBPLAN_KEY` 或路径不一致的 slice
- EvidenceMissing = `exec_spec_sub_plan.md` 存在但缺失 `exec_evidence.md`

### Step 4: 最小修补（允许）
- 对 Added：创建 `<slice_id>/exec_spec_sub_plan.md` + `exec_evidence.md` 骨架，**必须使用** `AGENTIC_SPEC_FORGE/agentic_coding/templates/ExecSpec_Template_SliceSubPlan.md`（全槽位结构）；未知内容用 `📌 待补` 标记，不得用“详见模板/参见某文档”代替
- 对 Removed：不自动删除，写入对齐报告并在 Dashboard 标记待确认
- 对 Changed：修正 `SUBPLAN_KEY` 与目录名
- 对 EvidenceMissing：创建缺失的 `exec_evidence.md` 最小骨架

### Step 5: 索引与记录
- MasterPlan 索引补齐缺失 `exec_spec_sub_plan` 路径
- 在 Dashboard `Inspection Summary` 记录对齐结果与证据指针

---

## 6. 快速开始

1. 读取 `spec/verification/` 与 `_exec_specs/_current/_subplans_slices/`
2. 执行对齐与差异计算
3. 补齐缺失 exec_spec_sub_plan / exec_evidence 骨架
4. 写入对齐报告并同步 MasterPlan 索引
