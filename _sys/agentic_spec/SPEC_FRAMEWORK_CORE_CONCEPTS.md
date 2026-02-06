# SPEC Framework Core Concepts（AGENTIC SPEC FORGE（ASF）体系基础概念宪法）

> 📋 **文档定位**: AGENTIC SPEC FORGE（以下简称 ASF）内置的 ASF体系（Spec Framework）基础概念唯一定义源（Framework Constitution）
> 🎯 **设计原则**: 定义框架的核心抽象概念和指导原则，不涉及具体参数值和实施细节
> ⚖️ **职责边界**: 宪法层定义"是什么"和"为什么"，不定义"怎么做"和"做多少"
> 🧾 **术语约定**: “ASF/框架/工具链”指本仓库工具与`_sys/`；“ASF体系（Spec Framework）”指其三阶段文档策划与artifact体系

---

## 文档职责

**本文档定义的内容**:
- ✅ L1/L2/L3约束级别"是什么"（特征、原则、偏序关系）
- ✅ 三阶段模型"是什么"（语义、边界、信息流）
- ✅ Artifact"是什么"（定义、属性、分类、依赖链）
- ✅ Producer-Consumer协作模式"是什么"（哼哈二将、零耦合原则）

---

## 1. 约束级别梯度（Constraint Level Gradient）

ASF体系定义三个约束级别，构成质量控制的梯度体系。

### 1.1 L1-STREAMLINED（精简级）

**核心定位**: 轻量约束、快速迭代、MVP导向

**级别特征**:
- **速度优先**: 最小化文档负担，加快交付速度
- **核心聚焦**: 只关注核心业务路径，边缘场景可省略
- **快速验证**: 快速验证可行性，允许后续迭代完善
- **适用场景**: 初创项目、原型验证、个人项目、时间敏感项目

### 1.2 L2-BALANCED（平衡级）

**核心定位**: 标准约束、团队协作、完整性导向

**级别特征**:
- **平衡效率与质量**: 在速度和严谨性之间取得平衡
- **团队协作**: 支持多人协作，文档作为沟通桥梁
- **完整业务覆盖**: 覆盖主要业务场景和常见异常
- **适用场景**: 标准企业项目、团队开发、中等规模系统

### 1.3 L3-RIGOROUS（严格级）

**核心定位**: 严格约束、审计追溯、企业级导向

**级别特征**:
- **质量优先**: 严格质量标准，审计级文档追溯
- **全面覆盖**: 覆盖所有场景（正常+异常+边界+性能+安全）
- **合规要求**: 满足行业合规、审计、法规要求
- **适用场景**: 高风险系统、金融医疗、政府项目、大型企业系统

### 1.4 级别选择原则

**独立性原则**: 级别选择独立于技术栈、团队规模、AI能力
- 项目复杂度 ≠ 约束级别（简单项目可选L3保证质量，复杂项目可选L1快速迭代）
- AI能力越强，约束可以越轻，但不是必须越轻
- 级别选择主要取决于：项目风险容忍度、合规要求、团队经验、时间约束

**偏序关系**: L1 ≤ L2 ≤ L3
- **约束强度递增**: 检查点数量、验收标准严格度、质量门禁复杂度逐级提升
- **追溯深度递增**: L1单层追溯、L2双层追溯、L3多层追溯链
- **文档详细度递增**: 从简洁描述到完整上下文再到审计级记录
- **可升级性**: L1文档可扩展为L2，L2可扩展为L3（向上兼容）

---

## 2. 三阶段模型（Three-Stage Model）

ASF体系定义软件开发的三个文档策划阶段，形成线性依赖链。

### 2.1 REQUIREMENTS（需求阶段）

**核心目标**: 定义"做什么"和"怎样算做好"

**阶段语义**:
- **业务需求描述**: 用业务语言表达功能需求和价值
- **验收标准**: 明确可测试的完成条件
- **约束声明**: 声明质量约束（性能、安全、合规等）

**阶段特征**:
- **100%业务语言**: 无技术实现假设，面向业务人员可读
- **价值导向**: 每个需求都有明确的业务价值
- **可验证性**: 通过验收标准判定是否完成

