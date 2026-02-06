# SPEC AI Coding Agent 执行原则（AI Execution Charter）

> 🎯 **文档定位**: AI Coding Agent的Constitutional-level（宪法级）执行原则 - 框架无关的核心不变量与契约协议
> 📊 **适用范围**: 任何基于契约式设计的AI-Assisted开发框架
> 🏛️ **权威级别**: Constitutional-level（宪法级）- 定义"AI必须遵守什么"的基本公理
> 🔗 **泛化性**: 与具体实现解耦，可应用于多种框架（SPEC/其他AI框架）
>
> **核心哲学**: Design by Contract（契约式设计）最大化AI-Human协作效能
> **设计原则**: 抽象优先（Abstract First）、实现示例（Concrete Examples）、框架无关（Framework-Agnostic）

---

## 📋 可引用原则清单 (Constitutional Reference Index)

### 四大不变量 (Four Invariants)
- **I1-CanonicalLocationUniqueness** - 权威位置唯一性: ∀ asset_type: ∃! canonical_location
- **I2-CompletenessPrinciple** - 完整性原则: ∀ artifact: Complete(artifact) = true
- **I3-QualityVerificationTriple** - 质量验证三元组: {Pre} AI_Create {Post: Verify}
- **I4-DependencyChainIntegrity** - 依赖链完整性: ∀ artifact ≠ root: ∃ trace_link → parent

### 核心概念 (Core Concepts)
- **C1-ConstraintGradient** - 约束级别梯度原则: Level → (CheckpointCount, PassThreshold, TraceDepth)
  - **C1.1-MinimalLevel** - Minimal级别: CheckpointCount[n_min], PassThreshold≥0.95, TraceDepth=1
  - **C1.2-StandardLevel** - Standard级别: CheckpointCount[n_std], PassThreshold≥0.95, TraceDepth=2
  - **C1.3-StrictLevel** - Strict级别: CheckpointCount[n_max], PassThreshold≥0.95, TraceDepth=3+
- **C2-PDCA** - PDCA循环执行协议: Plan → Do → Check → Act (契约式设计实践形式)
  - **C2.1-Plan** - Plan阶段 (Preconditions): 规划执行方案 + 前置条件检查
  - **C2.3-Check** - Check阶段 (Postconditions): 后置条件验证 + Quality Gates
  - Note: Do和Act融合在PDCA闭环中,无独立谓词定义
- **C3-ProducerConsumerContract** - 生产者-消费者契约: Producer ⊥ Consumer (职责分离)
  - **C3.1-ProducerRole** - 生产者职责: {Pre: Goals/Intent/Constraints} → {Post: Verify(artifacts)}
  - **C3.2-ConsumerRole** - 消费者职责: {Pre: Artifacts存在} → {Post: Quality gates通过 ∨ Failure}

### 核心原则 (Core Principles)
- **P4-VerificationAsRefinement** - 验证作为需求的深化: Verification ≡ Requirements_Refinement ∧ Design_Validation
- **P5-AcceptanceCriteriaDriven** - 验收标准驱动: AcceptanceCriteria → Design_Constraints → Implementation_Guidance
- **P6-GranularityDualAxis** - 双轴颗粒度原则: Story Namespace → Vertical Slice → Delivery Unit

### 验证机制 (Verification Mechanisms)
- **V1-ScriptDrivenVerification** - 脚本驱动验证: CLI命令执行, 结构化日志输出
- **V2-AINativeVerification** - AI原生验证: 工具检查 + 结构化报告 + 阈值判定 (≥95%)
- **V3-HybridVerification** - 混合验证: 脚本自动检查 + AI语义验证

### 紧急协议 (Emergency Protocol)
- **E1-EmergencyProtocol** - 紧急协议: STOP → Report → Rollback → Fix → Verify → Resume

---

## 形式化定义域 (Formal Definition Domain)

```
∀ framework ∈ DbC_AI_Frameworks:
  Constitutional_Axioms(framework) = {I1, I2, I3, I4} ∧ {C1, C2, C3}

层次关系:
  Constitutional(axioms) → Framework(protocols) → Realization(artifacts)
  Realization不得修改Constitutional公理 (单调性)
```

---

## 基本定理 (Fundamental Theorem)

