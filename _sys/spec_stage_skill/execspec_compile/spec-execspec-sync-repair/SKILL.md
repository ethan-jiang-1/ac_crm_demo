---
name: spec-execspec-sync-repair
description: 当编译阶段发现 spec/verification 与 _exec_specs/_current 不一致时使用，修复映射并给唯一下一步。
---

# Sync Repair（Spec ↔ ExecSpec）

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2025-02-03

---

## 1. 描述

Sync Repair 用于识别并修复 spec 与 ExecSpec 的同步异常。目标是：
- 让 `spec/verification/<slice_id>/` 与 `_subplans_slices/<slice_id>/exec_spec_sub_plan.md` 一一对齐
- 保证 MasterPlan 索引、Dashboard 记录与文件系统一致
- 让归档键 `ARCHIVE_KEY`（`YYYYMMDD_HHMM`）双侧归档保持同步（SSOT：`../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）

---

## 2. 典型症状（快速识别）

- spec 有 slice，但 `_subplans_slices/` 没有对应 `exec_spec_sub_plan.md`
- `_subplans_slices/` 有 slice，但 spec/verification 缺失
- `SUBPLAN_KEY: SLICE:<slice_id>` 与目录名不一致
- MasterPlan 索引缺失或多余条目
- `spec/_verification_archive_<ARCHIVE_KEY>/` 与 `_exec_specs/_archive_<ARCHIVE_KEY>/` 归档键不一致
- 执行已完成但 Dashboard 与 `work_items.md` 不一致（状态偏差）

> 说明：归档目录名使用 `<ARCHIVE_KEY>`（`YYYYMMDD_HHMM`；见 `../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。若仓库仍保留 legacy `itrNNN` 归档目录，应视为只读历史，默认不纳入本次对齐修复（除非用户明确要求迁移）。

---

## 3. 输入

- `spec/verification/`
- `_exec_specs/_current/_subplans_slices/`
- `_exec_specs/_current/master/ExecSpecMasterPlan.md`
- `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
- `_exec_specs/_current/_iteration_control/work_items.md`
- `_exec_specs/_archive_<ARCHIVE_KEY>/` + `spec/_verification_archive_<ARCHIVE_KEY>/`（如涉及迭代）

---

## 4. 输出

- 对齐诊断报告（写入 Dashboard `Inspection Summary` 或 `_exec_specs/_current/_reports/`）
- 最小修补动作清单（仅限允许范围）
- 唯一 Next（只给 1 个推荐动作）

---

## 5. 决策与动作（只走一条主路径）

### A) slice 映射异常（最常见）
**触发**：slice 缺失/多余/`SUBPLAN_KEY` 不一致  
**执行**：调用 `execspec_compile/slice-alignment/SKILL.md`  
**原则**：不自动删除 Removed，只登记待确认

### B) 迭代归档不对齐 / 需要进入下一轮
**触发**：用户明确“进入下一迭代” + Dashboard `FINAL` + `work_items.md` 全部 `DONE`  
**执行**：调用 `execspec_compile/archive-rollover/SKILL.md`  
**原则**：只做机械归档，不做额外推断

### C) 仅执行状态不一致
**触发**：Dashboard 与 `work_items.md` 的状态冲突  
**执行**：调用 `execspec_fulfill/execspec-dashboard-ssot-guard/SKILL.md`  
**说明**：这是执行阶段的状态修复，不在编译期强行改写

### D) 仍不确定
**执行**：HITL，请用户选择 A/B/C 之一（或人工修复）

---

## 6. 快速开始

1. 识别症状 → 选择 A/B/C 主路径  
2. 执行对应 Skill  
3. 在 Dashboard 留痕并给出唯一 Next
