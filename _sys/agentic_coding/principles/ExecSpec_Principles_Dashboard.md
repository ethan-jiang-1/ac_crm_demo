# ExecSpec_Principles_Dashboard.md

## §0 范围与目标（SCOPE_AND_GOAL）

- 范围：只管 `_exec_specs/_current/master/ExecSpecMasterDashboard.md` 的结构、字段口径与禁止项。
- 目标：Dashboard 是执行期状态 SSOT（Single Source of Truth）+ 最小证据索引；实时数据只集中在 `Progress Snapshot`。
- 原则：Append-only（只追加或更新当前状态字段，不回写历史）；纠错用新条目更正。

## §1 COMMON 共同条款（必须满足）（COMMON）

- COMMON = 统一口径，不分级别。

### §1.1 必须存在的板块（硬门禁）（REQUIRED_SECTIONS）

- `## Progress Snapshot`（唯一实时更新区）
- `## Inspection Summary`（用于 Gate 结论、巡检摘要、缺口清单）
- `## Runtime Variables（Session 4 控制面板）`（唯一运行期配置 SSOT；初始化后 `LOCKED`）

### §1.2 Progress Snapshot 最小字段（硬口径）（PROGRESS_SNAPSHOT_FIELDS）

每条追加记录至少包含：
- `Step/Phase/SubPlan/Round`
- `Status`（pending/in_progress/completed/blocked）
- `Evidence`（commit/PR/Evidence ID）
- `Next`（只给 1 个推荐动作）

建议（可选但推荐）：
- `Progress`（百分比）
- `Blocker`（短句）

**最小记录格式（推荐，可复制）**：
```markdown
### <Step/Phase/SubPlan/Round> — Status: <...>
Evidence: <COMMIT|PR|EVIDENCE_ID>; Next: <one-next>
```

### §1.3 证据策略（统一口径）（EVIDENCE_POLICY）

- Evidence 优先级：Git commit/PR 优先；否则 `Evidence ID + 证据指针 + 原因`。
- 若 `.git/` 存在但不可提交：必须写明原因，并给出唯一 Next（例如"请配置 git identity 后再做一次未提交变更收尾提交（如可提交）"）。

### §1.3.1 Evidence ID 格式规范（EVIDENCE_ID_FORMAT）

当 Git 不可用时，使用 Evidence ID 的格式规范：

**格式**: `EV-<YYYYMMDD>-<NNN>`
- `EV`: 固定前缀（Evidence）
- `<YYYYMMDD>`: 日期（例如：20260118）
- `<NNN>`: 当日序号（从 001 递增）

**示例**:
- `EV-20260118-001`: 2026年1月18日的第1个证据
- `EV-20260118-002`: 2026年1月18日的第2个证据

**证据指针要求**:
- 必须包含文件路径或截图路径
- 必须包含简短描述（1-2句话）
- 必须写明为何无法使用 Git（例如：无 .git/ 目录、未配置 identity）

**示例记录**:
```markdown
Evidence: EV-20260118-001
Pointer: _reports/subplan_01_completion_screenshot.png
Reason: 无 .git/ 目录（项目未初始化 Git）
Description: SubPlan 01 完成，测试通过，截图已保存
```

### §1.4 HITL 决策记录（如触发）（HITL_DECISION_RECORD）

- 位置：写入 Dashboard `Inspection Summary`（或其下的 `### HITL` 小节），并同步到 TODO/Triage（如存在）。
- 最小字段（硬口径）：
  - `Location`：`Step/Phase/SubPlan/Round`
  - `Facts`：必须带证据指针（文件路径/门禁结果/数字）
  - `Options`：只给 `A/B` 两项（A=推荐；禁止 3+ 选项菜单造成停顿）
  - `Decision`：选择 A 或 B + 理由（短句）
  - `Impact`：影响哪些 Gate/后续 Step/产物
  - `Next`：只给 1 个推荐动作（与 Progress Snapshot 的 Next 一致）

### §1.5 Integration Cadence 留痕（机械可判定）（INTEGRATION_CADENCE_AUDIT）

> 目的：让 Inspector (白无常) 能“低脑负担”确认是否存在可审阅的 cadence 决策与集成点编排入口。

- MasterPlan 提供 cadence 静态口径（见 `ExecSpec_Principles_MasterPlan.md` `§1.4（INTEGRATION_CADENCE_OUTPUT）`）；Dashboard 只做“留痕与证据指针”，不重写计划细节。
- 至少一次留痕位置（二选一，缺失则 Gate WARN，并登记 TODO）：
  - `Inspection Summary`：追加 1 行摘要，至少包含 `INTEGRATION_CADENCE_RECOMMENDATION` 的值与 MasterPlan 的 Evidence/引用指针
  - 或 `Progress Snapshot`：追加 1 条记录，明确本次 cadence 已确定（Evidence + Next）