**完成标准**: 业务需求清晰 ∧ 验收标准明确 ∧ 约束完整声明

### 2.2 DESIGN（设计阶段）

**核心目标**: 定义"怎么做"和"系统如何工作"

**阶段语义**:
- **架构设计**: 定义系统分层、组件划分、技术选型
- **接口定义**: 定义组件间、系统间的接口契约
- **数据流向**: 定义数据如何在系统中流转和处理

**阶段特征**:
- **业务到技术的映射**: 将REQUIREMENTS的业务需求转换为技术设计
- **端到端路径**: 描述从用户交互到系统响应的完整价值路径
- **技术决策记录**: 关键技术选择有明确理由

**完成标准**: 架构清晰 ∧ 接口明确 ∧ 数据流完整

### 2.3 VERIFICATION（验证阶段）- TDD主场

> 🔗 **Constitutional Reference**: 本阶段实现 `P4-VerificationAsRefinement` 和 `P5-AcceptanceCriteriaDriven` 原则（详见 `SPEC_ACA_CORE_PRINCIPLES.md`）

#### 阶段定位的深层含义

**不是事后检查，而是计划先行**：
```
传统模式（Testing）:
  需求 → 设计 → 编码 → 测试（事后检查，发现问题时代码已写完）

ASF的TDD-First（Verification）:
  需求 → 设计 → 验证规划 → 编码（验收标准先行，一次做对）
                    ↑
                TDD主场
```

**关键区别**：
- VERIFICATION不是代码完成后的"测试"
- 而是代码编写前的"验收规划"
- 定义"什么样的实现才算成功"，而非"实现完了怎么测"

**是需求的深化，不是设计的附属**：

VERIFICATION在三阶段中的战略地位：
- **从需求角度**：把Business语言转化为Acceptance语言
  - 需求：用户要能"快速登录"
  - 验证：登录响应时间<3秒，成功率≥99.9%
- **从设计角度**：验证设计约束在验收标准中可验证
  - 设计：采用JWT token机制
  - 验证：token有效期验证、刷新机制验证
- **从实现角度**：验收标准是实现的唯一真实源头
  - 验收：登录3次失败后锁定账户15分钟
  - 实现：必须实现失败计数器和时间锁定逻辑

**形式化表达**：
```
VERIFICATION_Positioning :=
  Requirements_Refinement (需求深化) ∧
  Design_Validation (设计校验) ∧
  Implementation_Guidance (实现指南)

where:
  Requirements_Refinement := Business_Language → Acceptance_Language
  Design_Validation := Design_Constraints ⊆ Verifiable_Criteria
  Implementation_Guidance := Acceptance_Criteria = SSOT_For_Code
```

#### 核心目标（重新定义）

**定义"如何验证"的深层含义**：

**不是定义"如何写测试代码"**（那是Session 4的事）：
- ❌ 误解：VERIFICATION阶段写测试代码
- ✅ 正确：VERIFICATION阶段规划验收标准和测试策略
- 📌 边界：Plan-Only，产出规划文档，不产出代码

**而是定义"什么样的实现才算成功"**（验收标准）：
- 成功标准的业务维度：用户体验、业务价值
- 成功标准的技术维度：性能、可靠性、安全性
- 成功标准的质量维度：可测试性、可维护性

**并规划"如何验证这个成功"**（测试策略）：
- 测试金字塔：70%单元 + 20%集成 + 10%E2E
- 测试场景：BDD格式的Given-When-Then
- 验证路径：TDD执行顺序和验收门禁

**形式化目标**：
```
VERIFICATION_Goals :=
  Define_Success_Criteria (定义成功标准) ∧
  Plan_Verification_Strategy (规划验证策略) ∧
  Guide_TDD_Execution (指导TDD执行)

Success_Criteria := {
  Business_Acceptance: 业务验收条件（GOAL/SC）,
  Technical_Acceptance: 技术验收指标（NFR/AICTXT）,
  Quality_Acceptance: 质量验收标准（Test Pyramid）
}

Verification_Strategy := {
  Test_Layers: 单元/集成/E2E分层策略,
  Test_Scenarios: BDD场景定义,
  Execution_Path: TDD执行路径规划
}

TDD_Guidance := {
  Red: 定义失败条件（测试场景的失败状态）,
  Green: 定义成功条件（验收标准的通过状态）,
  Refactor: 定义优化策略（代码规范和重构方向）
}
```

