---
name: tdd-round-planning
description: 在 SC/GOAL 完成后、进入执行阶段前使用，估算 Round 数量与 TDD 节奏。
---

# Round Planning

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
> **版本**: 1.0.0 | **创建日期**: 2025-02-03

---

## 1. 描述

规划TDD Round节奏和执行时长，基于测试场景数量和复杂度进行估算。

**核心职责**：估算Round数量、规划Red/Green/Refactor比例、估算执行时间、建议容量分配

---

## 2. 适用场景

- 需要生成 Round Plan 时
- **场景A**: 需要估算项目执行时长
- **场景B**: 需要分配测试场景到Round

**对应**: Build_Exec_Spec_Plans Round Plan 生成

---

## 3. 输入

- `spec/verification/*/sc.md` - Scenario Collection（SC）宿主族（1 file ↔ 1 block；每个文件内包含多个 `### Scenario:` 子场景）
- `spec/build/dependency_graph.md` (SubPlan划分)
- `spec/build/scaffold_analysis_report.md`（外部依赖与技术复杂度；可选）

---

## 4. 输出

- `spec/build/round_estimation.md` - Round估算报告
- 每SubPlan的Round数量
- 预估总执行时间

---

## 5. 执行步骤

1. Read all `spec/verification/*/sc.md`, count total `### Scenario:` blocks (Scenarios)
2. Estimate scenario complexity:
   - Count Given/When/Then/And steps per scenario
   - Mark external dependency hints (API/DB/Queue) from scaffold_analysis_report.md if available
3. Determine Avg_TS_Per_Round:
   - High complexity (avg steps ≥7 or external deps present): 3-5
   - Medium complexity (avg steps 4-6): 5-8
   - Low complexity (avg steps ≤3): 8-12
4. Calculate Round_Count = ceil(TS_Count / Avg_TS_Per_Round)
5. Estimate time per Round:
   - High complexity: 60-120min
   - Medium: 45-90min
   - Low: 30-60min
6. If spec/constraints/AICTXT define cadence or caps, override the above
7. Calculate total execution time = Round_Count × Avg_Time_Per_Round
8. Generate Red/Green/Refactor ratio (40%/40%/20%)
9. Write round_estimation.md

---

## 6. 快速开始

1. 开发者确保 `spec/verification/*/sc.md` 已生成
2. 调用: `///tdd-round-planning`
3. 查看: `spec/build/round_estimation.md`
4. 预计耗时: 2-3分钟

---

## 7. 使用说明

**输入要求**: `spec/verification/*/sc.md` 中合计需包含至少 3 个 `### Scenario:` 子场景

**输出格式** (`spec/build/round_estimation.md`包含):
- **每SubPlan估算**: SC数量、Round数、预估时长范围
- **总体估算**: 总Round数、总时长、Red/Green/Refactor比例(40%/40%/20%)

---

## 8. 价值

- **SPEC组织**: 项目时长预估，资源规划
- **PM/BA**: 了解交付周期
- **Dev**: Round分配指导，避免Round过大或过小

---

## 9. 质量检查

- [ ] Round数量合理（不超过20 Rounds/SubPlan）
- [ ] 时长估算包含范围（最小-最大）
- [ ] Red/Green/Refactor比例已定义

---

## 10. 限制条件

- **不支持**: 动态调整（需手动修改估算）
- **依赖**: 需要 `spec/verification/*/sc.md` 已生成

---

## 相关 SKILLs

- **前置**: 无（SC文件已存在）
- **并行**: goal-subplan-dependency-graph
- **后续**: 无（Dashboard 在 Master Plan 生成时自动创建）

---