```
∀ project ∈ DbC_AI_Assisted_Systems:
  Invariants_Hold(project) → Quality_Guaranteed(project)
                            ∧ Traceability_Complete(project)
                            ∧ DRY_Enforced(project)

形式化表达:
  ⊢ (I1 ∧ I2 ∧ I3 ∧ I4) → (Quality ∧ Traceability ∧ DRY)

  where:
    I1 = Canonical_Location_Uniqueness
    I2 = Completeness_Principle
    I3 = Quality_Verification_Triple
    I4 = Dependency_Chain_Integrity
```

---

## 四大不变量 (Four Invariants) - 绝对不可违反

### I1-CanonicalLocationUniqueness: Canonical Location Uniqueness（权威位置唯一性）

```
∀ asset_type（资产类型）: ∃!（存在唯一）canonical_location（权威位置）

抽象定义:
  asset_type → canonical_location 的映射必须是单射（injective）
  同类型资产只能存在于唯一的权威位置
  权威位置必须明确定义且可验证
```

---

### I2-CompletenessPrinciple: Completeness Principle（完整性原则）

```
∀ artifact: Complete(artifact) := 满足artifact类型的完整性定义

抽象完整性定义（type-parametric template）:
  ∀ stage ∈ DevelopmentStages:
    Complete(stage) := CoreDeliverable(stage) ∧ VerificationCriteria(stage) ∧ ConstraintSpecification(stage)

  通用三元组模板:
    Stage_Completeness := {What: 核心产出, How: 验证标准, Boundary: 约束边界}

  形式化映射示例（抽象模板）:
    Stage_A := CoreDeliverable_A ∧ VerificationCriteria_A ∧ ConstraintSpec_A
    Stage_B := CoreDeliverable_B ∧ VerificationCriteria_B ∧ ConstraintSpec_B
    Stage_N := CoreDeliverable_N ∧ VerificationCriteria_N ∧ ConstraintSpec_N

  示例实例化（框架层责任，非Constitutional定义）:
    AnalysisStage   := Requirements ∧ Validation ∧ Scope
    DesignStage     := Blueprint ∧ Review ∧ Standards
    BuildStage      := Construction ∧ Testing ∧ Metrics
```

**Precondition（前置条件）**: artifact类型的完整性定义已知
**Postcondition（后置条件）**: ∀ artifact: Complete(artifact) = true

---

### I3-QualityVerificationTriple: Quality Verification Triple（质量验证三元组）

```
{Goals已定义 ∧ Constraints清晰}
  AI创建artifact（产物）
{Complete（完整） ∧ Satisfiable（可满足） ∧ Traceable（可追溯）}
```

**验证谓词 (Verify predicate)**:
```
Verify(artifact) :=
  Complete(artifact) ∧      // 完整性：满足类型定义
  Satisfiable(artifact) ∧   // 可满足性：Constraints可验证
  Traceable(artifact)       // 追溯性：依赖链路存在
```

---

### I4-DependencyChainIntegrity: Dependency Chain Integrity（依赖链完整性）

```
∀ artifact (除根节点): ∃ traceability_link → parent_artifact

抽象追溯链模板:
  MandatoryTrace := ChildArtifact → ParentArtifact  (同Stage内细化关系强制)
  OptionalTrace  := Stage_N → Stage_(N-1)           (跨Stage依赖关系可选)

形式化追溯类型:
  1. Refinement Trace (强制):
     DetailedSpec → HighLevelSpec
     示例: 详细验收标准 → 需求概述

  2. Cross-Stage Trace (可选):
     DesignArtifacts → RequirementsArtifacts
     VerificationArtifacts → DesignArtifacts

追溯链方向约定 (Traceability Direction Convention):
  使用派生方向表述（Value Stream Direction）:
    Parent → Child  (父artifact派生子artifact)
  示例:
    - 验收线: UserStory → AcceptanceCriteria
    - 价值主线: UserStory → VerticalSlice → Goal/TestScenario

  注: 采用派生方向符合Value Stream Mapping行业标准，
      避免使用反向表述（追溯操作方向）造成混淆
```

**Slice ID（slice_id）作为迭代锚点（Filesystem Trace Anchor）**:

- 对“一个垂直切片的交付单元”，使用 `slice_id` 作为全生命周期追溯锚点（spec → exec → code → evidence）。
- `slice_id` 一旦确定应保持稳定；相关制品以文件系统路径（如 `spec/verification/[slice_id]/`）承载边界，降低人类与弱模型的认知负担。

