<!-- _INDEX_ALL.md - 全局 Skill 索引 -->

## 需求阶段 (requirements/)

| Skill | 用途 | 路径 |
|-------|------|------|
| user-story-enrich-context | 丰富US场景感（让精炼的US更亲切易懂） | `requirements/user-story-enrich-context/SKILL.md` |
| interview-notes-to-user-stories | 访谈记录转US（快速生成符合标准的US草稿） | `requirements/interview-notes-to-user-stories/SKILL.md` |
| user-story-readability-check | US可读性检查（发现问题并给出改进建议） | `requirements/user-story-readability-check/SKILL.md` |
| acceptance-criteria-to-examples | AC转具体示例（将抽象的Given-When-Then具体化） | `requirements/acceptance-criteria-to-examples/SKILL.md` |
| nfr-to-user-impact | NFR转用户影响说明（用业务语言解释技术约束） | `requirements/nfr-to-user-impact/SKILL.md` |
| user-story-format | US格式验证 | `requirements/user-story-format/SKILL.md` |
| acceptance-criteria-check | AC格式验证 | `requirements/acceptance-criteria-check/SKILL.md` |
| user-story-invest-check | INVEST 原则检查（User Story质量） | `requirements/user-story-invest-check/SKILL.md` |

## 设计阶段 (design/)

| Skill | 用途 | 路径 |
|-------|------|------|
| vertical-slice | 垂直切片设计 | `design/vertical-slice/SKILL.md` |
| component-boundary | 组件边界定义 | `design/component-boundary/SKILL.md` |
| interface-contract | 接口契约设计 | `design/interface-contract/SKILL.md` |
| data-model | 数据模型设计 | `design/data-model/SKILL.md` |
| tech-selection | 技术选型 | `design/tech-selection/SKILL.md` |
| layer-design | 分层架构设计 | `design/layer-design/SKILL.md` |
| principle-solid | SOLID 原则检查（面向对象设计） | `design/principle-solid/SKILL.md` |
| separation-of-concerns-check | SoC 原则检查（关注点分离） | `design/separation-of-concerns-check/SKILL.md` |

## 验证阶段 (verification/)

| Skill | 用途 | 路径 |
|-------|------|------|
| test-strategy | 测试策略规划 | `verification/test-strategy/SKILL.md` |
| test-pyramid | 测试金字塔分配 | `verification/test-pyramid/SKILL.md` |
| bdd-scenario | BDD 场景编写 | `verification/bdd-scenario/SKILL.md` |
| task-breakdown | 任务分解 | `verification/task-breakdown/SKILL.md` |
| milestone-planning | 里程碑规划 | `verification/milestone-planning/SKILL.md` |
| tech-debt | 技术债务管理 | `verification/tech-debt/SKILL.md` |
| security-check | 安全检查 | `verification/security-check/SKILL.md` |
| verification-goal-sc-migration | Stage 3（VERIFICATION）旧项目迁移：GOAL/SC 宿主族与 Scenario Collection 对齐 | `migration/verification-goal-sc-migration/SKILL.md` |

## EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）

> dir: `execspec_compile/`

| Skill | 用途 | 路径 |
|-------|------|------|
| project-stack-analysis | 识别项目技术栈、测试框架和环境依赖，为 Compile ExecSpec 提供基础上下文 | `execspec_compile/project-stack-analysis/SKILL.md` |
| environment-config-generator | 生成多环境配置清单和dotenv模板文件，确保dev/test/staging/prod环境配置完整 | `execspec_compile/environment-config-generator/SKILL.md` |
| execspec-constraints-generator | 生成ExecSpecMasterConstraints权威约束文件，定义命名规范、目录结构、质量门禁 | `execspec_compile/execspec-constraints-generator/SKILL.md` |
| goal-subplan-dependency-graph | 生成GOAL/SubPlan依赖DAG和关键路径分析，并执行SubPlan划分 | `execspec_compile/goal-subplan-dependency-graph/SKILL.md` |
| tdd-round-planning | 规划Red/Green/Refactor Round节奏，估算Round数量和执行时间 | `execspec_compile/tdd-round-planning/SKILL.md` |
| spec-readiness-audit | 编译前 spec/ 质量门禁（Fail-Closed） | `execspec_compile/spec-readiness-audit/SKILL.md` |
| integration-window-planner | 规划集成窗口位置和验证策略（基于依赖/约束） | `execspec_compile/integration-window-planner/SKILL.md` |
| risk-buffer-calculator | 计算每Phase风险缓冲百分比，基于复杂度、依赖和未知因素 | `execspec_compile/risk-buffer-calculator/SKILL.md` |
| progress-tracking | 进度监控和Dashboard同步 | `execspec_compile/progress-tracking/SKILL.md` |
| active-iteration-sync | 当前迭代内的映射同步（不归档） | `execspec_compile/active-iteration-sync/SKILL.md` |
| slice-alignment | 对齐 spec/verification 的 slice_id 与 exec_spec_sub_plan 映射，生成对齐报告与修补建议 | `execspec_compile/slice-alignment/SKILL.md` |
| execspec-subplan-snapshot-audit | 审计 SubPlan 是否符合“自说明快照”口径（expanded US/AC/SC 完整） | `execspec_compile/execspec-subplan-snapshot-audit/SKILL.md` |
| spec-execspec-sync-repair | 诊断并修复 spec 与 ExecSpec 的同步异常（slice 映射/索引/归档键 YYYYMMDD_HHMM 对齐） | `execspec_compile/spec-execspec-sync-repair/SKILL.md` |
| iteration-alignment-audit | 只读审计归档键 YYYYMMDD_HHMM 对齐（spec vs ExecSpec） | `execspec_compile/iteration-alignment-audit/SKILL.md` |
| archive-rollover | 执行 YYYYMMDD_HHMM 归档与回合切换（ExecSpec + spec 双侧归档） | `execspec_compile/archive-rollover/SKILL.md` |