#### Plan-Only原则（新增）

**为什么VERIFICATION是Plan-Only**：

```
核心原则: VERIFICATION阶段只产出规划，不产出代码

理由1: 避免实现偏差 (Prevent Implementation Drift)
  问题: AI看到需求后倾向于"立即写代码"
  后果: 缺少验收标准约束，容易过度设计或偏离需求
  方案: 强制先定验收标准，避免"写了再说，不行再改"

理由2: 确保可验证性 (Ensure Verifiability)
  问题: 设计可能不可验证（例如：模块耦合度高，难以Mock）
  后果: 测试难以编写，质量无法保证
  方案: 验收标准倒推设计约束，确保设计可验证

理由3: 支持TDD循环 (Enable TDD Cycle)
  问题: 如果VERIFICATION阶段写代码，Session 4做什么？
  后果: 职责混乱，TDD循环不完整
  方案: VERIFICATION产出TDD蓝图，Session 4执行Red-Green-Refactor
```

**Plan-Only的边界**：
```
Plan-Only_Boundary :=
  ✅ 允许产出:
    - 验收规划文档 (GOAL/SC)
    - 测试策略文档 (AICTXT)
    - 证据口径定义（Evidence）
    - 质量门禁定义（Quality Gate）
    - 执行路径规划 (STRUCT)
    - 伪代码示例（仅用于说明TDD策略，标注"示例，不可执行"）

  ❌ 禁止产出:
    - 实际代码（.py, .js, .java等源文件）
    - 测试用例实现（test_*.py等测试文件）
    - 数据库脚本（migration文件、SQL文件）
    - 配置文件实现（.env, config.json等）

  ⚠️ 灰色地带（慎用）:
    - 接口定义（API spec）：允许YAML/JSON schema，但不可执行
    - 数据模型（Data Model）：允许ER图和字段定义，但不产出ORM代码
```

**形式化约束**：
```
∀ artifact ∈ VERIFICATION_Stage:
  Executable(artifact) = false  // 不可直接执行
  ∧ Compilable_To_ExecSpec(artifact) = true  // 可编译为Session 3的ExecSpec
  ∧ Guidable_For_Session4(artifact) = true  // 可指导Session 4的TDD实现
```

#### 阶段语义（深化）

**测试策略（Test Strategy）的深层含义**：

**传统理解**：定义单元/集成/E2E的层次划分
**深层含义**：定义"如何分层验证需求的实现"

```
Test_Strategy_Depth :=
  Layer_Definition (层次定义) ∧
  Coverage_Planning (覆盖规划) ∧
  TDD_Red_Definition (Red定义)

Layer_Definition := {
  Unit_Tests: 验证单个函数/方法的正确性（70%比例）,
  Integration_Tests: 验证模块间协作的正确性（20%比例）,
  E2E_Tests: 验证端到端用户场景的正确性（10%比例）
}

Coverage_Planning := {
  Critical_Path: 核心业务路径必须覆盖（P0优先级）,
  Edge_Cases: 边界条件和异常情况覆盖（P1优先级）,
  Happy_Path: 正常业务流程覆盖（P2优先级）
}

TDD_Red_Definition := {
  Failure_Conditions: 定义"什么情况下测试应该失败",
  Error_Messages: 定义"失败时的错误信息",
  Retry_Strategy: 定义"失败后的重试策略"
}
```

**与TDD的连接**：
- Red（写失败测试）：测试策略定义了"哪些场景应该测试"
- Green（写最简代码）：测试策略指导了"代码实现的优先级"
- Refactor（优化代码）：测试策略保证了"重构不破坏功能"

**测试场景（Test Scenario）的深层含义**：

**传统理解**：定义BDD场景（Given-When-Then）
**深层含义**：定义"可执行的验收标准"

