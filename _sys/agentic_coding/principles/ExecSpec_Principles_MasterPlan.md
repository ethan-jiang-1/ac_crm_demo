# ExecSpec_Principles_MasterPlan.md

## §0 范围与目标（SCOPE_AND_GOAL）

- 范围：只管 `_exec_specs/_current/master/ExecSpecMasterPlan.md` 的结构、索引口径与禁止项。
- 目标：MasterPlan 是静态蓝图（依赖/索引/节奏），不承载实时状态；实时状态全部落在 Dashboard `Progress Snapshot`。
- 依赖：允许引用 SubPlan 的命名规则与类型规则（见 `ExecSpec_Principles_SubPlan_Slice.md` / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md`），但不引用 SubPlan 的内容细节。

## §1 COMMON 共同条款（必须满足）（COMMON）

- COMMON = 统一口径，不分级别。

### §1.1 静态性原则（不可写实时状态）（MASTERPLAN_STATICITY）

- MasterPlan 只写“计划期望/静态结构”，禁止写入实时百分比、实时完成态、实时证据。
- 若计划需要变更：在 MasterPlan/SubPlan 执行“计划更新流程”；Dashboard 只引用变更版本与证据，不在 Dashboard 内重写计划。

### §1.2 必需板块（最小集）（MASTERPLAN_REQUIRED_SECTIONS）

- `## SubPlan 索引（静态蓝图）`：包含 WS/文件/类型/GOAL/Phase/预估 Round（见 §1.3 数量一致性）
- `## Phase 依赖与集成节奏`：Phase A/B/C 的依赖关系、集成点（INTEGRATION_PHASE{N}/FINAL）与风险缓冲（仅计划期望；cadence 输出见 §1.4（INTEGRATION_CADENCE_OUTPUT））
- `## GOAL 覆盖矩阵（计划期望）`：包含 `id/sn/primary_us/sc_ref/assigned_subplan`（`source_vs` 可选横向校验）
- `## HITL / 风险 / KPI 约定`：只记录检查点与策略口径，不记录实时处理过程
- `## Dashboard 引用`：指向 Dashboard（状态 SSOT）

**SubPlan 索引表（最低字段口径）**：
- `WS`（Work Sequence）：执行序号，格式 `WS00/WS01/...`，从 `WS00` 起连续无缺号；表格行顺序必须与 WS 顺序一致
- `文件`：SubPlan 文件路径（相对 `_exec_specs/_current/`）
  - non-slice: `_subplans_non_slice/ExecSpecSubPlan_*.md`
  - slice: `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`（同目录含 `exec_evidence.md`）
- `类型`：`INFRASTRUCTURE|GOAL-*|INTEGRATION_PHASE{N}|INTEGRATION_FINAL`
- `GOAL`：GOAL-* 用 GOAL id；INFRA/INTEGRATION 用 `N/A` 或聚合标识
- `Phase`：`A|B|C`
- `预估 Round`：整数或范围（例如 `2-3`）

**GOAL 覆盖矩阵（最低字段口径）**：
- `id/sn/primary_us/sc_ref/assigned_subplan` 必须齐全；`assigned_subplan` 必须能在 SubPlan 索引表中命中；`source_vs` 可选。

### §1.3 数量一致性（硬门禁口径）（MASTERPLAN_COUNT_CONSISTENCY）

- SubPlan 索引表行数必须与实际 SubPlan 文件数量一致。
- `WS` 序号必须从 `WS00` 起连续无缺号（不允许跳号）。
- non-slice 文件编号必须从 `00` 起连续无缺号（`ExecSpecSubPlan_NN_*.md`）。
- `TOTAL_SUBPLANS` 口径必须可由索引表推导（例如 `MAX_SUBPLAN_ID + 1`）。

### §1.4 Integration Cadence 决策输出（机械判定）（INTEGRATION_CADENCE_OUTPUT）

> 目的：让 Inspector (白无常) 可以“简单粗暴”地复检 cadence 是否合理/可执行，尽量不依赖语义推理。

MasterPlan 必须出现以下固定标签行（缺任一条 = FAIL；值不合法 = FAIL）：