**P6-GranularityDualAxis: 双轴颗粒度原则（SN + VS）**:

- **SN（Story Namespace）**定义业务域分类边界，是切片的底线约束（SN 不是项目大桶）。
- **VS（Vertical Slice）**是最终交付/执行单位，表达单一可交付结果与完成边界。
- **边界规则**：VS 不得跨 SN；若 SN 范围无法用 1-2 句说明或混杂多角色/多流程/多业务域，必须拆分 SN。

**ARCHIVE_KEY 作为归档对齐锚点（Archive Alignment Anchor）**:

- 对“一个完成态迭代的归档单元”，使用 `ARCHIVE_KEY` 作为 spec 验证归档与 ExecSpec 归档的**对齐标识**（同一轮必须双侧一致）。
- `ARCHIVE_KEY` 的定义与目录命名规则以 `SPEC_ARCHIVE_KEY_SSOT.md` 为单一事实源（SSOT）；其他文档若出现 `_archive_YYYYMMDD_HHMM/` 等写法，仅表示命名模式而非字面目录名。

**传递追溯性 (Transitive traceability)**:
```
∀ a, b, c ∈ artifacts:
  Trace(a, b) ∧ Trace(b, c) ⊢ Trace_Transitive(a, c)

抽象示例:
  RequirementsArtifacts → DesignArtifacts ∧ DesignArtifacts ⇝ VerificationArtifacts
  ⊢ RequirementsArtifacts ⇝ VerificationArtifacts (端到端追溯性保证)
```

---

## C1-ConstraintGradient: 约束级别梯度原则 (Constraint Level Gradient Principle)

```
定义域:
  Level ∈ {Minimal, Standard, Strict}
  ConstraintGradient: Level → ℕ × ℝ × ℕ

量化函数:
  ConstraintGradient(l) = (CheckpointCount(l), PassThreshold(l), TraceDepth(l))

  where:
    CheckpointCount: ℕ       // 检查点数量
    PassThreshold: ℝ ∈ [0,1] // 通过率阈值
    TraceDepth: ℕ            // 追溯链路深度

严格偏序关系 (Strict Partial Order):
  ∀ l1, l2 ∈ Level: l1 ≤ l2 ⟺
    CheckpointCount(l1) ≤ CheckpointCount(l2) ∧
    TraceDepth(l1) ≤ TraceDepth(l2)

  偏序链: Minimal ≤ Standard ≤ Strict

  核心设计原则:
    PassThreshold = 0.95 (所有级别统一) - 防范LLM幻觉的质量底线
    级别区分通过CheckpointCount实现 - 检查全面性而非容错率

抽象参数范围:
  n_min, n_std, n_max ∈ ℕ+  (框架自定义检查点数量范围)
  δ ∈ ℕ+                    (级别内浮动空间)
```

### 约束级别定义 (Constraint Level Definitions)

#### C1.1-MinimalLevel: Minimal级别 (最小约束级)

```
CheckpointCount: [n_min, n_min+δ]
PassThreshold: ≥0.95
TraceDepth: 1

特性 (Characteristics):
  Essential ∧ Fast ∧ Hallucination-Resistant
```

#### C1.2-StandardLevel: Standard级别 (标准约束级)

```
CheckpointCount: [n_std, n_std+δ]
PassThreshold: ≥0.95
TraceDepth: 2

特性 (Characteristics):
  Balanced ∧ Team ∧ Hallucination-Resistant
```

#### C1.3-StrictLevel: Strict级别 (严格约束级)

```
CheckpointCount: [n_max, n_max+δ]
PassThreshold: ≥0.95
TraceDepth: 3+

特性 (Characteristics):
  Complete ∧ Full ∧ Hallucination-Resistant
```

---

## 执行协议 (Execution Protocol)

### C2-PDCA: PDCA循环 - 契约式设计的实践形式

```
Plan:  规划执行方案 + Precondition检查
Do:    创建artifact + 遵守Invariants
Check: Postcondition验证 + Quality Gates
Act:   决策(继续|重试|升级|回滚)
```

#### C2.1-Plan: Preconditions（前置条件）- Plan阶段

