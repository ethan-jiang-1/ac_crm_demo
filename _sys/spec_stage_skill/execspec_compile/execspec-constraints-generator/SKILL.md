---
name: execspec-constraints-generator
description: 在编译 ExecSpec 起始阶段使用，生成 ExecSpecMasterConstraints.md（命名/目录/门禁/HITL）。
---

# Constraints Generator

> **Scope**: EXECSPEC_COMPILE — Compile ExecSpec（编译 ExecSpec）
>
> **版本**: 1.0.0 | **创建日期**: 2025-02-03

---

## 1. 描述

Constraints Generator 生成权威约束文件，定义 ExecSpec 通路（编译 + 落实）的所有规范和阈值。

**核心职责**：
- 生成 ExecSpecMasterConstraints.md（不基于等级分叉）
- 定义Phase/SubPlan/Round命名规范
- 定义目录结构（_exec_specs/）
- 定义环境策略和质量门禁阈值
- 定义HITL检查点和升级策略

**Why**：
- ExecSpec 通路需要统一的规范和约束
- 避免命名混乱（Phase_1 vs phase-1）
- 明确质量标准（代码覆盖率阈值、测试通过率）
- 权威文档，所有SubPlan必须引用

---

## 2. 适用场景

- 编译 ExecSpec Master Plan 时，生成约束文件
- **场景A**: 新项目启动，需要定义Build规范
- **场景B**: 多SubPlan执行，需要统一命名和目录结构
- **场景C**: 质量门禁配置，需要明确阈值

**对应 Build_Exec_Spec_Plans**: 约束文件生成

---

## 3. 输入

- `spec/build/scaffold_analysis_report.md`（项目类型、测试框架）
- `spec/build/environment_config_checklist.md`（环境策略）
- `spec/` 产物中的显式门禁/阈值/策略（例如 AICTXT、约束与验收口径）

---

## 4. 输出

- `_exec_specs/_current/master/ExecSpecMasterConstraints.md`（内容深度遵循 spec/constraints/AICTXT 的真实内容）

**文件包含7个核心章节**:
1. 命名规范（Phase/SubPlan/Round格式）
2. 目录结构（_exec_specs/布局）
3. Shared Decisions (SSOT)（依赖/目录/同类问题统一口径）
4. 环境策略（dev/test/staging/prod分层）
5. 质量门禁（代码覆盖率/测试通过率阈值）
6. HITL检查点（以 spec/constraints/AICTXT 为准）
7. 升级策略（以 spec/constraints/AICTXT 为准）

---

## 5. 执行步骤

### Step 1: 收集权威约束来源（等级中立）

```
Read explicit gates/thresholds/HITL policies from spec/constraints/AICTXT
If only level labels exist without concrete values:
  - Mark SPEC_GAP in Constraints
  - Request spec/constraints补齐来源（不推断、不用等级代算）
```

### Step 2: 生成命名规范章节

```
Define naming rules (file-system SSOT):
  - Master: _exec_specs/_current/master/ExecSpecMasterConstraints.md
            _exec_specs/_current/master/ExecSpecMasterPlan.md
            _exec_specs/_current/master/ExecSpecMasterDashboard.md
  - SubPlan (non-slice): _exec_specs/_current/_subplans_non_slice/ExecSpecSubPlan_{NN}_{TYPE}.md (NN is 2-digit, continuous 00..N)
    - INFRASTRUCTURE: ExecSpecSubPlan_00_INFRASTRUCTURE.md
    - INTEGRATION_PHASE example: ExecSpecSubPlan_05_INTEGRATION_PHASE_1.md
    - INTEGRATION_FINAL: ExecSpecSubPlan_{NN}_INTEGRATION_FINAL.md
  - SubPlan (slice): _exec_specs/_current/_subplans_slices/<slice_id>/exec_spec_sub_plan.md + exec_evidence.md
    - slice example: _subplans_slices/GOAL-MAIN-001/exec_spec_sub_plan.md + exec_evidence.md
  - Round: Round {k} (inside SubPlan; PDCA)

Generate at least 1 example per rule
```

### Step 3: 生成目录结构章节

```
Define _exec_specs/ structure:
  - _current/ (master + subplans + _iteration_control)
  - Master-level files under _current/master/
  - SubPlan files under _current/_subplans_non_slice/ and _current/_subplans_slices/

Generate directory tree in markdown format
```

