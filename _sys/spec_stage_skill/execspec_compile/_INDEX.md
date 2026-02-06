<!-- execspec_compile/_INDEX.md - EXECSPEC_COMPILE（Compile ExecSpec）Skill 索引 -->

# Compile ExecSpec（编译 ExecSpec） SKILL 索引

> **说明**: 按Tier（优先级）组织，遵循Progressive Disclosure原则

---

## Tier 1: P0 优先级（基础设施 + 文档生成）

| Skill | 用途 | 路径 |
|-------|------|------|
| project-stack-analysis | 技术栈识别，为 ExecSpec 编译提供上下文 | `project-stack-analysis/SKILL.md` |
| environment-config-generator | 环境配置清单和dotenv生成 | `environment-config-generator/SKILL.md` |
| execspec-constraints-generator | 权威约束文件生成 | `execspec-constraints-generator/SKILL.md` |
| goal-subplan-dependency-graph | GOAL依赖DAG和关键路径 | `goal-subplan-dependency-graph/SKILL.md` |
| tdd-round-planning | Round节奏和时间估算 | `tdd-round-planning/SKILL.md` |
| spec-readiness-audit | 编译前 spec/ 质量门禁（Fail-Closed） | `spec-readiness-audit/SKILL.md` |

## Tier 2: P1 优先级（增强特性）

| Skill | 用途 | 路径 |
|-------|------|------|
| integration-window-planner | 集成窗口规划（基于依赖/约束） | `integration-window-planner/SKILL.md` |
| parallel-slice-drift-guard | 并发 slice 下共享决策一致性护栏（依赖/结构漂移预检） | `parallel-slice-drift-guard/SKILL.md` |
| risk-buffer-calculator | 风险缓冲计算（基于依赖/不确定性） | `risk-buffer-calculator/SKILL.md` |

## 现有SKILL

| Skill | 用途 | 路径 |
|-------|------|------|
| progress-tracking | 进度监控和Dashboard同步 | `progress-tracking/SKILL.md` |
| active-iteration-sync | 当前迭代内的映射同步（不归档） | `active-iteration-sync/SKILL.md` |
| slice-alignment | 对齐 spec/verification 的 slice_id 与 exec_spec_sub_plan 映射，生成对齐报告与修补建议 | `slice-alignment/SKILL.md` |
| execspec-subplan-snapshot-audit | 审计 SubPlan 是否符合“自说明快照”口径（expanded US/AC/SC 完整） | `execspec-subplan-snapshot-audit/SKILL.md` |
| spec-execspec-sync-repair | 诊断并修复 spec 与 ExecSpec 的同步异常（slice 映射/索引/归档键 YYYYMMDD_HHMM 对齐） | `spec-execspec-sync-repair/SKILL.md` |
| iteration-alignment-audit | 只读审计归档键 YYYYMMDD_HHMM 对齐（spec vs ExecSpec） | `iteration-alignment-audit/SKILL.md` |
| archive-rollover | 执行 YYYYMMDD_HHMM 归档与回合切换（ExecSpec + spec 双侧归档） | `archive-rollover/SKILL.md` |

---

## 关键说明

### dotenv归属确认 ✅
- **environment-config-generator** 属于 **EXECSPEC_COMPILE**（dir: `execspec_compile/`；如何执行）
- 不属于 verification（测试什么）
- 解决用户痛点：dotenv配置经常被遗漏

### SKILL调用顺序建议

#### Compile ExecSpec 生成顺序:
1. `project-stack-analysis` - 识别技术栈
2. `environment-config-generator` - 生成环境配置
3. `execspec-constraints-generator` - 生成约束文件
4. `goal-subplan-dependency-graph` - 分析依赖
5. `tdd-round-planning` - 规划Round
6. (可选) `integration-window-planner` - 集成窗口（基于依赖/约束）
7. (可选) `risk-buffer-calculator` - 风险缓冲（基于依赖/不确定性）

#### 执行监控:
- `progress-tracking` - 持续执行，监控进度

---

🤖 **触发方式**: `///{skill-name}`（显式命令）或描述需求让AI自动匹配（见 `_AUTO_SKILL_LOADER.md`）
📂 **路径解释**: 表格中的 `路径` 为相对路径，以本文件所在目录为根