```
Test_Scenario_Depth :=
  BDD_Scenarios (BDD场景) ∧
  Acceptance_Mapping (验收映射) ∧
  TDD_Green_Definition (Green定义)

BDD_Scenarios := {
  Given: 前置条件（系统状态、数据准备）,
  When: 操作触发（用户动作、系统事件）,
  Then: 预期结果（验收标准的具体体现）
}

Acceptance_Mapping := {
  Business_Scenario → Technical_Test_Case,
  User_Story_AC → BDD_Then_Statement,
  NFR_Requirement → Performance_Test_Scenario
}

TDD_Green_Definition := {
  Success_Conditions: 定义"什么情况下测试应该通过",
  Success_Metrics: 定义"通过的量化指标"（性能、准确率等）,
  Success_Evidence: 定义"通过的证据"（日志、截图、报告）
}
```

**与验收标准的关系**：
- GOAL（验收目标）→ Test_Scenario（测试场景）：一对多映射
- SC（成功标准）→ Then（预期结果）：一对一对应
- 测试场景是验收标准的可执行化

**执行路径（Execution Path）的深层含义**：

**传统理解**：定义开发与测试的执行策略
**深层含义**：定义"如何从验收标准推导到代码实现"

```
Execution_Path_Depth :=
  Implementation_Order (实现顺序) ∧
  TDD_Cycle_Planning (TDD循环规划) ∧
  Refactor_Strategy (重构策略)

Implementation_Order := {
  Priority_Based: 按验收标准优先级排序（P0 → P1 → P2）,
  Dependency_Based: 按模块依赖关系排序（底层 → 上层）,
  Risk_Based: 按技术风险排序（高风险先验证）
}

TDD_Cycle_Planning := {
  Red_First: 先写测试用例（基于Test_Scenario）,
  Green_Minimal: 写最简代码让测试通过（基于Acceptance_Criteria）,
  Refactor_Continuous: 持续重构优化（基于Code_Standards）
}

Refactor_Strategy := {
  Code_Standards: 代码规范和最佳实践（PEP8, ESLint等）,
  Design_Patterns: 设计模式应用建议（Factory, Strategy等）,
  Performance_Optimization: 性能优化方向（缓存、异步等）
}
```

**与Session 4的桥梁**：
- VERIFICATION定义执行路径 → Session 4按路径实现
- 执行路径=TDD蓝图 → Session 4执行Red-Green-Refactor
- Plan（VERIFICATION）→ Do（Session 4）→ Check（验收）→ Act（优化）

#### 阶段特征（重新阐述）

**TDD驱动（重新定义）**：

**不仅是"测试先行"，更是"验收标准先行"**：
```
TDD_Driven_Redefined :=
  Acceptance_First (验收先行) ∧
  Design_Constrained_By_Acceptance (设计受验收约束) ∧
  Implementation_Guided_By_Acceptance (实现由验收指导)

Acceptance_First := {
  定义顺序: 需求 → 设计 → 验收标准 → 代码,
  而非: 需求 → 设计 → 代码 → 测试（事后补）
}

Design_Constrained := {
  可验证性约束: 设计必须满足验收标准的可验证性,
  示例: 可测试性要求 → 模块解耦、依赖注入
}

Implementation_Guided := {
  唯一真实源: 验收标准是实现的SSOT，而非需求文档,
  通过标准: 代码实现满足验收标准即为"完成"
}
```

**传统TDD vs ASF的TDD-First**：
| 维度 | 传统TDD | ASF的TDD-First |
|------|---------|----------------|
| **先行内容** | 单元测试代码 | 验收标准文档 |
| **驱动对象** | 函数/方法实现 | 完整功能实现 |
| **覆盖层次** | 主要单元测试 | 单元+集成+E2E全覆盖 |
| **与需求关系** | 间接（通过代码） | 直接（验收标准映射需求）|
| **阶段定位** | 编码阶段 | 编码前的规划阶段 |

**可执行性（重新解释）**：