```
Pre(create_artifact) :≡
  1. Canonical_Uniqueness_Check(artifact_type, location)
     → ¬∃ duplicate(artifact_type, canonical_location)

  2. Parent_Existence_Check(artifact)
     → (artifact = root_node) ∨ ∃ parent ∈ artifacts: Valid_Chain(parent)

  3. Goal_Coverage_Check(artifact_type, goals)
     → Completeness_Definition(artifact_type) ⊆ Goals

形式化保证:
  Pre ≡ true ⟺ Safe_To_Create(artifact)
  Pre ≡ false → FORBIDDEN(create_artifact)
```

**失败语义**:
- Pre ≡ false → STOP ∧ Report(PreViolation) ∧ Fix ∧ Retry
- 无法修复 → Escalate(Human-in-the-loop)

#### C2.3-Check: Postconditions（后置条件）- Check阶段

```
Post(artifact_created) :≡
  1. ¬∃ duplicate_outside_canonical(artifact)
  2. Completeness_Definition_Satisfied(artifact)
  3. Traceability_Link_Valid(artifact)

形式化验证:
  ∀ artifact ≠ root_node:
    Post(artifact) = true ⟺ Verify(artifact) = true
```

**失败语义**:
- Post ≡ false → Act(修正) ∨ Escalate(Human-in-the-loop)
- Retry机制: retry_count ≤ max_retry_threshold

---

## 契约定义 (Contract Definitions)

### C3-ProducerConsumerContract: Producer-Consumer Contract（生产者-消费者契约）

#### C3.1-ProducerRole: Producer（生产者）角色定义

```
职责 (Responsibilities):
  创建Development Artifacts (覆盖所有开发阶段)

契约 (Contract):
  Precondition:  Goals/Intent/Constraints已定义
  Produces: Development Artifacts (Requirements, Design, Verification, Tasks)
  Postcondition: Verify(artifacts) = true

形式化表达:
  {Pre: Goals ∧ Intent ∧ Constraints}
    Producer.Create(artifacts)
  {Post: ∀a ∈ artifacts: Verify(a) = true}
```

#### C3.2-ConsumerRole: Consumer（消费者）角色定义

```
职责 (Responsibilities):
  验证Artifacts质量,执行Quality Gates

契约 (Contract):
  Precondition:  Artifacts存在
  Verifies: Complete ∧ Satisfiable ∧ Traceable
  Postcondition: Quality gates通过 ∨ QualityGateFailure

形式化表达:
  {Pre: ∃artifacts}
    Consumer.Verify(artifacts)
  {Post: QualityGates(Pass) ∨ QualityGateFailure(Evidence)}

失败处理:
  QualityGateFailure → Escalate(Human-in-the-loop) ∨ Retry(Producer)
```

---

## P4-VerificationAsRefinement: 验证作为需求的深化与校验 (Verification as Requirements Refinement)

### 核心哲学 (Core Philosophy)

验证（Verification）在AI辅助开发中扮演的角色，远超传统软件工程中"事后检查实现是否满足设计"的定位。在TDD-First（Test-Driven Development First）理念下，验证是整个开发流程的战略中心：

**三重角色定位**:
1. **需求的深化 (Requirements Refinement)**：
   - 将业务需求(REQUIREMENTS)和技术设计(DESIGN)具体化为可测试、可执行的验收标准
   - 把模糊的Business语言转化为精确的Acceptance语言
   - 验收标准难以定义 → 需求理解不足（风险识别器）

2. **设计的校验 (Design Validation)**：
   - 通过验收标准的可验证性倒推设计约束
   - 验证设计的完整性和可行性
   - 不可验证的设计 = 不可交付的设计（质量门禁）

3. **实现的指南 (Implementation Guidance)**：
   - 验收标准是实现的唯一真实需求来源（SSOT for Implementation）
   - 为Session 4（Code Generation）提供完整的Red-Green-Refactor TDD蓝图
   - 避免AI"抢跑实施"，先定标准再写代码

### 形式化定义 (Formal Definition)