## EXECSPEC_FULFILL — Fulfill ExecSpec（落实 ExecSpec）

> dir: `execspec_fulfill/`

| Skill | 用途 | 路径 |
|-------|------|------|
| tdd-red-green-refactor | TDD 循环 | `execspec_fulfill/tdd-red-green-refactor/SKILL.md` |
| code-quality-gate | 代码质量检查 | `execspec_fulfill/code-quality-gate/SKILL.md` |
| pr-code-review | 代码审查 | `execspec_fulfill/pr-code-review/SKILL.md` |
| code-refactoring | 重构指导 | `execspec_fulfill/code-refactoring/SKILL.md` |
| execspec-dashboard-ssot-guard | 执行期 SSOT 纪律检查与守护 | `execspec_fulfill/execspec-dashboard-ssot-guard/SKILL.md` |
| execspec-execution-readiness-audit | 执行前就绪审计（Fail-Closed） | `execspec_fulfill/execspec-execution-readiness-audit/SKILL.md` |

## 通用 (common/) 🌟 优先推荐

| Skill | 用途 | 路径 |
|-------|------|------|
| markdown-document-quality-check | 文档质量检查 | `common/markdown-document-quality-check/SKILL.md` |
| ssot-consistency-audit | SSOT一致性审计（registry ↔ files ↔ dashboard） | `common/ssot-consistency-audit/SKILL.md` |

## 特殊 (special/) ⚠️ 需显式命令加载（见 `_AUTO_SKILL_LOADER.md`）

| Skill | 用途 | 路径 |
|-------|------|------|
| web-app-thinking | Web 应用思维 | `special/web-app-thinking/SKILL.md` |
| mobile-app-thinking | 移动应用思维 | `special/mobile-app-thinking/SKILL.md` |
| microservice-thinking | 微服务思维 | `special/microservice-thinking/SKILL.md` |

---
🤖 **触发方式**: 见 `_AUTO_SKILL_LOADER.md`（显式命令 + 语义匹配）
📂 **路径解释**: 表格中的 `路径` 为相对路径，以本文件所在目录为根
⚠️ **special/ 默认不包含在阶段索引中**，需显式命令加载（见 `_AUTO_SKILL_LOADER.md`）

---

## 迁移（Migration）

- dir: `migration/`（高风险、低频、强 HITL；默认不自动触发）
- 主动加载入口（操纵器）：`../_SPEC_MIGRATION.md`
- 迁移 Skill 索引（SSOT）：`_INDEX_MIGRATION.md`

| Skill | 用途 | 路径 |
|-------|------|------|
| verification-goal-sc-migration | 旧项目迁移：GOAL/SC 聚合宿主 → slice_dir 并补齐 `sc_ref` | `migration/verification-goal-sc-migration/SKILL.md` |
| sys-asf-framework-refresh | 刷新现成项目 `_sys/AGENTIC_SPEC_FORGE/` 框架目录（5 dirs 整体替换） | `migration/sys-asf-framework-refresh/SKILL.md` |
| sys-entry-manuals-regenerate | 重生 `_sys/ENTRY_*` 入口文件，对齐最新模板与入口协议 | `migration/sys-entry-manuals-regenerate/SKILL.md` |
| spec-structure-migration | 过分老的 `spec/` 结构迁移到新口径（staging → HITL 切换 → 复扫） | `migration/spec-structure-migration/SKILL.md` |