**不是"可直接运行"（那是Session 4的事）**：
```
Executability_Clarified :=
  ¬Direct_Execution (不可直接执行) ∧
  ExecSpec_Compilable (可编译为ExecSpec) ∧
  TDD_Task_Derivable (可推导为TDD任务)

Direct_Execution := false
  // VERIFICATION文档不是代码，不能直接python/node执行

ExecSpec_Compilable := true
  // 可编译为Session 3的ExecSpec（MasterConstraints/MasterPlan/MasterDashboard + SubPlans + work_items.md）

TDD_Task_Derivable := true
  // Session 4可根据VERIFICATION文档生成TDD任务清单
```

**而是"可转化为Session 4的TDD任务清单"**：

转化链路：
```
VERIFICATION文档 (spec/verification/*.md)
    ↓ Session 3编译
ExecSpec (ExecSpecMasterConstraints.md + ExecSpecMasterPlan.md + ExecSpecMasterDashboard.md + SubPlans + work_items.md)
    ↓ Session 4执行
TDD任务清单 (Task 1: Red → Task 2: Green → Task 3: Refactor)
    ↓ AI Agent执行
代码 + 测试用例
```

**可执行性的三个层次**：
1. **文档层可执行**：结构化、机器可读（YAML Front Matter）
2. **规划层可执行**：可编译为ExecSpec
3. **实现层可执行**：Session 4可据此生成代码

**质量保障（重新强调）**：

**不是事后的质量检查，而是事前的质量规划**：
```
Quality_Assurance_Proactive :=
  Quality_Planning (质量规划) ∧
  Quality_Front_Loading (质量前置) ∧
  Quality_By_Design (设计质量)

Quality_Planning := {
  Test_Coverage_Plan: 70/20/10金字塔覆盖规划,
  Quality_Gates: 验收门禁定义（通过率、性能指标）,
  Risk_Mitigation: 高风险点的验证策略
}

Quality_Front_Loading := {
  早期发现: 验收标准难定义 → 需求模糊（风险前置暴露）,
  早期验证: 设计可验证性检查 → 避免后期返工,
  早期约束: 验收标准倒推设计 → 确保质量可控
}

Quality_By_Design := {
  可测试性: 设计必须支持测试（模块解耦、接口清晰）,
  可验证性: 验收标准必须可量化（性能指标、成功率）,
  可追溯性: 验收标准必须追溯到需求（端到端可追溯）
}
```

**通过验收标准确保"做正确的事"**：
- 传统质量保障：做完了检查对不对（事后）
- ASF质量保障：先定义对不对的标准（事前）
- 核心差异：从"发现问题"到"避免问题"

#### 完成标准（扩展）

```
VERIFICATION_Complete :=
  Acceptance_Criteria_Defined (验收标准已定义) ∧
  Test_Strategy_Planned (测试策略已规划) ∧
  Execution_Path_Clear (执行路径清晰) ∧
  ExecSpec_Compilable (可编译为ExecSpec) ∧
  Plan_Only_Compliant (符合Plan-Only原则)

where:
  Acceptance_Criteria_Defined := {
    GOAL完整性: 所有VS都有对应的GOAL,
    SC可验证性: 所有GOAL都有可量化的SC,
    优先级明确: GOAL/SC的P0/P1/P2优先级已标注
  }

  Test_Strategy_Planned := {
    分层清晰: 70/20/10金字塔明确,
    场景完整: BDD场景覆盖核心路径,
    Mock策略: 依赖Mock/Stub策略已定义
  }

  Execution_Path_Clear := {
    实现顺序: 基于优先级和依赖的实现顺序已规划,
    TDD循环: Red-Green-Refactor的执行步骤已明确,
    验收门禁: 每个阶段的通过标准已定义
  }

  ExecSpec_Compilable := {
    格式规范: Front Matter完整，YAML可解析,
    依赖清晰: 追溯链完整（GOAL → VS → US）,
    可编译性: Session 3可顺利编译为ExecSpec
  }

  Plan_Only_Compliant := {
    无代码产出: 检查spec/verification/无.py/.js等源文件,
    无测试实现: 检查无test_*.py等测试用例文件,
    伪代码标注: 所有代码示例都标注"示例，不可执行"
  }
```

