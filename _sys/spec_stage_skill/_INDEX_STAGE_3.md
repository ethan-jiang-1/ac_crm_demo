<!-- _INDEX_STAGE_3.md - 验证阶段可用 Skill（按 WORKFLOW_STEP_5 Task 组织） -->

## 验证（VERIFICATION） Skill - 12个核心Skill

### 按 WORKFLOW_STEP_5 Task 分组（推荐使用流程）

#### Task S5-1: 困惑解决

| Skill | 描述 | 优先级 | 路径 |
|-------|------|--------|------|
| **confusion-helper-verification** | VERIFICATION 阶段智能解惑助手（自动识别困惑类型并提供人话指导） | **P0** ⭐ | `verification/confusion-helper-verification/SKILL.md` |

#### Task S5-2: 验证文档创建（AICTXT/GOAL/SC 等）

| Skill | 描述 | 优先级 | 路径 |
|-------|------|--------|------|
| **goal-sc-coverage-check** | 检查VS→GOAL→SC覆盖完整性 | **P0** ⭐ | `verification/goal-sc-coverage-check/SKILL.md` |
| **bdd-scenario-quality-check** | 检查BDD场景格式规范性 | **P0** ⭐ | `verification/bdd-scenario-quality-check/SKILL.md` |
| **goal-granularity-check** | 确保GOAL粒度合理 | **P2** | `verification/goal-granularity-check/SKILL.md` |
| **test-pyramid-advisor** | 分析unit/integration/e2e分配比例 | **P0** ⭐ | `verification/test-pyramid-advisor/SKILL.md` |
| **security-test-generator** | 生成安全测试场景（L3）| **P0** ⭐ | `verification/security-test-generator/SKILL.md` |
| **performance-test-generator** | 生成性能KPI和测试场景（L3）| **P0** ⭐ | `verification/performance-test-generator/SKILL.md` |
| **goal-sequencer** | 验证代码构建顺序和关键路径 | **P0** ⭐ | `verification/goal-sequencer/SKILL.md` |
| **aictxt-curator** | 生成、维护、修剪AI上下文 | **P1** | `verification/aictxt-curator/SKILL.md` |
| **mock-contract-advisor** | Mock/Stub契约设计（L2/L3）| **P1** | `verification/mock-contract-advisor/SKILL.md` |
| **project-structure-validator** | 验证模块化分解可行性 | **P1** | `verification/project-structure-validator/SKILL.md` |
| **verification-goal-sc-migration** | 旧项目迁移（Stage 3: VERIFICATION）：GOAL/SC 新宿主族（Scenario Collection） | **P2** | `migration/verification-goal-sc-migration/SKILL.md` |

#### Task S5-3: Self-Reflection（质量检查）

| Skill | 描述 | 优先级 | 路径 |
|-------|------|--------|------|
| **goal-traceability-validator** | 验证GOAL source_vs追溯链 | **P1** | `verification/goal-traceability-validator/SKILL.md` |
| **registry-consistency-check** | 审计artifact注册一致性 | **P1** | `verification/registry-consistency-check/SKILL.md` |
| **ssot-consistency-audit** | SSOT一致性审计（registry ↔ files ↔ dashboard） | **P1** | `common/ssot-consistency-audit/SKILL.md` |

#### Task S5-5: CONSTRAINT 验收前

| Skill | 描述 | 用途 | 路径 |
|-------|------|------|------|
| 上述所有Skill | 验收预检 | 避免验收失败 | - |

---

## 通用 Skill 🌟 优先推荐

| Skill | 用途 | 路径 |
|-------|------|------|
| markdown-document-quality-check | 文档质量检查 | `common/markdown-document-quality-check/SKILL.md` |
| ssot-consistency-audit | SSOT一致性审计（registry ↔ files ↔ dashboard） | `common/ssot-consistency-audit/SKILL.md` |

---

## 迁移（Migration）

- 主动加载入口（操纵器）：`../_SPEC_MIGRATION.md`
- 迁移 Skill 索引（SSOT）：`_INDEX_MIGRATION.md`

---

## 历史（已删除）

**下列 SKILL 已删除（与 WORKFLOW_STEP_5 重叠）：**
- ~~test-strategy~~ → 被 CRAFT 和新 test-pyramid-advisor 替代
- ~~bdd-scenario~~ → WORKFLOW_STEP_5 已覆盖
- ~~task-breakdown~~ → WORKFLOW_STEP_5 已覆盖
- ~~test-pyramid~~ → 被 test-pyramid-advisor 替代
- ~~milestone-planning~~ → 被 goal-sequencer 替代

---

🤖 **触发方式**: 见 `_AUTO_SKILL_LOADER.md`（显式命令 + 语义匹配）
📂 **路径解释**: 表格中的 `路径` 为相对路径，以本文件所在目录为根
⭐ **P0 优先级**: 3个Agent共识，防止验收失败，强烈推荐
✅ **共识度来源**: VERIFICATION_SKILL_CONSENSUS_ANALYSIS.md
