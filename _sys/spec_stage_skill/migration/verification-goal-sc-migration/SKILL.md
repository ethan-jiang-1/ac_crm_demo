---
name: verification-goal-sc-migration
description: 旧项目迁移工具（Stage 3: VERIFICATION）：将 GOAL/SC 从聚合宿主迁移到 slice_dir（spec/verification/[slice_id]/goal.md + sc.md），并建立 GOAL.sc_ref 配对 SC（Scenario Collection）；legacy name: stage3-goal-sc-migration。
---

## verification-goal-sc-migration: 验证阶段 GOAL/SC（Scenario Collection）迁移

### 描述
面向旧项目（存在 `spec/verification/goal_breakdown*.md` 等旧宿主）进行硬迁移：

- GOAL：聚合宿主 → slice_dir + 固定文件名（`spec/verification/[slice_id]/goal.md`），且 **1 file ↔ 1 GOAL block**
- SC：聚合宿主 → slice_dir + 固定文件名（`spec/verification/[slice_id]/sc.md`），且 **1 file ↔ 1 SC block**（文件内包含多个 `### Scenario:`）
- 配对 SSOT：GOAL 的 Front Matter 必须包含 `sc_ref: SC-<SN>-<NNN>`（SC 不反向引用 GOAL）

### 适用场景
- 旧项目升级到 v81+ 的验证阶段新口径
- 需要将 GOAL/SC 结构改为“机械可校验、可追踪、可拆分并迭代”的文件系统目标态

### 输入
- `spec/verification/goal_breakdown*.md`（旧 GOAL 聚合宿主；迁移源）
- `spec/verification/verification_scenarios*.md` 或 `spec/verification/*/sc.md`（旧 SC 宿主；可能为单文件或多文件）
- `spec/spec_artifacts_registry.md`（如存在；用于登记/最大序号参考）
- `spec/spec_dashboard.md`（如存在；仅用于验证阶段状态/计数快照）

### 输出
- 新权威宿主形态：
  - `spec/verification/[slice_id]/goal.md`
  - `spec/verification/[slice_id]/sc.md`

> 推荐 `[slice_id]`：使用可读且稳定的 token（例如 `auth_001_user_login`），
> `name_token` 至少 2 个语义词；禁止过短命名、`_partN` 与 `*_core/_main/_all` 聚合误读。
- 迁移报告（低噪音；不污染权威输入）：
  - `{项目根目录}/_reports/_stage3_goal_sc_migration_report.md`

### 执行策略（声明式；跨平台）

#### Step 0: 安全边界
- 本 Skill 只允许修改 `spec/` 下文档与登记类元数据；禁止写任何项目代码。
- 所有临时分析与迁移日志必须写入 `{项目根目录}/_reports/`，文件名以 `_` 开头（UPIR）。

#### Step 1: 识别是否需要迁移
- 若项目不存在 `spec/verification/goal_breakdown*.md`：
  - 输出报告：说明“未发现旧宿主；无需迁移”。
  - 结束。

#### Step 2: 提取旧 GOAL block 清单并确定 SN/NNN 分配
- 从旧 `goal_breakdown*.md` 中按出现顺序提取每个 GOAL block 的：
  - `SN`
  - GOAL 标题/简述（用于 `[slice_id]` 的语义尾部）
  - `source_vs`（如存在）
- 对每个 `SN` 建立连续 `<NNN>` 序列：`001,002,003...`（按出现顺序）。
- 配对规则：同一 `SN` 内，GOAL.id / SC.id / `primary_us` 的 `<SN>-<NNN>` 必须一致；GOAL 通过 `sc_ref` 指向配对 SC。

#### Step 3: 生成新的 GOAL 文件（1 file ↔ 1 block）
对每个 GOAL：
- 生成：`spec/verification/[slice_id]/goal.md`
- 文件内保留原 GOAL 信息（字段深度以项目 Level Authority 为准）
- 必须新增 GOAL Front Matter 字段 `sc_ref: SC-<SN>-<NNN>`：

`sc_ref: SC-<SN>-<NNN>`

#### Step 4: 生成/迁移新的 SC 文件（Scenario Collection）
对每个 `<SN>-<NNN>`：
- 生成/迁移：`spec/verification/[slice_id]/sc.md`
- 汇入与该 GOAL 配对的 BDD 场景，允许多个子场景。
- 最小结构门禁（必须满足）：
  - `## Scenarios`
  - ≥ 1 个 `### Scenario:`
  - 每个 Scenario ≥ 1 行 Given / When / Then
  - 建议补充 `## Coverage (AC/DoD → Scenario)`（验收检查点 → Scenario 映射；覆盖完整性优先于固定数量）

#### Step 5: 清退旧宿主（硬切换）
- 将 `spec/verification/goal_breakdown*.md` 移入 `spec/_verification_archive_<ARCHIVE_KEY>/`（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`；推荐保留历史）
- 迁移完成态：`spec/verification/` 根目录下不再存在 `goal_breakdown*.md`

#### Step 6: 登记与验收
- 更新 `spec/spec_artifacts_registry.md`（如项目使用该登记）：
  - 新增 GOAL/SC 文件登记
  - 更新最大序号（按 SN 维度）
- 更新 `spec/spec_dashboard.md`（如项目使用该 dashboard）：
  - 仅标记验证阶段状态/计数快照（不写 Now/Next/Evidence）
- 生成迁移报告到 `{项目根目录}/_reports/_stage3_goal_sc_migration_report.md`，报告必须包含：
  - 迁移前发现的旧文件清单
  - 迁移后生成的新文件清单（按 SN/NNN）
  - 固定槽位检查结果（是否每个 GOAL 唯一命中）
  - SC 最小结构门禁检查结果
  - 未能自动迁移/需要 HITL 的疑点清单

### 验收标准
- `spec/verification/*/goal.md` 与 `spec/verification/*/sc.md` 均满足“1 file ↔ 1 block”。
- 每个 GOAL 文件逐字命中且仅命中一次：`sc_ref: SC-<SN>-<NNN>`。
- 每个 SC 文件满足最小结构门禁。
- `goal_breakdown*.md` 在权威输入范围内清零（已归档或删除）。