```
VERIFICATION_Principle :=
  ∀ requirement ∈ REQUIREMENTS_Stage:
    ∃ acceptance_criteria ∈ VERIFICATION_Stage:
      acceptance_criteria → design_constraints ∧ test_scenarios

定义域:
  REQUIREMENTS_Stage   := Business需求 + User Stories + NFRs
  DESIGN_Stage         := Architecture + System Design + Data Models
  VERIFICATION_Stage   := Acceptance Criteria + Definition of Done + Test Strategy + Evidence + Quality Gate (+ Test Scenarios)

派生关系 (Derivation Relations):
  REQUIREMENTS → DESIGN           (How to implement)
  DESIGN → VERIFICATION           (How to verify)
  VERIFICATION → Implementation   (What to build)

反向约束 (Backward Constraints):
  Verification_Infeasible(design) → Design_Incomplete(design)
  AcceptanceCriteria_Ambiguous(requirement) → Requirement_Unclear(requirement)

传递性 (Transitivity):
  REQUIREMENTS ⇝ VERIFICATION ⇝ Implementation
  ⊢ End-to-End_Traceability(REQUIREMENTS, Implementation)
```

### 验收标准先行的价值 (Value of Acceptance-First)

#### 1. 风险识别 (Risk Identification)
```
∀ requirement ∈ REQUIREMENTS:
  难以定义AcceptanceCriteria(requirement) → 需求理解不足

实践价值:
  - 前置风险暴露：在设计阶段就发现需求模糊
  - 避免返工成本：不是代码写完才发现"不是用户要的"
  - 质量前置：验收标准清晰 → 实现方向明确
```

#### 2. 设计验证 (Design Validation)
```
∀ design ∈ DESIGN_Stage:
  Verifiable(design) ⟺ ∃ test_strategy: Feasible(test_strategy, design)

实践价值:
  - 设计可验证性检查：设计必须满足验收标准的可验证性
  - 架构约束倒推：验收标准倒推设计约束（例如：可测试性要求模块解耦）
  - 完整性保证：验收标准覆盖所有设计关键路径
```

#### 3. 实现指导 (Implementation Guidance)
```
∀ implementation ∈ Session4_Code:
  Correct(implementation) ⟺ Satisfies(implementation, acceptance_criteria)

实践价值:
  - 唯一真实需求源：验收标准是实现的SSOT，不是文档
  - TDD蓝图提供：为Session 4提供完整的Red-Green-Refactor执行蓝图
  - AI抢跑避免：强制AI先定标准，避免"看到需求就写代码"
```

### Plan-Only原则 (Plan-Only Principle)

**核心约束**：VERIFICATION阶段严格遵循"Plan-Only"原则

```
Plan-Only :=
  Produces: {Acceptance_Criteria, Definition_of_Done, Test_Strategy, Evidence, Quality_Gate, Execution_Path}
  ∧ ¬Produces: {Code_Implementation, Test_Case_Code}

边界定义:
  ✅ 允许产出：验收规划（AC/DoD）、测试策略、证据口径、质量门禁、执行路径规划、伪代码示例（说明用）
  ❌ 禁止产出：实际代码、测试用例实现、数据库脚本

设计意图:
  1. 避免实现偏差：先定标准，避免"写了再说"
  2. 确保可验证性：设计必须满足验收标准的可验证性
  3. 支持TDD循环：为Session 4提供完整的TDD蓝图，而非半成品代码
```

### 与传统测试的区别 (Distinction from Traditional Testing)

| 维度 | 传统测试 (Testing) | ASF验证 (Verification) |
|------|-------------------|----------------------|
| **时机** | 代码完成后 | 设计完成后，代码之前 |
| **角色** | 质量检查（事后） | 需求深化（事前） |
| **产出** | 测试用例代码 | 验收规划文档 |
| **价值** | 发现bug | 避免bug（前置质量） |
| **与设计关系** | 独立于设计 | 倒推设计约束 |
| **与实现关系** | 验证实现正确性 | 指导实现方向 |

### 形式化保证 (Formal Guarantees)

```
∀ project ∈ TDD_First_Projects:
  P4_Principle_Followed(project) →
    Requirements_Refined(project) ∧
    Design_Validated(project) ∧
    Implementation_Guided(project) ∧
    Quality_Front_Loaded(project)

where:
  Requirements_Refined := 验收标准澄清了需求模糊点
  Design_Validated := 设计满足验收标准的可验证性
  Implementation_Guided := 实现有明确的"通过标准"
  Quality_Front_Loaded := 质量前置，而非事后补救
```

---

## P5-AcceptanceCriteriaDriven: 验收标准驱动的实现策略 (Acceptance Criteria Driven Development)

