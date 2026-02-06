<!-- verification/_INDEX.md - 验证阶段 Skill 索引（共识度分层） -->

## Tier 1: P0 - 3个Agent共识（100%） - 防止验收失败

| # | Skill | 描述 | 路径 |
|---|-------|------|------|
| 1 | goal-sc-coverage-check | 检查VS→GOAL→SC覆盖完整性 | `verification/goal-sc-coverage-check/SKILL.md` |
| 2 | bdd-scenario-quality-check | 检查BDD场景格式规范性和完整性 | `verification/bdd-scenario-quality-check/SKILL.md` |
| 3 | test-pyramid-advisor | 分析unit/integration/e2e测试分配比例 | `verification/test-pyramid-advisor/SKILL.md` |
| 4 | security-test-generator | 基于NFR生成STRIDE/OWASP测试场景（L3） | `verification/security-test-generator/SKILL.md` |
| 5 | performance-test-generator | 基于NFR生成性能KPI和测试场景（L3） | `verification/performance-test-generator/SKILL.md` |
| 6 | goal-sequencer | 验证代码构建顺序和依赖关键路径分析 | `verification/goal-sequencer/SKILL.md` |

## Tier 2: P1 - 2个Agent共识（67%） - 提升质量与效率

| # | Skill | 描述 | 路径 |
|---|-------|------|------|
| 7 | goal-traceability-validator | 验证GOAL的source_vs追溯链完整性 | `verification/goal-traceability-validator/SKILL.md` |
| 8 | aictxt-curator | 生成、维护、修剪AI上下文文档 | `verification/aictxt-curator/SKILL.md` |
| 9 | registry-consistency-check | 审计artifact注册表的Stage 3一致性 | `verification/registry-consistency-check/SKILL.md` |
| 10 | mock-contract-advisor | 生成Mock/Stub契约设计和检查清单 | `verification/mock-contract-advisor/SKILL.md` |
| 13 | project-structure-validator | 压力测试模块化分解的可行性和独立性 | `verification/project-structure-validator/SKILL.md` |

## Tier 3: P2 - 精选高价值（33%）

| # | Skill | 描述 | 路径 |
|---|-------|------|------|
| 15 | goal-granularity-check | 确保GOAL粒度合理，符合单一职责原则 | `verification/goal-granularity-check/SKILL.md` |

---

## 历史 SKILL（已删除，与WORKFLOW重叠）
- ~~test-strategy~~ (已删除：与CRAFT完全重复)
- ~~bdd-scenario~~ (已删除：与WORKFLOW_STEP_5重叠)
- ~~task-breakdown~~ (已删除：与WORKFLOW_STEP_5重叠)
- ~~test-pyramid~~ (已删除：被#3 test-pyramid-advisor替代)
- ~~milestone-planning~~ (已删除：被#6 goal-sequencer替代)

---

🤖 **触发方式**: `>> skill-name` 或描述需求让 AI 自动匹配
📂 **完整文档**: `verification/{skill-name}/SKILL.md`
ℹ️ **共识度来源**: 基于VERIFICATION_SKILL_CONSENSUS_ANALYSIS.md的3个Agent独立分析