- `INTEGRATION_CADENCE_RECOMMENDATION:` 只能是 `2|3|4|5`
- `INTEGRATION_CADENCE_SCORE_TOTAL:` 只能是 `0..10` 整数
- `INTEGRATION_CADENCE_SCORE_BREAKDOWN:` 必须包含 5 项且每项给分（固定 key，便于机械检测）：
  - `boundary=<0..3>` `interface=<0..2>` `data=<0..2>` `runtime=<0..2>` `collab=<0..1>`
- `INTEGRATION_CADENCE_TRIGGERS_HIT:` 命中触发项；无则写 `none`
- `INTEGRATION_POINTS_TABLE:` 下方必须紧跟表格（空表 = FAIL）

`INTEGRATION_POINTS_TABLE` 固定列（缺列/空字段 = FAIL）：

`N | after_subplan | covered_goals | reason_tags | runnable_demo_gate | tests_gate | evidence_target`

字段口径（机械可判定）：

- `N`：从 `1` 递增，且不得重复（集成检查点序号；`INTEGRATION_PHASE{N}` 只对“中间集成点”成立；最终集成为 `INTEGRATION_FINAL`）
- `after_subplan`：写 SubPlan 文件路径（相对 `_exec_specs/_current/`），必须能在索引表命中
- `covered_goals`：写 GOAL id 列表或范围（至少 1 个；允许 `N/A` 但必须解释原因）
- `reason_tags`：必须从枚举中选（逗号+空格分隔；不得自造）：
  - `API`, `SCHEMA`, `DATA`, `AUTH`, `ASYNC`, `ENV`, `UI`, `DEPLOY`, `COORDINATION`, `SPEC_GAP`, `DRIFT_CONVERGENCE`
  - 若存在并发 slice：对应集成点的 `reason_tags` 必须包含 `DRIFT_CONVERGENCE`，并在 `runnable_demo_gate` 写明 Drift Convergence 前置条件
- `runnable_demo_gate`：必须能落实为 Run/Observe 的可执行描述（允许 `📌 待补`，但不得空）
- `tests_gate`：至少 1 条关键门禁的记录口径（PASS/FAIL + 摘要；允许 `📌 待补` 但不得空）
- `evidence_target`：必须明确写回 Dashboard `Progress Snapshot`（Git 优先；无 Git 需写原因）

### §1.4.1 执行序与编号不变量（EXECUTION_ORDER_AND_NUMBERING_INVARIANTS）

**为什么要这样做（目的）**：
- **降低认知负担**：用户与 AI 都只需按 WS 顺序推进（`WS00→WS01→WS02→…`），无需额外解释“为什么编号会跳来跳去”。
- **让断点续跑更稳**：Resume 时只看“下一 WS SubPlan”即可，不会因为 Phase/集成点插入而出现顺序歧义。
- **避免编排作弊/失真**：把 `INTEGRATION_PHASE{N}` 当作“阶段编号”而不是“WS 序号”，才能防止集成点被集中堆在末尾（看似有集成，实则失去阶段性稳定化作用）。
- **便于机械复检**：Inspector (白无常) 可以用“连续递增/无缺号/无乱序”做硬门禁，无需语义推理。

**规矩（不变量）**：
- **WS 序号 = 推荐执行顺序**：必须严格递增、连续、无缺号（从 `WS00` 开始）。
- **Phase 不是序号来源**：`Phase`/`Phase Graph` 只是编排元信息，不用于分配 WS 序号；禁止出现“Phase 1=WS01/Phase 2=WS02…然后把集成 SubPlan 全堆在最后”的编号策略。
- **non-slice 文件编号不是全局执行序号**：`ExecSpecSubPlan_NN_*.md` 的 `NN` 只保证非 slice 文件自身连续，不代表全量 SubPlan 的执行顺序。
- **INTEGRATION_PHASE 的 `{N}` 不是执行序号**：`N` 是“集成检查点编号”，与 `WS` 序号、文件前缀 `NN` 独立。

### §1.4.2 cadence → 集成点数量与落点（CADENCE_TO_INTEGRATION_PLACEMENT_RULES）

