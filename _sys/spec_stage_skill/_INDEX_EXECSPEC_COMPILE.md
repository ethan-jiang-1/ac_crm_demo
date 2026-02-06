<!-- _INDEX_EXECSPEC_COMPILE.md - Compile ExecSpec（编译 ExecSpec）阶段可用 Skill -->

## Compile ExecSpec（编译 ExecSpec）

| Skill | 用途 | 路径 |
|-------|------|------|
| confusion-helper-execspec-compile | EXECSPEC_COMPILE 阶段智能解惑助手（自动识别困惑类型并提供人话指导） | `execspec_compile/confusion-helper-execspec-compile/SKILL.md` |
| project-stack-analysis | 识别项目技术栈、测试框架和环境依赖，为 Compile ExecSpec 提供基础上下文 | `execspec_compile/project-stack-analysis/SKILL.md` |
| environment-config-generator | 生成多环境配置清单和dotenv模板文件，确保dev/test/staging/prod环境配置完整 | `execspec_compile/environment-config-generator/SKILL.md` |
| execspec-constraints-generator | 生成ExecSpecMasterConstraints权威约束文件，定义命名规范、目录结构、质量门禁 | `execspec_compile/execspec-constraints-generator/SKILL.md` |
| goal-subplan-dependency-graph | 生成GOAL/SubPlan依赖DAG和关键路径分析，并执行SubPlan划分 | `execspec_compile/goal-subplan-dependency-graph/SKILL.md` |
| tdd-round-planning | 规划Red/Green/Refactor Round节奏，估算Round数量和执行时间 | `execspec_compile/tdd-round-planning/SKILL.md` |
| spec-readiness-audit | 编译前 spec/ 质量门禁（Fail-Closed） | `execspec_compile/spec-readiness-audit/SKILL.md` |
| integration-window-planner | 规划集成窗口位置和验证策略（基于依赖/约束） | `execspec_compile/integration-window-planner/SKILL.md` |
| parallel-slice-drift-guard | 并发 slice 下共享决策一致性护栏（依赖/目录/惯例漂移预检） | `execspec_compile/parallel-slice-drift-guard/SKILL.md` |
| risk-buffer-calculator | 计算每Phase风险缓冲百分比，基于复杂度、依赖和未知因素 | `execspec_compile/risk-buffer-calculator/SKILL.md` |
| progress-tracking | 进度监控和Dashboard同步 | `execspec_compile/progress-tracking/SKILL.md` |
| active-iteration-sync | 当前迭代内的映射同步（不归档） | `execspec_compile/active-iteration-sync/SKILL.md` |
| slice-alignment | 对齐 spec/verification 的 slice_id 与 exec_spec_sub_plan 映射，生成对齐报告与修补建议 | `execspec_compile/slice-alignment/SKILL.md` |
| execspec-subplan-snapshot-audit | 审计 SubPlan 是否符合“自说明快照”口径（expanded US/AC/SC 完整） | `execspec_compile/execspec-subplan-snapshot-audit/SKILL.md` |
| spec-execspec-sync-repair | 诊断并修复 spec 与 ExecSpec 的同步异常（slice 映射/索引/归档键 YYYYMMDD_HHMM 对齐） | `execspec_compile/spec-execspec-sync-repair/SKILL.md` |
| iteration-alignment-audit | 只读审计归档键 YYYYMMDD_HHMM 对齐（spec vs ExecSpec） | `execspec_compile/iteration-alignment-audit/SKILL.md` |
| archive-rollover | 执行 YYYYMMDD_HHMM 归档与回合切换（ExecSpec + spec 双侧归档） | `execspec_compile/archive-rollover/SKILL.md` |

## 通用 Skill（common/）

| Skill | 用途 | 路径 |
|-------|------|------|
| markdown-document-quality-check | 文档质量检查 | `common/markdown-document-quality-check/SKILL.md` |

---
🤖 **触发方式**: 见 `_AUTO_SKILL_LOADER.md`（显式命令 + 语义匹配）
📂 **路径解释**: 表格中的 `路径` 为相对路径，以本文件所在目录为根
