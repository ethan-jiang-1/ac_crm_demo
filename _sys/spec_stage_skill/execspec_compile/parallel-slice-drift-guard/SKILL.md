---
name: parallel-slice-drift-guard
description: 并发 slice 执行下的“共享决策一致性”护栏。用于在集成窗口前识别依赖/目录/惯例漂移风险，生成 Shared Decisions (SSOT) 口径，并给出可裁决的差异清单，避免“单 slice 都能跑、集成冲突爆炸”。
---

# Parallel Slice Drift Guard

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 0.1.0 | **创建日期**: 2026-01-25

---

## 1. 描述

当执行节奏包含“并发 slice + 集成窗口”（例如：INFRA → 4x slice → INTEGRATION → 4x slice → INTEGRATION），容易出现：
- 依赖包/版本分叉（dependency drift）
- 目录落点/模块边界分叉（layout drift）
- 同类问题多套解法（decision drift）

本 Skill 的目标是把这些风险前移到 ExecSpec 编译期与集成窗口前，通过“共享决策 SSOT + 差异清单”把问题变成可裁决事项。

---

## 2. 适用场景

- slice 计划支持并发执行（同一 Round 内多个 slice 同时推进）
- 计划存在多次集成窗口（非一次性最终集成）
- 曾出现“并发 slice 各自 OK，集成冲突很多”的历史问题

---

## 3. 输入

- `_exec_specs/_current/master/ExecSpecMasterConstraints.md`
- `_exec_specs/_current/master/ExecSpecMasterPlan.md`
- `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
- `_exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md`
- `_exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_*.md`（尤其 INTEGRATION / INFRA）

（可选）：
- `spec/verification/aictxt*.md`（若存在，用于了解测试/工具/目录约束）
- `AGENTIC_SPEC_FORGE/spec_stage_skill/execspec_compile/project-stack-analysis/SKILL.md` 的输出（用于识别栈/包管理器）

---

## 4. 输出

- 在 `ExecSpecMasterConstraints.md` 中补齐（或新增）`## Shared Decisions (SSOT)` 章节（声明式）
- 产出“并发漂移风险清单”（建议写入 Dashboard `Inspection Summary` 或 `_reports/`）
  - Drift 类型：Dependency / Layout / Decision
  - 影响范围：哪些 slice / 哪个集成窗口
  - 建议裁决：统一到哪条规则（或触发 HITL）

---

## 5. 执行步骤（声明式）

### Step 1: 识别“并发+集成”形态

- 从 MasterPlan / Round Plan / work_items 中判断是否存在：
  - 同一 Round 并行多个 slice
  - 多次 INTEGRATION subplan（非单次最终集成）
- 若不存在并发形态：输出“无需启用 Drift Guard”的结论即可（不强制改写）

### Step 2: 建立 Shared Decisions (SSOT) 骨架（写入 MasterConstraints）

在 `ExecSpecMasterConstraints.md` 添加（或补齐）：

- `## Shared Decisions (SSOT)`
- `### Dependency Policy（全局依赖治理）`
  - 包管理器与锁文件口径（例如“只允许一种；锁文件为 SSOT”）
  - 版本策略（pin/range/upgrade window）
  - 变更边界：slice subplan 禁止直接做“全局依赖升级/替换”；必须走 INTEGRATION/INFRA
- `### Layout Policy（目录/落点治理）`
  - 代码/测试/配置的默认落点与命名规则
  - 禁止在 slice 内引入新的全局目录惯例（除非登记裁决）
- `### Decision Policy（同类问题一致性）`
  - 日志/配置/错误处理/DTO 等“横切”做法的统一口径
  - 例外必须登记到 Dashboard（HITL/Decision）

注意：只写口径与边界，不写任何可执行命令或真实代码。

### Step 3: 扫描 slice SubPlan 的“全局变更信号”

对每个 `exec_spec_sub_plan.md`，收集以下信号（不要求机械解析，按关键词与人工审读即可）：
- “新增/升级依赖”“更换包管理器/脚手架”“改目录结构/重命名模块边界”
- “新增全局工具链/格式化器/测试框架”
- “新增公共层/基础设施（会被多个 slice 复用）”

### Step 4: 生成差异清单与裁决建议

- 若发现不同 slice 对同一类问题给出不同做法：
  - 产出 Drift 清单（逐条列出差异与风险）
  - 给出“统一建议”：应回收为 INTEGRATION/INFRA subplan 的共享决策
  - 必要时标记 HITL（例如团队偏好/技术选型需要人工拍板）

### Step 5: 写入证据与下一步

- Dashboard `Inspection Summary` 中记录：
  - Shared Decisions (SSOT) 是否已建立
  - Drift 清单（含建议裁决）
  - Next（唯一推荐动作：例如“在下一个 INTEGRATION subplan 先裁决并落地 SSOT”）

---

## 6. 快速开始

1. 确认 ExecSpec 存在并发 slice + 集成窗口
2. 调用：`///parallel-slice-drift-guard`
3. 将裁决项收敛到 INTEGRATION/INFRA（非 slice），并在 MasterConstraints 固化 SSOT