### §1.6 Drift Convergence 留痕（并发 slice 触发）（DRIFT_CONVERGENCE_RECORD）

当存在并发 slice 或执行了 drift guard 时，必须在 Dashboard 留痕（优先 `Inspection Summary`，或 `Progress Snapshot`）：
- Evidence：指向 `_reports/_parallel_slice_drift_report_PHASE{N}.md`（或等效证据指针）
- Summary：包含总量与分类统计（Dependency/Layout/Decision）+ Critical 数量
- Next：进入集成前的唯一前置动作（例如“完成裁决并同步到 SSOT”）

**最小格式（推荐，可复制）**：
```markdown
### Drift Convergence (INTEGRATION_PHASE{N}) — Status: <pending|completed>
Evidence: _reports/_parallel_slice_drift_report_PHASE{N}.md
Summary:
  - Total: <N> drift items
  - Dependency: <N>, Layout: <N>, Decision: <N>
  - Critical: <N> (HITL)
Next: <Resolve + Sync SSOT before integration>
```

## §2 Runtime Variables（Session 4 控制面板）（RUNTIME_VARIABLES_PANEL）

- 必须存在：`## Runtime Variables（Session 4 控制面板）`
- 必须存在并可引用：`EFFECTIVE_POLICY`
- 初始化后必须标记为 `LOCKED`（避免执行期多处漂移）
- 键集合 = AICTXT `## Config Contract (Env Vars)` 表（含 `NO_DEDICATED_PORTS` Sentinel）。Dashboard 需要注明引用来源（Registry 定位的 AICTXT 宿主文件），并保持 Key/Meaning/Fail-fast 口径一致；若执行期想新增变量，必须先回到 AICTXT 更新，再由 Step 5/6 重建 Runtime Variables。
- SubPlan 的 `Runtime Variables Binding（Session 4）` 必须引用该处口径（禁止复制变量值到 SubPlan）

### §2.1 引用格式（REFERENCE_FORMAT）

SubPlan 中引用 Dashboard Runtime Variables 的推荐格式：

**方式 A（推荐）**: 使用明确的引用指针
```markdown
## Runtime Variables Binding（Session 4）

> SSOT: Dashboard `EFFECTIVE_POLICY`（禁止复制变量值）

Policy Actions Table:
| Policy Key | Action | Rationale |
|------------|--------|-----------|
| cadence | 见 Dashboard EFFECTIVE_POLICY.cadence | 集成节奏由 Dashboard 统一控制 |
| rigor | 见 Dashboard EFFECTIVE_POLICY.rigor | 门禁强度由 Dashboard 统一控制 |
```

**方式 B（可选）**: 使用相对路径引用
```markdown
见 `../../master/ExecSpecMasterDashboard.md` § Runtime Variables
```

**禁止方式**: 直接复制变量值
```markdown
❌ cadence: 3  # 禁止：这是复制，不是引用
```

## §3 必填板块（REQUIRED_SECTIONS）

> 说明：可按 spec/约束扩展，但不得移除以下板块。

- Progress Snapshot（唯一实时更新区）
- Runtime Variables（Session 4 控制面板）
- SubPlan 索引/追踪区（静态映射 + 引用 Progress Snapshot；按 WS 执行顺序排列）
- GOAL_STATUS（集中呈现 GOAL 的 assigned_subplan/status）

## §4 可运行示范留痕（Runnable Demo Evidence）（RUNNABLE_DEMO_EVIDENCE）

当 INFRASTRUCTURE / INTEGRATION_* 的“最小启动验证/可运行示范”通过时，Progress Snapshot 必须记录：
- 最小可复制的运行步骤（Run）
- 最小可观察信号（Observe）
- Evidence 指针（commit/PR/Evidence ID）
- Next（唯一推荐动作）

## §5 更新原则（强制顺序）（UPDATE_RULES）

- **更新顺序**：完成可验证产出 → 最小验证（若有）→ 固化证据（Git 优先）→ 更新 Progress Snapshot 引用证据 →（可选）同步 GOAL_STATUS 状态字段。
- **更新频率**：以 Round 结束或 Phase Gate 为单位；避免中途频繁改写；若被迫中断，用 `⏸️` 标记并写明阻塞与证据指针。
- **差异控制**：尽量小 diff；不重排表格、不大改格式；不回写历史（只更新“当前状态字段”或追加记录）。
- **计划变更**：写入 MasterPlan/SubPlan；Dashboard 只引用变更版本/证据，禁止在 Dashboard 内重写计划。

