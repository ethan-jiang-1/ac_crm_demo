# ExecSpec_Principles_Index.md

## §0 目的与定位

- 本组 `ExecSpec_Principles_*.md` 是 ExecSpec 产物的 **SSOT（权威口径）**。
- **黑无常（Builder）**：编译期生成 ExecSpec 产物时，模板/门禁口径应以本组宪章为准（避免两处维护）。
- **白无常（Inspector）**：编译完成后复检 ExecSpec 产物，判定 PASS/FAIL 与允许的机械修补范围，以本组宪章为准。
- **术语说明**：黑白无常机制里，黑无常=Build（Builder），白无常=Inspect（Inspector）。
- **术语说明**：COMMON = 统一口径，不分级别。
- **权威落点**：执行期状态 SSOT 仍是 Dashboard 的 `Progress Snapshot`；宪章只定义“口径与门禁”，不承载状态。
- **总原则**：Session 3/4 只消化 spec/constraints/AICTXT 的真实内容，不基于元数据分叉。
- **等级中立（Session 3+）**：L1/L2/L3 仅用于 Session 1/2 生成 spec；进入 Session 3（Step 0）起即视为“读掉等级差异”。任何 L1/L2/L3 口径不得驱动分叉/门禁/裁剪；若门禁仅存在于“等级标签”而非 spec/constraints/AICTXT 实体内容，必须标记 `SPEC_GAP` 并请求补齐来源。
- **配套执行协议（非宪章）**：`Inspect_ExecSpec_Post_Build.md` 是白无常执行入口（Post-Compile Gate + Session 4 Preflight），但其判定口径仍必须以本组宪章为准。
- **模板层**：`templates/` 仅提供结构骨架，必须完整覆盖宪章 `§2.2` 与 `§4` 的必需标题/协议槽位；口径变更先改宪章再同步模板；Inspector 不读取模板。

## §1 文件清单与职责边界（6+2）

- `ExecSpec_Principles_SubPlan_Slice.md`：只管 `_subplans_slices/<slice_id>/exec_spec_sub_plan.md`（`exec_evidence.md` 由 Constraints 约束）
- `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md`：只管 `_subplans_non_slice/ExecSpecSubPlan_{NN}_INFRASTRUCTURE.md`
- `ExecSpec_Principles_SubPlan_NonSlice_Integration.md`：只管 `_subplans_non_slice/ExecSpecSubPlan_{NN}_INTEGRATION_PHASE{N}.md` 与 `ExecSpecSubPlan_{NN}_INTEGRATION_FINAL.md`
- `ExecSpec_Principles_MasterPlan.md`：只管 `_exec_specs/_current/master/ExecSpecMasterPlan.md`
- `ExecSpec_Principles_Dashboard.md`：只管 `_exec_specs/_current/master/ExecSpecMasterDashboard.md`
- `ExecSpec_Principles_Constraints.md`：只管 `_exec_specs/_current/master/ExecSpecMasterConstraints.md`
- `ExecSpec_Principles_Index.md`（本文件，可选但推荐）：只做导航、边界与冲突消解入口
- `Inspect_ExecSpec_Post_Build.md`（配套执行协议）：只管"复检算法/允许的最小修补/写回 Dashboard 口径"；不改写宪章规则本体

## §2 引用原则与依赖方向（防循环依赖）

### §2.1 允许的“最小引用”（只引用槽位/字段/格式）

- SubPlan → Dashboard：SubPlan 的启动/完结协议需要写回 Dashboard，可引用 Dashboard 宪章的写回字段与格式口径。
- SubPlan → MasterPlan：SubPlan 的序号/索引需要与 MasterPlan 对齐，可引用 MasterPlan 宪章的索引口径与命名规则。
- MasterPlan → SubPlan：MasterPlan 声明 GOAL 映射与 SubPlan 类型划分时，可引用 SubPlan 宪章的命名规则（例如 `GOAL-*`/`INTEGRATION_*`）。
- Inspector (白无常) → 全部：Inspector (白无常) 只读全部 Principles 做判定，不依赖 Builder 文案。

