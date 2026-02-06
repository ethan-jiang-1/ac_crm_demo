---
name: execspec-subplan-snapshot-audit
description: 审计 SubPlan 是否符合“自说明快照”口径（expanded US/AC/SC 完整、其余槽位不越界），给出修正建议与唯一 Next。
---

# ExecSpec SubPlan Snapshot Audit

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2025-02-03

---

## 1. 描述

ExecSpec 现在以“自说明快照”为目标：slice SubPlan 必须内联完整 US/AC/SC，
同时保持其他槽位为可执行摘要。本技能用于审计 expanded 槽位完整性与
“越界复制”问题（除 US/AC/SC 外的过度搬运）。

---

## 2. 适用场景

- expanded 槽位缺失或明显裁剪（US/AC/SC 不完整）
- SubPlan 除 US/AC/SC 外出现大段 spec 正文（越界复制）
- SubPlan 体量异常，摘要槽位被全文淹没

---

## 3. 输入

- `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
- `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md`
- `spec/verification/<slice_id>/goal.md` / `sc.md`

---

## 4. 输出

- expanded 槽位完整性清单（写入 Dashboard `Inspection Summary` 或 `_reports/`）
- 越界复制清单（指出需要回退为摘要的槽位）
- 唯一 Next（只给 1 个推荐动作）

---

## 5. 审计规则（轻量）

- **expanded 必须完整**：`User Story (expanded)` / `Acceptance Criteria (expanded)` /
  `Scenario Collection (expanded)` 必须完整展开（含 Given/When/Then），且都有 `Source:`。
- **摘要槽位不得越界**：Goal/Strategy/Acceptance 等摘要槽位必须是消化要点，
  不得复制 US/AC/SC 全文。
- **越界复制检查**：除 expanded 槽位外，单槽位出现大段 spec 原文（>20 行）视为越界。
- **指针可选但不得替代**：引用 `spec/...` 允许，但 expanded 内容不可被引用替代。
- **结构门禁**：SubPlan 必须满足
  `AGENTIC_SPEC_FORGE/agentic_coding/principles/ExecSpec_Principles_SubPlan_Slice.md` §2.2。

---

## 6. 执行步骤

1. 抽样检查 slice SubPlan 的 expanded 槽位完整性
2. 标记“越界复制”位置与原因（expanded 之外的大段正文）
3. 给出修正建议（expanded 补齐 / 摘要瘦身）
4. 在 Dashboard 留痕并给唯一 Next

---

## 7. 禁止项

- 不修改 spec 正文
- 不改动执行期状态（Dashboard 只写审计记录）

---

## 8. 快速开始

1. 抽样审计 3-5 个 exec_spec_sub_plan
2. 输出过厚映射清单
3. 给出唯一 Next