### 核心理念 (Core Philosophy)

ASF的核心创新在于将传统TDD（Test-Driven Development）的"测试驱动"理念扩展为"验收标准驱动"的完整工程实践：

**从测试驱动到验收驱动的升级**:
```
传统TDD:
  Red (写失败测试) → Green (写最简代码) → Refactor (优化)

ASF的TDD-First:
  Define Acceptance (定义验收标准) → Plan Verification (规划验证) → Generate Code (生成代码)

核心扩展:
  - TDD从"单元测试层"提升到"验收标准层"
  - 从"测试先行"扩展到"验收标准先行"
  - 在AI辅助开发中，防止AI"过早写代码"
```

### 三阶段TDD映射 (Three-Stage TDD Mapping)

| 阶段 | TDD角色 | 产出 | TDD步骤对应 |
|------|---------|------|------------|
| **REQUIREMENTS** | 定义WHAT | 业务需求 + 验收条件 | 定义业务目标 |
| **DESIGN** | 定义HOW | 技术设计 + 验证约束 | 定义技术方案 |
| **VERIFICATION** | 定义VERIFY | 验收规划 + 测试策略 | Red（定义失败）+ Green（定义成功）|
| **Session 4** | 执行TDD | 代码实现 + 测试用例 | Red → Green → Refactor |

**关键洞察**：
- Session 2（Specification Refinement）：定义"什么是成功"（验收标准）
- Session 3（ExecSpec Compilation）：编译"如何验证成功"（验证计划）
- Session 4（Code Fulfillment）：执行"让测试通过"（TDD循环）

### 形式化定义 (Formal Definition)

```
AcceptanceCriteriaDriven_Principle :=
  ∀ implementation_task ∈ Session4:
    ∃ acceptance_criteria ∈ VERIFICATION_Stage:
      Prerequisite(implementation_task) = acceptance_criteria ∧
      Success_Condition(implementation_task) = Satisfies(code, acceptance_criteria)

定义域:
  AcceptanceCriteria := {GOAL, SuccessCriteria, TestStrategy, TestScenario}
  ImplementationTask := {Code_Generation, Test_Case_Writing, Refactoring}

派生关系 (Derivation Chain):
  AcceptanceCriteria → Design_Constraints → Implementation_Guidance

  where:
    Design_Constraints := 设计必须满足的可验证性约束
    Implementation_Guidance := 实现的唯一真实需求来源

反向验证 (Backward Validation):
  Implementation_Correct ⟺ Satisfies(implementation, acceptance_criteria)
  ¬Satisfies(implementation, acceptance_criteria) → Implementation_Failed
```

### Plan-Only原则的深层意义 (Deep Meaning of Plan-Only)

**为什么VERIFICATION是Plan-Only？**

```
理由1: 避免实现偏差 (Prevent Implementation Drift)
  先定验收标准 → 避免"写了再说，不行再改"
  验收标准倒推设计约束 → 确保设计可验证

理由2: 确保可验证性 (Ensure Verifiability)
  设计必须满足验收标准的可验证性
  不可验证的设计 = 不可交付的设计

理由3: 支持Session 4的TDD (Enable Session 4 TDD)
  为Session 4提供完整的Red-Green-Refactor蓝图
  AI Agent按蓝图生成代码，不是"猜测"需求
```

**Plan-Only的边界定义**:
```
Plan-Only_Boundary :=
  ✅ 产出: Acceptance_Criteria + Test_Strategy + Execution_Path_Plan
  ❌ 不产出: Code_Implementation + Test_Case_Code
  ⚠️ 可包含: 伪代码示例（仅用于说明TDD策略，不可执行）

形式化约束:
  ∀ artifact ∈ VERIFICATION_Stage:
    Executable(artifact) = false  // 不可直接执行
    ∧ Compilable_To_ExecSpec(artifact) = true  // 可编译为ExecSpec
```

### 验收标准的四个作用 (Four Roles of Acceptance Criteria)

#### 1. 需求澄清器 (Requirements Clarifier)
```
∀ requirement ∈ REQUIREMENTS:
  Ambiguous(requirement) ⟺ 难以定义AcceptanceCriteria(requirement)

实践价值:
  - 验收标准难定义 → 需求理解不足 → 触发需求澄清
  - Business语言 → Acceptance语言的转化过程即需求深化
  - 强制团队在编码前就把"什么叫成功"说清楚
```