### §2.2 禁止模式

- 禁止循环引用：若出现“你引用我、我引用你”，必须回到本文件调整边界或抽取共同口径到本文件的“冲突消解规则”。
- 禁止通过引用对方“内容细节”来变相复制规则：只允许引用槽位标签/字段口径/格式，不引用实现细节或大段模板。
- 禁止 Builder ↔ Inspector 相互依赖：两者应完全互不引用；共同依赖仅允许是本组 `ExecSpec_Principles_*.md`（防“Inspector (白无常) 被 Builder (黑无常) 教会作弊”）。

## §3 额外要求处理规则（SPEC/Constraints/AICTXT）

- 本组宪章只定义“必需口径”。任何额外门禁/字段要求，以 spec/constraints/AICTXT 为准并直接并入对应条款。
- 禁止把额外要求放到“待补齐/占位”；必须落盘并标注来源（`[来源: ...]`）。
- 若本组宪章缺少细化条款，以 spec/constraints/AICTXT 为 SSOT 自行补写，并在 Dashboard 留痕来源。

## §4 Legacy Builder → Principles 映射表（迁移用）

> 目的：用于迁移/对照（历史 Builder 文案 → SSOT 落点），避免“口径缺失/引用错误”。SSOT 以 Principles 为准。

### §4.1 映射表（骨架）