> 目标：让“插入几个 INTEGRATION_PHASE、插在什么位置”可以机械推导，避免生成 `…GOAL×K → INTEGRATION_PHASE×M → FINAL` 这种堆叠。

定义：
- `K = GOAL SubPlan 数量`（SubPlan 索引表中类型为 `GOAL-*` 的行数）
- `r = INTEGRATION_CADENCE_RECOMMENDATION`（只能是 `2|3|4|5`）
- `P_BASE = 基线中间集成点数量`（对应 `INTEGRATION_PHASE{1..P_BASE}`；不含 FINAL）
- `P_ACTUAL = 实际中间集成点数量`（实际生成的 `INTEGRATION_PHASE*` 数量；不含 FINAL）

规则（机械）：
1. **FINAL 必有**：始终必须存在且仅存在一个 `INTEGRATION_FINAL` SubPlan，且位于索引表最后一行。
2. **基线中间集成点数量**：`P_BASE = max(0, (K - 1) // r)`。
   - 直觉：只在“完成了 r 个 GOAL SubPlan 且后面仍有 GOAL”时才需要一次阶段性集成；最后的集成收口由 FINAL 承担。
3. **中间集成点数量（实际）**：
   - 必须满足：`P_BASE ≤ P_ACTUAL ≤ max(0, K - 1)`。
   - 若 `P_ACTUAL > P_BASE`：必须满足两条“可解释增量”条件（否则 FAIL）：
     - `INTEGRATION_CADENCE_TRIGGERS_HIT != none`
     - 所有“额外插入”的集成点（超出 `P_BASE` 的部分）在 `reason_tags` 中必须包含触发项之一（或 `COORDINATION/SPEC_GAP`），用于解释为何需要更密集的集成稳定化。
4. **集成点表行数**：`INTEGRATION_POINTS_TABLE` 的行数必须等于 `P_ACTUAL + 1`（最后一行固定为 FINAL 集成点）。
   - 表内顺序约定（机械）：第 `1..P_ACTUAL` 行对应 `INTEGRATION_PHASE{1..P_ACTUAL}`；第 `P_ACTUAL+1` 行对应 `INTEGRATION_FINAL`。
5. **中间集成点落点**：
   - **基线落点（强约束）**：第 `i` 个中间集成点（`INTEGRATION_PHASE{i}`，`i ∈ [1..P_BASE]`）必须满足：
     - `after_subplan` 指向“第 `i*r` 个 GOAL SubPlan”（按 MasterPlan 的 SubPlan 执行顺序计数 GOAL-* 行，不按非 slice 文件编号猜测）。
     - 在 SubPlan 索引表中，`after_subplan` 所在行的**下一行**必须是 `INTEGRATION_PHASE{i}` 对应的 SubPlan 文件。
   - **增量落点（可解释）**：当 `P_ACTUAL > P_BASE` 时，额外的中间集成点（`INTEGRATION_PHASE{i}`，`i ∈ [P_BASE+1..P_ACTUAL]`）必须满足：
     - `after_subplan` 必须指向某个 GOAL-* SubPlan（不得指向 INFRA/INTEGRATION_*）。
     - 在 SubPlan 索引表中，`after_subplan` 所在行的**下一行**必须是 `INTEGRATION_PHASE{i}` 对应的 SubPlan 文件。
     - 且该行 `reason_tags` 必须包含触发项之一（或 `COORDINATION/SPEC_GAP`），用于解释该“额外集成点”的必要性。
6. **FINAL 集成点落点**（表中最后一行）：
   - `after_subplan` 必须指向“最后一个 GOAL SubPlan”（按 SubPlan 索引表中 GOAL-* 的最后一行确定）。
   - 在 SubPlan 索引表中，该 `after_subplan` 的**下一行**必须是 `INTEGRATION_FINAL` 的 SubPlan 文件。
7. **不允许连续集成**：
   - 任意两个 `INTEGRATION_PHASE*` 不得在 SubPlan 索引中相邻（中间必须有 GOAL-* SubPlan）。
   - 任意 `INTEGRATION_PHASE*` 不得紧挨 `INTEGRATION_FINAL`（否则等同于连续集成，且语义重复）。