**验收清单**（供Session 2 AI Agent自检）：
- [ ] 所有GOAL都有明确的SC（成功标准）
- [ ] 所有SC都是可量化的（有数字/百分比/时间等指标）
- [ ] 测试策略符合70/20/10金字塔
- [ ] BDD场景覆盖核心业务路径
- [ ] 执行路径规划考虑了依赖关系和优先级
- [ ] 无任何代码实现产出（符合Plan-Only原则）
- [ ] 可顺利编译为ExecSpec（格式规范、依赖清晰）

### 2.4 阶段边界与信息流

**阶段边界定义**:
- **REQUIREMENTS → DESIGN**: 业务需求到技术设计的映射边界
  - REQUIREMENTS输出业务需求和验收标准
  - DESIGN输入业务需求，输出技术设计
- **DESIGN → VERIFICATION**: 设计到执行的映射边界
  - DESIGN输出系统设计和接口定义
  - VERIFICATION输入设计方案，输出测试与执行策略
- **VERIFICATION → 代码实现（Session 4）**: 文档到代码实现的边界
  - VERIFICATION输出测试场景与执行策略（Plan-only）
  - 代码实现阶段（Session 4）按测试驱动开发

**信息传递原则**:
- **单向依赖**: 下游阶段依赖上游阶段输出，上游不依赖下游
- **追溯性**: 每个下游制品必须标注源自哪个上游制品
- **完整性**: 上游阶段完成并通过质量门禁后，才能进入下游阶段

**语言演化规律**:
- **REQUIREMENTS**: 100%业务语言，技术术语密度0%
- **DESIGN**: 80%业务语言 + 20%技术概念，业务逻辑为主
- **VERIFICATION**: 技术导向，可直接映射到代码与测试（Session 4）

### 2.5 ExecSpec 映射层与迭代归档（Session 3/4）

**定位**：
- ExecSpec 是 `spec/` 的执行映射层（Session 3 编译，Session 4 执行），
  不是第三套 artifact 体系。

**当前工作包（Current）**：
- 位置：`_exec_specs/_current/`
- 组成：`master/`（全局控制文档）+ `_subplans_slices/`（每个 slice 含 `exec_spec_sub_plan.md` + `exec_evidence.md`）
  + `_subplans_non_slice/` + `_iteration_control/`

**归档工作包（Archive）**：
- 位置：`_exec_specs/_archive_<ARCHIVE_KEY>/`（只读；整包归档）
- `<ARCHIVE_KEY>` 采用 `YYYYMMDD_HHMM`（本地时间，24小时制），不是新的 ID 体系（见 `SPEC_ARCHIVE_KEY_SSOT.md`）。

**Spec 归档对齐**：
- 当前：`spec/verification/<slice_id>/`
- 归档：`spec/_verification_archive_<ARCHIVE_KEY>/<slice_id>/`（见 `SPEC_ARCHIVE_KEY_SSOT.md`）

---

## 3. Artifact概念

### 3.1 Artifact定义

**Artifact（制品）**: 软件开发过程中产生的可追溯、可验证的文档化实体

**核心属性**:
- **可追溯性**: 每个artifact有唯一标识符，建立来源和派生关系
- **可验证性**: artifact内容可通过客观方法验证正确性
- **文档化**: artifact以结构化文档形式存在（非口头、非临时笔记）
- **演化性**: artifact可随项目演化而更新，保持版本历史

### 3.2 Artifact分类

**按阶段分类**:
- **REQUIREMENTS阶段artifact**: 表达业务需求和验收标准
- **DESIGN阶段artifact**: 表达技术设计和系统结构
- **VERIFICATION阶段artifact**: 表达测试策略与执行策略

**按级别分类**:
- **L1级artifact**: 简洁表达，核心要素，快速可读
- **L2级artifact**: 标准详细度，完整业务上下文
- **L3级artifact**: 审计级详细，全面覆盖，追溯链完整

### 3.3 Artifact依赖链（Dependency Chain）

**依赖链定义**: Artifact之间通过派生关系形成的追溯链路

**追溯原则**:
- **根节点原则**: 每个阶段有根artifact（如REQUIREMENTS的User Story），无上游依赖
- **派生原则**: 除根节点外，每个artifact必须有明确的上游源artifact
- **传递性**: 如果A派生B，B派生C，则C可追溯到A（传递追溯链）
- **完整性**: 追溯链不能断裂，孤立artifact视为无效

