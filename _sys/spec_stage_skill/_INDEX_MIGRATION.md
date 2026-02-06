# _INDEX_MIGRATION.md - Migration Skills（迁移 Skill 索引）

> ⚠️ 迁移类 Skill：高风险、低频、强 HITL；默认不自动触发，必须显式执行。
>
> 主动加载入口（操纵器）：`../_SPEC_MIGRATION.md`

## 分类（建议）

- **CROSS_MAJOR**：老项目/旧口径 → 新口径（一次性迁移到目标态）
- **INTRA_MAJOR**：同大版本内逐个迁移点收口（可分批、可回滚）

## Catalog（SSOT）

| Skill 名称 | Migration Type | Stage | 用途 | 路径 |
|---|---|---|---|---|
| `verification-goal-sc-migration` | `CROSS_MAJOR` | VERIFICATION (Stage 3) | GOAL/SC 聚合宿主 → slice_dir + 固定文件名，并补齐 `sc_ref` | `migration/verification-goal-sc-migration/SKILL.md` |
| `sys-asf-framework-refresh` | `CROSS_MAJOR` | N/A (SYS) | 刷新现成项目 `_sys/AGENTIC_SPEC_FORGE/` 框架目录（5 dirs 整体替换） | `migration/sys-asf-framework-refresh/SKILL.md` |
| `sys-entry-manuals-regenerate` | `INTRA_MAJOR` | N/A (SYS) | 重生 `_sys/ENTRY_*` 入口文件（Refine* + Build ExecSpec），对齐最新模板与入口协议 | `migration/sys-entry-manuals-regenerate/SKILL.md` |
| `spec-structure-migration` | `CROSS_MAJOR` | N/A (SPEC) | 过分老的 `spec/` 结构迁移到新口径（staging → HITL 切换 → 复扫） | `migration/spec-structure-migration/SKILL.md` |