### Step 4: 生成环境策略章节

```
Read environment_config_checklist.md
Extract environment list (dev/test/staging/prod)
For each environment:
  - Define purpose
  - Define data characteristics
  - Define access policy
```

### Step 5: 生成质量门禁章节

```
Use explicit thresholds from spec/constraints/AICTXT
If threshold missing:
  - Write SPEC_GAP + TODO (source needed)
  - Do not invent numeric defaults
Format as table with thresholds
```

### Step 6: 生成HITL检查点章节

```
Use explicit HITL triggers from spec/constraints/AICTXT
If none provided:
  - Write SPEC_GAP + TODO (source needed)
Define escalation strategy (E1/E2/E3) only if specified
```

### Step 7: 写入约束文件

```
Write `_exec_specs/_current/master/ExecSpecMasterConstraints.md`
Include all required sections (include Shared Decisions (SSOT) when parallel slices exist)
Add metadata (creation date, source links)
```

---

## 6. 快速开始

### 第1步：确认权威约束来源齐备

开发者需确保 spec/constraints/AICTXT 中已明确门禁/阈值/HITL 口径；缺失则先补齐来源。

### 第2步：确保前置SKILL已执行

- project-stack-analysis（项目类型、测试框架）
- environment-config-generator（环境策略）

### 第3步：调用此SKILL

```
///execspec-constraints-generator
```

### 第4步：查看生成的约束文件

查看 `_exec_specs/_current/master/ExecSpecMasterConstraints.md`。

### 第5步：SubPlan引用约束文件

所有SubPlan必须在开头引用约束文件：
```markdown
**约束**: 生成后见 `_exec_specs/_current/master/ExecSpecMasterConstraints.md`
```

**预计耗时**: 2-3分钟

---

## 7. 使用说明

### 输入要求

- **scaffold_analysis_report.md**：需包含项目类型和测试框架
- **environment_config_checklist.md**：需包含环境列表（可选，如缺失使用默认dev/test）
- **spec/constraints/AICTXT**：需包含明确门禁/阈值/HITL 触发口径

### 输出格式示例

**ExecSpecMasterConstraints.md**包含以下章节：
- 命名规范：Phase/SubPlan/Round格式和示例
- 目录结构：_exec_specs/文件布局
- Shared Decisions (SSOT)：依赖/目录/同类问题统一口径
- 环境策略：dev/test/staging/prod（若 spec 仅明确部分环境，需标记 SPEC_GAP）
- 质量门禁：按 spec/constraints/AICTXT 的阈值写入
- HITL检查点：高风险SubPlan和集成Phase的检查条件
- 升级策略：E1（阻塞）/E2（警告）处理规则

---

## 8. 价值

### SPEC组织
- 统一 ExecSpec 口径（Compile/Fulfill ExecSpec），减少混乱
- 明确质量标准，提供可验证的阈值

### PM/BA
- 了解质量门禁要求
- 识别HITL检查点，预估人工介入成本

### Dev
- 明确命名规范，避免命名冲突
- 明确质量标准，避免"测试够不够"的争论
- 权威文档，所有SubPlan统一引用

---

## 9. 质量检查

- [ ] 约束文件已生成（_exec_specs/_current/master/ExecSpecMasterConstraints.md）
- [ ] 包含7个必需章节（命名/目录/Shared Decisions/环境/质量/HITL/升级）
- [ ] Shared Decisions (SSOT) 口径存在（Dependency/Layout/Decision）
- [ ] 命名规范有示例
- [ ] 质量门禁有具体阈值（%数字）
- [ ] HITL检查点有触发条件
- [ ] 文件格式正确（markdown表格、代码块）

---

## 10. 限制条件

**不支持**：
- 动态调整质量门禁阈值（需手动修改约束文件）
- 自定义命名规范（必须遵循标准格式）

**依赖**：
- 需要 spec/constraints/AICTXT 明确门禁/阈值/HITL 口径
- 建议先执行 project-stack-analysis 和 environment-config-generator

---

## 相关 SKILLs

- **前置**: project-stack-analysis, environment-config-generator
- **并行**: goal-subplan-dependency-graph, tdd-round-planning
- **后续**: 无（Dashboard 在 Master Plan 生成时自动创建）

---
