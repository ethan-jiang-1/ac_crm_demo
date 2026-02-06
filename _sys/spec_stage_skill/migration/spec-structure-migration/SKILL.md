---
name: spec-structure-migration
description: 迁移工具（CROSS_MAJOR）：把过分老的 `spec/` 结构与 artifact 口径迁移到新结构（先建 staging 目标态，再 HITL 切换；全程可回滚、可复扫）。
---

# Spec Structure Migration（spec/ 结构迁移）

> **Scope**: MIGRATION — migrate `spec/` artifacts to the current ASF structure
>
> **风险等级**: HIGH（会移动/归档旧 spec 文件；建议先在 Git 中完成一次快照或打 tag）

## 1. 目标

解决“旧项目的 `spec/` 结构过老、artifact 定义差异大”导致的迁移困难：

- 把 `spec/` 迁移到“新口径的最小可持续结构”（可继续迭代，不要求一次完美重写内容）
- 保留旧内容的可追溯与可回滚路径
- 迁移后能够被后续 requirements/design/verification/ExecSpec 工具稳定消费（结构先对齐）

## 2. 约束边界（必须遵守）

- **默认不直接覆盖** 既有 `spec/`：先生成 staging 目标态，再 HITL 切换。
- 所有归档键使用 `ARCHIVE_KEY = YYYYMMDD_HHMM`（SSOT 见 `../../../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。
- 迁移过程日志与报告写入 `{项目根目录}/_reports/`，文件名以 `_` 开头（UPIR）。
- 不写项目代码（只动文档与登记类元数据）。

## 3. 输入（可能存在）

- 旧 `spec/` 下的需求/设计/验证文档（结构可能不符合当前目录与命名约定）
- `spec/spec_artifacts_registry.md`（如存在）
- `spec/spec_dashboard.md`（如存在）

## 4. 输出（目标态）

- 新 `spec/` 最小结构（示例）：
  - `spec/spec_variables.md`
  - `spec/spec_dashboard.md`
  - `spec/spec_artifacts_registry.md`
  - `spec/requirements/`
  - `spec/design/`
  - `spec/verification/`
  - `spec/_verification_archive_<ARCHIVE_KEY>/`（如迁移涉及旧验证宿主）
- 迁移报告：
  - `{项目根目录}/_reports/_spec_structure_migration_{ARCHIVE_KEY}.md`

## 5. 执行策略（声明式；可靠优先）

### Step 0: HITL 参数确认（必须）

逐条确认：
1. `{SPEC_PRJ_ROOT_DIR}`（目标项目根目录）
2. 是否允许创建 staging 目录：`spec/_migration_staging_<ARCHIVE_KEY>/`
3. 旧 spec 的归档策略：`归档（默认）` 或 `删除（不推荐）`

### Step 1: Preflight（识别旧口径，不动手）

输出到报告（不做任何写操作）：

- 生成 `ARCHIVE_KEY = YYYYMMDD_HHMM`
- 扫描并列出“旧结构特征”：
  - 是否存在 `spec/verification/goal_breakdown*.md`
  - 是否存在 `spec/verification/verification_scenarios*.md`
  - 是否存在 `spec/requirements*`、`spec/design*` 的旧命名或聚合宿主
  - 是否存在 `spec/spec_artifacts_registry.md` 与 `spec/spec_dashboard.md`
- 列出将要迁移/移动/归档的文件清单（只列清单）
- 给出“迁移目标态摘要”（新结构 + 最小门禁）
- 给出“需要 HITL 的歧义点”（例如：旧文件内容到底属于 requirements 还是 design）

### Step 2: 创建 staging 目标态（影子结构）

在 `spec/_migration_staging_<ARCHIVE_KEY>/` 下创建新结构骨架：

- `spec_variables.md` / `spec_dashboard.md` / `spec_artifacts_registry.md`（元数据三件套；按最新模板重建）
- `requirements/`
- `design/`
- （可选）`verification/`（建议由独立 Skill 处理，见 Step 3）

> 纪律：此阶段优先重建“元数据三件套 + 目录骨架”；不搬运旧正文内容，避免误覆盖。

元数据三件套的模板来源（二选一，取存在者）：
- `{SPEC_PRJ_ROOT_DIR}/_sys/spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` / `CRAFT_METADATA_DASHBOARD.md` / `CRAFT_METADATA_REGISTRY.md`
- `{SPEC_PRJ_ROOT_DIR}/_sys/AGENTIC_SPEC_FORGE/spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` / `CRAFT_METADATA_DASHBOARD.md` / `CRAFT_METADATA_REGISTRY.md`

重建口径：逐行复制模板 code block，仅替换占位符（禁止自创结构；与脚手架生成期一致）。

### Step 3: 分阶段迁移（优先解决结构可用性）

1) **Verification 迁移（优先；就地迁移，避免 staging 与路径不一致）**
- 若发现旧验证宿主（如 `spec/verification/goal_breakdown*.md`）：先执行 migration skill：`verification-goal-sc-migration`
  - 要求：整次迁移使用同一个 `ARCHIVE_KEY`（与本 Skill 的 `ARCHIVE_KEY` 对齐）
  - 结果：`spec/verification/` 变为 slice_dir 形态（每个 slice 有 `goal.md` + `sc.md`），旧宿主归档到 `spec/_verification_archive_<ARCHIVE_KEY>/`
- 若未发现旧验证宿主：跳过本步（Verification 视为无需结构迁移）

2) **Requirements / Design 迁移（保守策略）**
- 将旧文件按“最小正确归类”搬运到：
  - `spec/_migration_staging_<ARCHIVE_KEY>/requirements/`
  - `spec/_migration_staging_<ARCHIVE_KEY>/design/`
- 对“artifact 定义差异”采取保守处理：
  - 不强制重写旧内容，只补充最小标识（标题/结构）以便后续继续推敲
  - 明确记录“未能自动归类/需人工裁决”的文件与原因

### Step 4: HITL 切换（staging → 权威 spec/）

在用户明确确认后执行：

1) 备份旧 spec（可回滚）：
- 创建归档目录：`{SPEC_PRJ_ROOT_DIR}/spec/_archive_<ARCHIVE_KEY>/_legacy_spec/`
- 将“旧 spec 根目录内容”移入归档目录（而不是移动 `spec/` 目录本身）：
  - 迁移策略：移动 `spec/*` → `spec/_archive_<ARCHIVE_KEY>/_legacy_spec/`
  - 排除：`spec/_archive_<ARCHIVE_KEY>/`（本次刚创建）、`spec/_verification_archive_*/`（既有迭代归档，默认只读保留）、
    `spec/_migration_staging_<ARCHIVE_KEY>/`（本次 staging）、`spec/verification/`（若已在 Step 3 就地迁移，则保留为权威）

2) 置换：
- 将 `spec/_migration_staging_<ARCHIVE_KEY>/` 下的元数据与目录移动到 `spec/` 根目录：
  - `spec_variables.md` / `spec_dashboard.md` / `spec_artifacts_registry.md`
  - `requirements/` / `design/` / （可选）`verification/`
  作为新的权威输入面（staging 目录可保留或删除，按 HITL 决定）。

### Step 5: 复扫门禁（最低）

- Verification：
  - 每个 `spec/verification/*/goal.md` 都包含唯一 `sc_ref`
  - 每个 `spec/verification/*/sc.md` 满足最小结构门禁（`## Scenarios` + 至少 1 个 Given/When/Then）
- Requirements/Design：
  - 文件存在于正确目录；无明显聚合宿主残留（以项目约束为准）

## 6. 输出（必须）

- 在对话中回显：
  - `{SPEC_PRJ_ROOT_DIR}`
  - `{ARCHIVE_KEY}`
  - staging 路径
  - 归档路径
  - 迁移后结构摘要 + 复扫结果（PASS/FAIL + 唯一 Next）
- 报告落盘（UPIR）：
  - `{项目根目录}/_reports/_spec_structure_migration_{ARCHIVE_KEY}.md`