## §6 弱模型兜底约束（强制）（WEAK_MODEL_GUARDS）

- SubPlan 索引/追踪表的“Snapshot 引用/证据”列禁止出现 `<待...>` 一类占位符；统一写 `PS`（表示“见 Progress Snapshot”）或直接给出 Evidence 指针。
- SubPlan 总数/GOAL 总数必须与 MasterPlan 一致（先用文件系统校验，再回填表格数字；不要心算）。
- `WS` 序号必须与 MasterPlan 的 SubPlan 索引一致，从 `WS00` 起连续无缺号。

## §7 禁止项（PROHIBITIONS）

- 禁止新增“第二份实时状态文件”替代 Progress Snapshot（例如独立日志、独立 metrics 文件）。
- 禁止在 Dashboard 内重写 MasterPlan/SubPlan 的计划细节；Dashboard 只引用版本与证据。
- 禁止在非 Progress Snapshot 区域维护实时进度（避免多处回填）。

## §8 可选扩展（按 spec/约束）（OPTIONAL_EXTENSIONS）

- 可选扩展用于补充审计字段、统计字段、质量门禁摘要，但不得破坏 `Progress Snapshot` 的唯一实时区地位。
- 可选扩展必须与 spec/constraints 对齐，并标注 `[来源: ...]`。

### §8.1 可选字段（建议）（OPTIONAL_FIELDS_SUGGESTED）

- GOAL_STATUS 可扩展字段（便于协作与追溯，但不改变 Progress Snapshot 的 SSOT 地位）：
  - `upstream_us`（由 `VS.source_us` 推导）
  - `KPI`（只放摘要，不做长报告）
- SubPlan 索引/追踪表可扩展字段：
  - `coordination_refs` / `coordination_window`（如项目需要）

### §8.2 审计类可选字段（建议）（OPTIONAL_FIELDS_AUDIT）

- 可扩展审计字段：`traceability_ref`、`audit_batch`、`risk_close_rate`、`evidence_gaps`（摘要化，避免长叙事）。

## §9 Dashboard 模板骨架（SSOT，建议直接复制）（DASHBOARD_TEMPLATE_SKELETON）

> 说明：本模板是 Dashboard 的“最低可执行骨架”。可按 spec/约束扩展字段，但不得删除本骨架的必需板块。

```markdown
# ExecSpecMasterDashboard.md

## Progress Snapshot（唯一实时更新区）
### <Step/Phase/SubPlan/Round> — Status: <pending|in_progress|completed|blocked>
Evidence: <COMMIT|PR|EVIDENCE_ID>; Next: <one-next>

## Inspection Summary
- Gate A/B/C: PASS|FAIL (Evidence: <...>)
- Major gaps: {{GAPS}}
- TODO/Triage: {{TODO_REF}}

### Drift Convergence (INTEGRATION_PHASE{N}) — Status: <pending|completed>
Evidence: _reports/_parallel_slice_drift_report_PHASE{N}.md
Summary:
  - Total: <N> drift items
  - Dependency: <N>, Layout: <N>, Decision: <N>
  - Critical: <N> (HITL)
Next: <Resolve + Sync SSOT before integration>

## Runtime Variables（Session 4 控制面板）
> SSOT: 本节是 Session 4 的唯一运行期配置来源。MasterPlan/SubPlan 只引用，不复制变量值。
> 来源: Registry 指向的 AICTXT 宿主文件 § Config Contract (Env Vars)（若无专用端口请写 `NO_DEDICATED_PORTS` 说明“全部使用系统分配/外部配置”）
> LOCKED: true

### Resolution (computed; do not edit by hand)
- EFFECTIVE_POLICY:
  - cadence: <...>
  - rigor: <...>
  - coverage: <...>
  - deliverable: <...>

## SubPlan 索引/追踪（静态映射 + 引用 Progress Snapshot）
| WS | 文件 | 类型 | Phase | 预估 Round | 依赖（WS 清单/说明） | Snapshot 引用 |
|----|------|------|-------|------------|---------------------|---------------|
{{SUBPLAN_ROWS}}

## GOAL_STATUS
| id | sn | primary_us | sc_ref | assigned_subplan | status | notes |
|----|----|------------|--------|------------------|--------|-------|
{{GOAL_ROWS}}

## 里程碑 / TODO / Evidence（静态清单，更新引用 Progress Snapshot）
- {{MILESTONE_LIST}}
- {{TODO_LIST}}
- {{EVIDENCE_LIST}}
```