## §2 必需口径（REQUIRED_CORE）

- 必需口径：满足 `§1（COMMON）` 的共同条款（静态性/必需板块/数量一致性），并可直接用 `§5（MASTERPLAN_TEMPLATE_SKELETON）` 的模板骨架落盘。

## §3 可选扩展（按 spec/约束）（OPTIONAL_EXTENSIONS）

- 可选扩展用于增强追溯、依赖声明与审计字段，不得削弱必需口径的一致性门禁。
- 可选扩展必须与 spec/constraints 对齐并加 `[来源: ...]`。

### §3.1 可选字段（建议）（OPTIONAL_FIELDS_SUGGESTED）

- SubPlan 索引表可扩展字段（保持“静态蓝图”属性，不写实时状态）：
  - `coordination_window` / `coordination_refs`（如项目需要）
- GOAL 覆盖矩阵可扩展字段：
  - `upstream_us`（由 `VS.source_us` 推导）

### §3.2 审计类可选字段（建议）（OPTIONAL_FIELDS_AUDIT）

- GOAL 覆盖矩阵可扩展审计字段（摘要化，不做长报告）：
  - `quality_kpi`（阈值/目标摘要）
  - `traceability_evidence`（证据指针或批次号）

## §4 禁止项（PROHIBITIONS）

- 禁止让 MasterPlan 成为“第二份 Dashboard”：
  - 不写 Progress 进度百分比
  - 不写 Evidence 列表（Evidence 只能在 Dashboard `Progress Snapshot` 或 Git）
  - 不写“SubPlan 已完成/集成通过”之类的完成态宣告

## §5 MasterPlan 模板骨架（SSOT，建议直接复制）（MASTERPLAN_TEMPLATE_SKELETON）

> 说明：本模板是 MasterPlan 的“最低可执行骨架”。可按 spec/约束扩展字段，但不得删除本骨架的必需板块。

```markdown
# ExecSpecMasterPlan.md

## 项目元信息
- Project: {{SPEC_PRJ_NAME}}
- Description: {{SPEC_PRJ_DESC}}
- Constraints: master/ExecSpecMasterConstraints.md

## SubPlan 索引（静态蓝图）
| WS | 文件 | 类型 | GOAL | Phase | 预估 Round | 依赖（WS清单/说明） |
|----|------|------|------|-------|------------|----------------------|
{{SUBPLAN_ROWS}}

## Phase 依赖与集成节奏
- Phase Graph / value_path: {{PHASE_GRAPH}}
- Integration Points: {{INTEGRATION_PHASES_AND_FINAL}}
- Buffers / Risk Plan: {{RISK_BUFFER}}

## Integration Cadence（机械判定）
INTEGRATION_CADENCE_RECOMMENDATION: {{2|3|4|5}}
INTEGRATION_CADENCE_SCORE_TOTAL: {{0..10}}
INTEGRATION_CADENCE_SCORE_BREAKDOWN: boundary={{0..3}} interface={{0..2}} data={{0..2}} runtime={{0..2}} collab={{0..1}}
INTEGRATION_CADENCE_TRIGGERS_HIT: {{none|API|SCHEMA|DATA|AUTH|ASYNC|ENV|UI|DEPLOY|COORDINATION|SPEC_GAP}}

INTEGRATION_POINTS_TABLE:
| N | after_subplan | covered_goals | reason_tags | runnable_demo_gate | tests_gate | evidence_target |
|---|--------------|--------------|------------|--------------------|-----------|----------------|
{{INTEGRATION_POINTS_ROWS}}

## GOAL 覆盖矩阵（计划期望）
| id | sn | primary_us | sc_ref | assigned_subplan |
|----|----|------------|--------|------------------|
{{GOAL_ROWS}}

## HITL / 风险 / KPI 约定
- HITL checkpoints: {{HITL_POINTS}}
- Risk recovery: {{RISK_RECOVERY_PLAN}}
- KPI plan (static): {{KPI_PLAN}}

## Dashboard 引用
- Dashboard: master/ExecSpecMasterDashboard.md
```