#### 2. 设计校验器 (Design Validator)
```
∀ design ∈ DESIGN:
  Valid(design) ⟺ Verifiable(design, acceptance_criteria)

实践价值:
  - 设计是否满足验收标准？（完整性检查）
  - 验收标准是否可以通过当前设计验证？（可行性检查）
  - 倒推设计约束（例如：可测试性要求 → 模块解耦）
```

#### 3. 实现指南针 (Implementation Compass)
```
∀ code ∈ Implementation:
  Correct(code) ⟺ Satisfies(code, acceptance_criteria)

实践价值:
  - 验收标准是实现的唯一真实需求来源（SSOT）
  - 代码实现的"通过标准"明确，避免过度设计
  - AI Agent按验收标准生成代码，不是"猜测"
```

#### 4. 交付判定器 (Delivery Determiner)
```
∀ feature ∈ Features:
  Ready_For_Delivery(feature) ⟺ All_Acceptance_Criteria_Met(feature)

实践价值:
  - "完成的定义"（Definition of Done）明确
  - 验收通过才算交付，避免"做了但不对"
  - 支持增量交付（验收标准的优先级划分）
```

### 与传统开发的对比 (Comparison with Traditional Development)

| 维度 | 传统瀑布 | 传统敏捷 | ASF的TDD-First |
|------|---------|---------|----------------|
| **第一步** | 写需求文档 | 写User Story | 定义验收标准 |
| **第二步** | 写设计文档 | 写代码 | 规划验证策略 |
| **第三步** | 写代码 | 写测试 | 生成代码（Session 4）|
| **第四步** | 测试（事后）| 重构 | 验收通过即完成 |
| **核心问题** | 返工成本高 | 可能过早编码 | 质量前置，一次做对 |

### 形式化保证 (Formal Guarantees)

```
∀ project ∈ ASF_Projects:
  P5_Principle_Followed(project) →
    Acceptance_First(project) ∧
    Design_Constrained_By_Acceptance(project) ∧
    Implementation_Guided_By_Acceptance(project) ∧
    Delivery_Determined_By_Acceptance(project)

where:
  Acceptance_First := 验收标准在编码前就已定义
  Design_Constrained := 设计满足验收标准的可验证性约束
  Implementation_Guided := 实现按验收标准执行
  Delivery_Determined := 交付按验收标准判定

质量保证:
  P4 ∧ P5 → TDD_First_Quality_Guaranteed

  TDD_First_Quality_Guaranteed :=
    需求清晰 ∧ 设计可验证 ∧ 实现有方向 ∧ 交付有标准
```

---

## 验证机制 (Verification Mechanisms)

### 验证模式分类

### V1-ScriptDrivenVerification: Script-Driven Verification (脚本驱动验证)
```
抽象模式:
  verify_invariant_i1 → check_canonical_uniqueness
  verify_invariant_i2 → check_completeness
  verify_invariant_i4 → check_traceability
  verify_all          → aggregate(i1, i2, i3, i4)
```

### V2-AINativeVerification: AI-Native Verification (AI原生验证)
```
执行流程:
  1. AI Agent reads verification standards (machine-readable format)
  2. AI Agent uses tools (Read/Grep/AST parsing) to inspect artifacts
  3. AI Agent outputs structured report:
     ✅ Passed items (n/total) + evidence
     ❌ Failed items (m/total) + evidence + remediation suggestions
     Pass rate: (n/total) × 100%
  4. AI Agent determines: pass rate ≥ threshold → ✅ | < threshold → ❌
  5. If failed: Trigger escalation (e.g., Human-in-the-loop)
```

### V3-HybridVerification: Hybrid Verification (混合验证)
```
Script verification for automated checks (e.g., file existence, syntax)
AI-native verification for semantic checks (e.g., completeness, traceability)
```

---

## E1-EmergencyProtocol: 紧急协议 (Emergency Protocol)

```
若任何invariant被违反:
  1. 立即停止 (STOP)
  2. 报告违反情况（哪个invariant、在哪、为何）
  3. 回滚变更 (ROLLBACK)
  4. 修复根因 (FIX)
  5. 验证修复 (VERIFY)
  6. 继续执行 (RESUME)
```
