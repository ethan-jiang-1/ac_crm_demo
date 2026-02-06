---
name: traceability-backfill
description: 执行期补漏追溯标记（仅补缺失，不重复），严格继承 SubPlan 的 Traceability Contract 与 GOAL/TRACE 规范。
---

# Traceability Backfill Skill

> **Scope**: EXECSPEC_FULFILL — Fulfill ExecSpec（落实 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2026-02-03

---

## 概述

用于执行期“漏标追溯”的补救：只补缺失、不重复、不改写来源。
本 Skill **不定义新口径**，仅执行既有原则与 SubPlan 中的 Traceability Contract。

**继承权威**：
- `ExecSpec_Principles_SubPlan_Slice.md` 的 `GOAL/TRACE` 注释纪律
- SubPlan `## Code Trace（Session 4）` 中的 Traceability Contract

---

## 适用场景

- 已完成执行但发现代码缺少追溯标记
- SubPlan 完结前发现某些文件未写 GOAL/TRACE
- 多 Story 文件需补 `related_*` 但避免重复写入

---

## 输入

- `_exec_specs/_current/_subplans_slices/**/exec_spec_sub_plan.md`
- `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
- （可选）`_exec_specs/_current/master/ExecSpecMasterConstraints.md`（Repo Layout 参考）
- 代码目录（以 Contract 的 `TARGET_FILES` 为主）

---

## 输出

- 追溯标记补齐后的代码文件（仅注释）
- Dashboard `Progress Snapshot` 追加 Evidence 记录
- 补救报告（文件清单 + NO_DELTA 说明）

---

## 使用方式

**显式模式（推荐）**：
```
///traceability-backfill --subplan _exec_specs/_current/_subplans_slices/VS-XXX/exec_spec_sub_plan.md
```

**自动模式（盲扫但有边界）**：
```
///traceability-backfill --auto
```

---

## 自动发现策略（不按时间排序）

**原则**：盲扫但有边界；不看时间线、不用 Git 记录，只看“规格里允许的范围”。  

1) 扫描所有 slice SubPlan  
2) 解析每个 SubPlan 的 Traceability Contract  
3) 建立候选范围（按优先级）：
   - `TARGET_FILES`（最优先）
   - 由 `TARGET_FILES` 推导出的目录
   - `ExecSpecMasterConstraints.md` 中的 Repo Layout（若存在）
   - SubPlan 的 `Core files`（若存在）
4) 目录扫描时仅保留“有代码的文件”（按文件类型判断），跳过无代码目录  
5) 若某文件不在任何 SubPlan 的 `TARGET_FILES` 范围内 → 记录 `SPEC_GAP`，不强行补标

**跳过目录**（固定过滤）：
`.git/`, `node_modules/`, `target/`, `dist/`, `build/`, `.next/`, `.cache/`

---

## Traceability Contract 解析规则

必须命中这些键，否则直接停止并写 Dashboard TODO：

```
SUBPLAN_REF / US_LIST / AC_LIST / GOAL_ID / SC_REF / SLICE_ID / TARGET_FILES
```

缺失任一项 → 输出 `SPEC_GAP`，不强行补标。

---

## 去重与补漏规则

- **已齐全**：若文件头已包含 GOAL + TRACE 且包含 US/AC/GOAL/SC/VS → 跳过
- **部分缺失**：只追加缺失字段
- **多 Story**：使用 `related_*` 列表追加，不重复同一 ID

---

## 注释落地规则（尊重语言习惯）

| 语言 | 文件头 | 函数/测试附近 |
|------|--------|----------------|
| TS/JS | `/** ... */` | `// TRACE: ...` |
| Rust | `//! ...` 或 `/// ...` | `// TRACE: ...` |
| Python | `""" ... """` | `# TRACE: ...` |
| Go | `// ...` | `// TRACE: ...` |
| Java/Kotlin/C# | `/** ... */` | `// TRACE: ...` |

**无注释语法文件（JSON/YAML/TOML/SQL）**：
在同目录写 `TRACEABILITY.md`（或已有 README），记录同样字段，并把路径写回 Dashboard Evidence。

---

## 标记内容（不发明新口径）

优先使用 SubPlan `Code Trace` 中的 Canonical Block；若缺失则最小化补齐：

```
GOAL: <GOAL_ID>
TRACE:
  source_us: <US_LIST or primary_us>
  source_sc: <SC_REF>
  source_vs: <SLICE_ID>
  related_ac: <AC_LIST>
  subplan_ref: <SUBPLAN_REF>
```

> 仅在缺失时补齐，不改写已有字段。

---

## 执行步骤（摘要）

1) 读取 SubPlan Traceability Contract  
2) 收集 `TARGET_FILES`（或 `Core files`）  
3) 逐文件判断是否缺失追溯标记  
4) 按语言规则补齐注释  
5) 写入 Dashboard Evidence（或 NO_DELTA）

---

## Evidence 规则

在 Dashboard `Progress Snapshot` 追加一条：
- `Traceability Backfill`
- `Files: <list>`
- `Evidence: commit hash` 或 `Evidence ID + 指针`
- 若无修改：`NO_DELTA`