**依赖链价值**:
- **变更影响分析**: 通过追溯链分析需求变更的影响范围
- **质量追溯**: 从代码问题反向追溯到设计和需求
- **覆盖性验证**: 验证所有需求是否都有对应的设计和实现

**依赖链示例**（抽象表示）:
```
需求artifact (根)
    ↓ (派生)
设计artifact
    ↓ (派生)
实施artifact
    ↓ (指导)
代码实现
```

---

## 4. Producer-Consumer协作模式（哼哈二将）

### 4.1 角色定义

ASF体系定义两个协作角色，形成"一个干、一个查"的质量保障机制。

**CRAFT（哼 - Producer）**: 生产者角色
- **职责**: 定义"如何创建"artifact，指导AI Agent生产文档
- **核心价值**: 提供创建指导，确保产出符合规范
- **比喻**: "哼将"开路，负责"干活"

**CONSTRAINT（哈 - Consumer）**: 消费者角色
- **职责**: 定义"如何验收"artifact，检查产出质量
- **核心价值**: 提供验收标准，确保质量达标
- **比喻**: "哈将"守门，负责"查验"

### 4.2 协作机制

**PDCA闭环**:
```
Plan → CRAFT提供创建指导
  ↓
Do → AI Agent按CRAFT生产artifact
  ↓
Check → CONSTRAINT验收artifact质量
  ↓
Act → 根据验收结果决策（通过/重试/升级）
```

**双重角色切换**:
- **生产阶段**: AI Agent以CRAFT为指导，扮演Producer角色创建artifact
- **验收阶段**: AI Agent以CONSTRAINT为标准，扮演Consumer角色检查质量
- **角色分离**: 同一AI Agent在不同阶段切换角色，避免"既当运动员又当裁判"

**零耦合原则**（关键架构原则）:
- **CRAFT和CONSTRAINT文件本身零耦合**:
  - CRAFT文件**不引用**CONSTRAINT文件
  - CONSTRAINT文件**不引用**CRAFT文件
  - 两者完全独立，可单独修改和演化
- **仅通过artifact（产出结果）间接关联**:
  - CRAFT指导生产artifact
  - CONSTRAINT验收artifact
  - 耦合点：artifact本身（两者都关心同一个artifact的结构和内容）
- **零耦合价值**:
  - **独立演化**: CRAFT和CONSTRAINT可独立更新，互不影响
  - **职责单一**: Producer只管"怎么做"，Consumer只管"怎么验"
  - **可替换性**: 可单独替换CRAFT或CONSTRAINT实现，只要artifact规范不变

### 4.3 跨阶段一致性

**CRAFT与CONSTRAINT的对齐**:
- **同一阶段**: CRAFT（REQUIREMENTS）和CONSTRAINT（REQUIREMENTS）必须对齐
- **同一级别**: CRAFT-L1和CONSTRAINT-L1的要求必须一致
- **互补性**: CRAFT定义"做什么"，CONSTRAINT定义"检查什么"，两者互补无矛盾

**三阶段 × 三级别矩阵**:
```
           L1-CRAFT    L1-CONSTRAINT
           L2-CRAFT    L2-CONSTRAINT
           L3-CRAFT    L3-CONSTRAINT
              ↓            ↓
         (Producer)   (Consumer)
           "哼"         "哈"
           干活         查验
```

### 4.4 AI Coding Agent执行指导

**明确角色定位**:
- 读取CRAFT时 → 进入Producer模式 → 理解"我应该创建什么，如何组织"
- 读取CONSTRAINT时 → 进入Consumer模式 → 理解"我应该检查什么，如何验收"

**避免角色混淆**:
- ❌ 错误：同时加载CRAFT和CONSTRAINT，导致角色混淆
- ✅ 正确：先读CRAFT生产，完成后读CONSTRAINT验收

**哼哈二将协作价值**:
- **分工明确**: Producer专注生产，Consumer专注验收
- **质量保障**: 双重角色确保"既要做好，又要查好"
- **可追溯性**: 生产和验收标准分离，便于审计和改进