| Builder 口径/清单项 | Legacy Builder anchor | SSOT 落点（Principles） | 备注 |
|---|---|---|---|
| SubPlan 命名与类型识别 | `Build_Exec_Spec_Plans.md` §11.1 | `ExecSpec_Principles_SubPlan_Slice.md` §2.1 / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2.1 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2.1 |  |
| SubPlan 标准结构与顺序 | `Build_Exec_Spec_Plans.md` §11.2 + Step 8“模板硬要求” | `ExecSpec_Principles_SubPlan_Slice.md` §2.2 / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2.2 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2.2 |  |
| SubPlan 模板索引（可复制） | `Build_Exec_Spec_Plans.md` §11.4 | `ExecSpec_Principles_SubPlan_Slice.md` §9（TEMPLATE_INDEX） / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §9（TEMPLATE_INDEX） / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §9（TEMPLATE_INDEX） | Builder 只引用，不再内嵌长模板 |
| SubPlan Evidence 口径（Git/非Git） | `Build_Exec_Spec_Plans.md` §11.2/§11.4 | `ExecSpec_Principles_SubPlan_Slice.md` §2.3 / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2.3 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2.3 |  |
| SubPlan 禁止完成态宣告 | `Build_Exec_Spec_Plans.md` §11.2/Step 8（禁止完成态检索） | `ExecSpec_Principles_SubPlan_Slice.md` §2.4 / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2.4 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2.4 |  |
| SubPlan Runnable Demo Gate（Run/Observe/Evidence） | `Build_Exec_Spec_Plans.md` §11.2 | `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §3 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §3（slice 若适用见 `ExecSpec_Principles_SubPlan_Slice.md` §3） |  |
| SubPlan Start 协议（Git 预检 + Dashboard Start） | `Build_Exec_Spec_Plans.md` §11.4（SUBPLAN_START_PROTOCOL） | `ExecSpec_Principles_SubPlan_Slice.md` §4.1 / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §4.1 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §4.1 |  |
| SubPlan Completion 协议（Dashboard/Tests/Evidence/Next） | `Build_Exec_Spec_Plans.md` §11.4（SUBPLAN_COMPLETION_PROTOCOL） | `ExecSpec_Principles_SubPlan_Slice.md` §4.2 / `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §4.2 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §4.2 | Phase 2 需让 Builder 输出槽位标签 `DASHBOARD_UPDATE:`/`TESTS:`/`EVIDENCE:`/`NEXT:` |
| Step 8 门禁：占位符清零/禁止完成态/结构一致性/Trace Contract | `Build_Exec_Spec_Plans.md` Step 8（交付门禁检查 1~7） | `ExecSpec_Principles_SubPlan_Slice.md` §2/§10 + `ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2/§10 + `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2/§10 + `ExecSpec_Principles_Dashboard.md` §1/§4 |  |
| MasterPlan 静态性原则 | `Build_Exec_Spec_Plans.md` §10 | `ExecSpec_Principles_MasterPlan.md` §1.1 |  |
| MasterPlan SubPlan 索引表格式 | `Build_Exec_Spec_Plans.md` §10（模板节选） | `ExecSpec_Principles_MasterPlan.md` §1.2 |  |
| MasterPlan GOAL 覆盖矩阵格式 | `Build_Exec_Spec_Plans.md` §10（模板节选） | `ExecSpec_Principles_MasterPlan.md` §1.2 |  |
| MasterPlan 数量一致性门禁 | `Build_Exec_Spec_Plans.md` §10（数量一致性） + Step 9/10 | `ExecSpec_Principles_MasterPlan.md` §1.3 |  |
| MasterPlan Integration Cadence 输出（机械判定） | `Build_Exec_Spec_Plans.md` §5.3/§5.4（集成节点与 cadence） | `ExecSpec_Principles_MasterPlan.md` §1.4 | 统一以 `INTEGRATION_POINTS_TABLE` 为静态口径 |
| MasterPlan 模板骨架（可复制） | `Build_Exec_Spec_Plans.md` §10 | `ExecSpec_Principles_MasterPlan.md` §5 | Builder 只引用，不再内嵌模板 |
| Dashboard 两小节硬门禁 | `Build_Exec_Spec_Plans.md` §13.1 + Step 10/11 | `ExecSpec_Principles_Dashboard.md` §1.1 |  |
| Dashboard Progress Snapshot 最小字段 | `Build_Exec_Spec_Plans.md` §0.2.1 | `ExecSpec_Principles_Dashboard.md` §1.2 |  |
| Dashboard 证据策略与 Runnable Demo 留痕 | `Build_Exec_Spec_Plans.md` §13.2 | `ExecSpec_Principles_Dashboard.md` §1.3/§4 |  |
| Dashboard Integration Cadence 留痕（审计入口） | `Build_Exec_Spec_Plans.md` §5.3/§5.4（写入 Dashboard 依据） | `ExecSpec_Principles_Dashboard.md` §1.5 | Dashboard 只留痕与证据指针，不重写计划细节 |
| Dashboard Runtime Variables（EFFECTIVE_POLICY + LOCKED） | `Build_Exec_Spec_Plans.md` Step 6/§13 | `ExecSpec_Principles_Dashboard.md` §2 |  |
| Dashboard 模板骨架（可复制） | `Build_Exec_Spec_Plans.md` §13 | `ExecSpec_Principles_Dashboard.md` §9（DASHBOARD_TEMPLATE_SKELETON） | Builder 只引用，不再内嵌模板 |
| Constraints：权威位置与 N+3 边界 | `Build_Exec_Spec_Plans.md` 开头约束 + §12 | `ExecSpec_Principles_Constraints.md` §1.1 |  |
| Constraints：编译期 Scope Guard | `Build_Exec_Spec_Plans.md` 文档边界说明 | `ExecSpec_Principles_Constraints.md` §1.3 |  |
| Constraints：Config Contract（非敏感） | `Build_Exec_Spec_Plans.md` Step 5（AICTXT Extract/Config Contract） | `ExecSpec_Principles_Constraints.md` §3 |  |
| Constraints 模板骨架（可复制） | `Build_Exec_Spec_Plans.md` §12 | `ExecSpec_Principles_Constraints.md` §5（CONSTRAINTS_TEMPLATE_SKELETON） | Builder 只引用，不再内嵌模板 |

### §4.2 完整性验收

