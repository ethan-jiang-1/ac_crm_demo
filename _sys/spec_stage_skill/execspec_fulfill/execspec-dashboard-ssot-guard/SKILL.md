---
name: execspec-dashboard-ssot-guard
description: 在执行轮次开始/结束或交接前使用，约束 SSOT 只写 Progress Snapshot 与 work_items.md，避免第二份状态源。
---

# SSOT Guard

> **Scope**: EXECSPEC_FULFILL — Fulfill ExecSpec（落实 ExecSpec）
>
> **版本**: 0.1.0（占位）| **创建日期**: 2025-11-27

---

## 概述

SSOT Guard 用于执行期的状态一致性检查，确保“唯一状态源”不被破坏。

**核心职责**：
- 进度只写 `ExecSpecMasterDashboard.md` 的 `Progress Snapshot`
- 管理事实只写 `work_items.md`
- 清理或收敛第二份状态文件（log/metrics/notes）

---

## 适用场景

- 执行开始/恢复前
- 每个 Round 完成后
- 交接/复盘/审计前

---

## 输入

- `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
- `_exec_specs/_current/_iteration_control/work_items.md`
- `_exec_specs/_current/_subplans_*`（引用校验）
- `_exec_specs/_current/_reports/`（若存在）

---

## 输出

- SSOT 检查结果（PASS/FAIL）
- 修复建议或最小修补记录（写入 Dashboard `Inspection Summary`）

---

## Baseline

### 检查清单
- [ ] `Progress Snapshot` 存在且包含 `Evidence` + `Next`
- [ ] `work_items.md` 有 Current Board 与 Snapshots（可空模板）
- [ ] 未出现第二份进度文件（`progress|metrics|log`）替代 Dashboard
- [ ] `work_items.md` 的 Evidence 指针与 Dashboard 最新 Evidence 不冲突
- [ ] `Next` 唯一且可定位到 SubPlan/exec_spec_sub_plan

### 通过标准
- 5 项中 4 项通过（≥80%）

---

## 执行步骤

1. 读取 Dashboard `Progress Snapshot`，确认最新一条记录含 `Evidence` 与 `Next`
2. 读取 `work_items.md`，确认 Current Board/Snapshots 存在（可空模板）
3. 搜索 `_exec_specs/_current/` 是否存在第二份状态文件（progress/log/metrics）
4. 若发现重复状态：收敛到 Dashboard，并在 `Inspection Summary` 记录修补
5. 输出 PASS/FAIL 与唯一 Next