- Builder 中出现的每一类“口径清单型内容”，在本表中都必须有映射行。
- 映射到的 SSOT 小节必须存在，且内容不弱于 Builder 口径。
- 若出现新增口径：必须在 SSOT 中写明新增原因（例如：为 Inspector (白无常) 机械判定引入槽位标签）。

## §5 Post-Compile Gate 与 Preflight（执行协议导航）

> 说明：本节只做导航，不定义新口径；判定口径仍以本组 Principles 为准。

- Post-Compile 白无常 Gate（Session 3 结束后全量复检；黑白无常机制：黑无常=Build，白无常=Inspect）：见 `Inspect_ExecSpec_Post_Build.md` `§4` 与 `§5`
- Session 4 Start/Resume Preflight（入口兜底门禁）：见 `Inspect_ExecSpec_Post_Build.md` `§7`

## §6 术语表（Glossary）

> 目的：集中定义关键术语，避免用户在多个 Principles 文件中查找。

### §6.1 编号体系（Numbering System）

- **WS（Work Sequence）**: 全局执行序号，格式 `WS00/WS01/...`，从 `WS00` 起连续无缺号，表格行顺序即执行顺序（见 `ExecSpec_Principles_MasterPlan.md` §1.4.1）
- **{NN}（non-slice 文件编号）**: `ExecSpecSubPlan_{NN}_*.md` 的序号，从 `00` 起连续无缺号，仅保证非 slice 文件自身连续，不代表全局执行顺序（见 `ExecSpec_Principles_MasterPlan.md` §1.4.1）
- **{N}（集成检查点编号）**: `INTEGRATION_PHASE{N}` 的序号，从 `1` 递增，不是 Phase 编号，不是 WS 序号，不是文件编号 NN（见 `ExecSpec_Principles_MasterPlan.md` §1.4.2）

### §6.2 标识符（Identifiers）

- **slice_id**: slice 的唯一标识符，格式 `GOAL-<SN>-<NNN>`，目录名 `_subplans_slices/<slice_id>/` 必须与对应 GOAL 的 `id` 字段一致（见 `ExecSpec_Principles_SubPlan_Slice.md` §2.1）
- **GOAL id**: GOAL 的唯一标识符，格式 `GOAL-<SN>-<NNN>`，其中 SN 不为空（见 `ExecSpec_Principles_Constraints.md` §1.2）

### §6.3 黑白无常机制（Builder/Inspector）

- **黑无常（Builder）**: 编译期生成 ExecSpec 产物的工具，按 `Build_Exec_Spec_Plans.md` 执行
- **白无常（Inspector）**: 编译完成后复检 ExecSpec 产物的工具，按 `Inspect_ExecSpec_Post_Build.md` 执行
- **SSOT（Single Source of Truth）**: 唯一权威来源，Principles 是口径 SSOT，Dashboard `Progress Snapshot` 是状态 SSOT

### §6.4 GOAL_COVERAGE 字段差异（SubPlan 类型相关）

不同类型的 SubPlan 使用不同的 GOAL_COVERAGE 字段，反映其与 GOAL 的绑定关系：

**Slice SubPlan**（单一 GOAL 绑定）:
- 使用字段：`primary_us`, `source_us`, `sc_ref`
- 可选字段：`source_vs`
- 原因：每个 slice 绑定到唯一的 GOAL，有明确的主 US 和来源 US
- 见：`ExecSpec_Principles_SubPlan_Slice.md` §2.2

**Non-Slice SubPlan**（多 GOAL 关联）:
- 使用字段：`related_goal`, `related_vs`
- 可选字段：`related_us`, `related_sc`
- 原因：Infrastructure 和 Integration 支持多个 GOAL，使用集合形式表达关联
- 见：`ExecSpec_Principles_SubPlan_NonSlice_Infrastructure.md` §2.2 / `ExecSpec_Principles_SubPlan_NonSlice_Integration.md` §2.2
