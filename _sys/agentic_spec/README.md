# Agentic Spec Library

本目录收录Agentic Craft Alignment（ACA）的宪法级规范，定义AI与人工协作时必须遵守的不变量、分级执行宪章以及命名权威体系。所有工程级操作文档在引用ACA条款时，应从这里确认约束来源。

---

## 🏛️ 架构原则

### 完全自依赖

⚠️ **关键约束**: 本目录实现**完全自依赖**，所有文档只引用本目录内的文件，不依赖任何外部内容。

### 四层架构

```
┌─────────────────────────────────────────────────────────────┐
│ Layer 1: Constitutional Axioms（宪法公理层）                 │
├─────────────────────────────────────────────────────────────┤
│ SPEC_ACA_CORE_PRINCIPLES.md                                 │
│ └─ 四大不变量 (I1-I4)、PDCA契约、紧急处理机制                │
└─────────────────────────────────────────────────────────────┘
                        ↓ (引用)
┌─────────────────────────────────────────────────────────────┐
│ Layer 2: Framework Core Concepts（框架基础层）              │
├─────────────────────────────────────────────────────────────┤
│ SPEC_FRAMEWORK_CORE_CONCEPTS.md                             │
│ └─ L1/L2/L3定义、三阶段模型、Artifact概念、Producer-Consumer│
│ SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md                    │
│ └─ 3个metadata文件标准格式、阶段进度追踪（Stage 1/2/3）      │
└─────────────────────────────────────────────────────────────┘
                        ↓ (引用)
┌─────────────────────────────────────────────────────────────┐
│ Layer 3: Domain Authority（领域核心层）                      │
├─────────────────────────────────────────────────────────────┤
│ SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md                       │
│ └─ 命名体系：PREFIX, SN, NNN, Front Matter                  │
│ SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md                      │
│ └─ 内容体系：语义职责、核心元素、双向工程                     │
└─────────────────────────────────────────────────────────────┘
                        ↓ (引用)
┌─────────────────────────────────────────────────────────────┐
│ Layer 4: Level Authority（级别权威层）                       │
├─────────────────────────────────────────────────────────────┤
│ SPEC_ACA_L[1-3]_CHARTER.md (3个)                            │
│ └─ 约束参数、验收标准、追溯链、质量门禁                       │
│ SPEC_ARTIFACT_NAMING_L[1-3]_AUTHORITY.md (3个)             │
│ └─ 各级别命名强制要求、权威要求（Authority Requirements）、验收标准 │
│ SPEC_ARTIFACT_CONTENT_L[1-3]_AUTHORITY_*.md (9个)          │
│ └─ 各级别内容深度要求（按阶段拆分：REQ/DESIGN/VERIFICATION）          │
└─────────────────────────────────────────────────────────────┘
```

**单向依赖原则**: 下层只能引用上层，禁止反向依赖

**⚠️ 关键概念区分: "宪法" vs "原则指导"**

| 层级 | 文件名特征 | 定位 | SSOT要求 |
|------|-----------|------|---------|
| **Layer 1-3** | 不含L1/L2/L3 | ⚖️ **宪法层** - 抽象概念和核心定义 | 🔒 严格SSOT |
| **Layer 4** | 文件名含L1/L2/L3 | 📋 **原则指导层** - 帮助落地的实用指南 | ✅ 允许适度重复 |

**Layer 4特殊定位说明**（文件名含L1/L2/L3）:
- **CHARTER文档（L1/L2/L3_CHARTER.md）**: 定位为"**Constitutional原则在具体级别的落地指导**"，**不是宪法**
  - ✅ 允许包含具体内容（如artifact列表、检查点数量）- 让AI Agent"立刻看懂"
  - ✅ 允许适度违背SSOT原则（与AUTHORITY文档有适度重复）- 确保文档自完备性
  - ✅ 设计理念：可用性 > 完美抽象，务实主义 > 教条主义
- **AUTHORITY文档（L1/L2/L3_AUTHORITY.md）**: 定位为"**权威要求（Authority Requirements）**"，定义各级别的强制要求和验收标准
  - ✅ 详细定义每个artifact的命名格式、Front Matter字段、内容要求
  - ✅ 作为权威源，但允许与CHARTER有适度重复

**宪法层文件（Layer 1-3，不含L1/L2/L3在文件名中）**:
- `SPEC_ACA_CORE_PRINCIPLES.md` - 100%框架无关的宪法公理
- `SPEC_FRAMEWORK_CORE_CONCEPTS.md` - AGENTIC SPEC FORGE（ASF）体系基础概念（仍属宪法层）
- `SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` - Metadata文件标准格式（宪法层）
- `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` - 命名体系核心概念（宪法层）
- `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` - 内容体系核心概念（宪法层）

---

## 📂 文件清单

### Layer 1: Constitutional Axioms（1个文件）

| 文件 | 职责 |
|------|------|
| `SPEC_ACA_CORE_PRINCIPLES.md` | 定义四大不变量、PDCA契约、Producer/Consumer协议，是所有后续规范的母法 |

### Layer 2: Framework Core（2个文件）

| 文件 | 职责 |
|------|------|
| `SPEC_FRAMEWORK_CORE_CONCEPTS.md` | 定义L1/L2/L3约束级别、三阶段模型（REQUIREMENTS/DESIGN/VERIFICATION）、Artifact概念、Producer-Consumer协作模式（哼哈二将） |
| `SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` | 定义3个metadata文件的标准格式（registry/variables/dashboard），提供阶段进度与意图追踪（Stage 1/2/3） |

#### 🎯 TDD-First 宪法级原则

ASF 框架的"验收标准驱动"哲学由两个宪法级原则支撑（详见 `SPEC_ACA_CORE_PRINCIPLES.md`）：

- **P4-VerificationAsRefinement**: 验证作为需求的深化
  - VERIFICATION 不是事后检查，而是需求深化 + 设计校验 + 实现指南
  - 验收标准难定义 → 需求模糊（风险识别器）

- **P5-AcceptanceCriteriaDriven**: 验收标准驱动
  - 验收标准是实现的唯一真实来源（SSOT for Implementation）
  - Plan-Only 原则：Stage 3 只产出规划，Session 4 才产出代码

**应用**: 这两个原则贯穿 CRAFT/CONSTRAINT/SKILL 三大支柱，确保 AI 先定义"什么算成功"再写代码。

### Layer 3: Domain Authority（2个文件）

| 文件 | 职责 |
|------|------|
| `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` | 定义命名体系核心术语：PREFIX权威清单、SN/NNN格式、Front Matter结构、value_path四向度、Artifact Host File规范 |
| `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` | 定义12种artifact的语义职责、核心元素、双向工程原则（artifact↔code）、通用质量标准 |

### Layer 4: Level Authority（15个文件）

**Charter文档（3个）**:
| 文件 | 职责 |
|------|------|
| `SPEC_ACA_L1_CHARTER.md` | L1-STREAMLINED执行宪章：4-6项质量门禁，TraceDepth=1，≥95%通过阈值 |
| `SPEC_ACA_L2_CHARTER.md` | L2-BALANCED执行宪章：6-10项质量门禁，Function Point追溯，协作节点与并行控制 |
| `SPEC_ACA_L3_CHARTER.md` | L3-RIGOROUS执行宪章：10-15项质量门禁，SD/CONTRACT、INVEST评估、WBS与关键路径 |

**NAMING AUTHORITY文档（3个）**:
| 文件 | 职责 |
|------|------|
| `SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` | L1命名权威：必备文件名、前缀、最小追溯字段 |
| `SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` | L2命名权威：Function Point、Task Sequence、value_path验证映射 |
| `SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md` | L3命名权威：审计矩阵、关键路径、Blocker档案（结构一致，深度最严） |

**CONTENT AUTHORITY文档（9个，按阶段拆分）**:
| 文件 | 职责 |
|------|------|
| `SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md` | L1 REQUIREMENTS阶段内容规范（US/AC/NFR） |
| `SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_DESIGN.md` | L1 DESIGN阶段内容规范（VS/SD/DM/UID/CONTRACT） |
| `SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_VERIFICATION.md` | L1 VERIFICATION阶段内容规范（STRUCT/AICTXT/GOAL/SC） |
| `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md` | L2 REQUIREMENTS阶段内容规范（US/AC/NFR） |
| `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_DESIGN.md` | L2 DESIGN阶段内容规范（VS/SD/DM/UID/CONTRACT） |
| `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_VERIFICATION.md` | L2 VERIFICATION阶段内容规范（STRUCT/AICTXT/GOAL/SC） |
| `SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_REQUIREMENTS.md` | L3 REQUIREMENTS阶段内容规范（US/AC/NFR） |
| `SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_DESIGN.md` | L3 DESIGN阶段内容规范（VS/SD/DM/UID/CONTRACT） |
| `SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_VERIFICATION.md` | L3 VERIFICATION阶段内容规范（STRUCT/AICTXT/GOAL/SC） |

---

## 📊 AUTHORITY文档组织策略（聚合vs拆分）

### NAMING AUTHORITY（聚合版 - 3个文件）

**组织方式**: 每个Level一个完整文件（横向结构）

| Level | 文件 | 行数 | 结构 |
|-------|------|------|------|
| L1 | SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md | 310行 | 定位→要求→执行→验收 |
| L2 | SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md | 392行 | 定位→要求→执行→验收 |
| L3 | SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md | 402行 | 定位→要求→执行→验收 |

**不拆分理由**:
1. **大小适中**: 均<500行，单文件阅读体验良好
2. **横向结构**: 不按阶段组织，而是横向定义所有artifact的命名规则
3. **整体参考**: Front Matter规范、ID管理规则需要整体理解

**使用模式**: 选定Level后，读取完整的NAMING_AUTHORITY文件，横向参考所有artifact命名规则

---

### CONTENT AUTHORITY（拆分版 - 9个文件）

**组织方式**: 按Level×Stage拆分（3级×3阶段=9个文件）

| Level | REQUIREMENTS | DESIGN | VERIFICATION | 合计（如不拆分） |
|-------|--------------|--------|----------------|-----------------|
| **L1** | 179行 | 175行 | 212行 | 566行 |
| **L2** | 158行 | 223行 | 213行 | 594行 |
| **L3** | 158行 | 266行 | 336行 | **760行（过大）** |

**拆分理由**:
1. **避免过大**: L3如不拆分会达760行，影响阅读和Token效率
2. **按阶段加载**: 工作流按REQUIREMENTS→DESIGN→VERIFICATION顺序执行，只需加载当前阶段
3. **内容独立**: 三阶段内容相对独立，可分别演化和维护

**使用模式**: 按"Level+Stage"组合加载对应文件
```
REQUIREMENTS阶段 → SPEC_ARTIFACT_CONTENT_L{level}_AUTHORITY_REQUIREMENTS.md
DESIGN阶段       → SPEC_ARTIFACT_CONTENT_L{level}_AUTHORITY_DESIGN.md
VERIFICATION阶段 → SPEC_ARTIFACT_CONTENT_L{level}_AUTHORITY_VERIFICATION.md
```

---

### 工作流加载路径示例

**场景: L2-BALANCED级别，执行DESIGN阶段**

```markdown
Step 1: 加载命名规范（完整）
  └─ SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md
     - 获取VS/SD/DM/UID/CONTRACT的命名规则（UID条件化）
     - 获取Front Matter必填字段（id, sn, source_*, related_*）

Step 2: 加载内容规范（仅DESIGN阶段）
  └─ SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_DESIGN.md
     - 获取VS的value_path四维度要求（每维3-5点）
     - 获取SD的序列图详细要求（含异常处理）
     - 获取DM的数据模型要求（含索引建议）
     - 获取SD的系统设计要求（交互时序 + 架构概览 + 关键取舍）

Step 3: 按规范创建artifact
  └─ 命名符合NAMING规范 + 内容符合CONTENT规范
```

---

### 权威来源说明

| 系统 | 权威来源 | 组织方式 | 避免漂移策略 |
|------|---------|---------|-------------|
| **CHARTER** | 3个聚合文件 | 条款式结构 | 无拆分版本，保持条款完整性 |
| **NAMING** | 3个聚合文件 | 横向结构 | 无拆分版本，单一来源 |
| **CONTENT** | 9个拆分文件 | 按阶段拆分 | **无聚合版本，防止双轨漂移** |

**核心原则**:
- 每个系统只有一种组织方式（聚合或拆分）
- 避免"聚合版vs拆分版"同时存在导致的维护漂移
- CONTENT选择拆分是因为单文件会过大（L3达760行）且支持按阶段加载

---

## 🔗 引用关系图

```
SPEC_ACA_CORE_PRINCIPLES.md (Layer 1)
    ↓
SPEC_FRAMEWORK_CORE_CONCEPTS.md (Layer 2)
    ├─ § 1: L1/L2/L3约束级别梯度
    ├─ § 2: 三阶段模型（REQUIREMENTS/DESIGN/VERIFICATION）
    ├─ § 3: Artifact概念（定义、分类、依赖链）
    └─ § 4: Producer-Consumer协作模式（哼哈二将）

SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md (Layer 2)
    ├─ § 2-4: 3个metadata文件标准格式（registry/variables/dashboard）
    └─ § 4.3: spec_dashboard.md 模板（意图追踪仅含 Stage 1/2/3 推敲）
         ↓
    ┌────┴────┐
    ↓         ↓
NAMING_CORE   CONTENT_CORE (Layer 3)
    │             │
    │             └─ 引用FRAMEWORK § 2（三阶段）
    │             └─ 引用FRAMEWORK § 3.1（Artifact定义）
    │
    └─ 引用FRAMEWORK § 3.1（Artifact定义）
         ↓
    ┌────┴────────────┐
    ↓                 ↓
L[1-3]_CHARTER    L[1-3]_AUTHORITY (Layer 4)
    │                 │
    ├─ 引用FRAMEWORK § 1.X (L1/L2/L3定义)
    └─ 引用NAMING/CONTENT CORE
```

---

## 📋 建议阅读路径

1. **掌握宪法**: 先通读 `SPEC_ACA_CORE_PRINCIPLES.md`，掌握宪法级不变量。
2. **理解框架**: 阅读 `SPEC_FRAMEWORK_CORE_CONCEPTS.md`，理解L1/L2/L3梯度模型和三阶段模型。
3. **理解metadata**: 阅读 `SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md`，理解3个metadata文件的标准格式与 Stage 1/2/3 追踪口径。
4. **选择级别**: 根据项目目标选择 L1/L2/L3 宪章，明确约束梯度。
5. **理解命名**: 阅读 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`，理解artifact命名体系。
6. **理解内容**: 阅读 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md`，理解artifact语义职责和双向工程。
7. **权威要求（Authority Requirements）**: 对照对应等级的 NAMING_L[1-3]_AUTHORITY 和 CONTENT_L[1-3]_AUTHORITY，确保产出的artifact既命名正确又内容完整。

---

## ⚖️ 职责分离说明

- **NAMING规范**: 管"叫什么" - 定义artifact的ID格式、Front Matter、文件名约定
- **CONTENT规范**: 管"写什么" - 定义artifact正文应包含的语义元素、必需章节、质量标准
- **METADATA规范**: 管"如何追踪" - 定义3个metadata文件的标准格式（registry/variables/dashboard），支持全局状态管理与 Stage 1/2/3 阶段追踪
- **CRAFT层**: 管"怎么组织" - 定义文档结构、目录层级、分类粒度（下游阶段层，不作为本目录权威依赖）
- **CONSTRAINT层**: 管"如何检查" - 定义Quality Gate和验收标准（下游阶段层，不作为本目录权威依赖）

---

## 🔐 SOLID原则遵守

### Single Responsibility (单一职责)
- 每个CORE文档只定义一个领域的概念（FRAMEWORK/NAMING/CONTENT各司其职）
- FRAMEWORK定义"是什么"，NAMING/CONTENT定义"如何标识/包含什么"

### Open/Closed (开闭原则)
- 框架对扩展开放（可增加L4/L5级别），对修改封闭（核心概念不变）

### Liskov Substitution (里氏替换)
- L1/L2/L3完全独立，可单独使用；允许在同一项目中从L1逐步升级到L2/L3，但升级不构成跨级别文档依赖

### Interface Segregation (接口隔离)
- NAMING和CONTENT不直接依赖，只通过artifact间接关联

### Dependency Inversion (依赖倒置)
- 下层依赖上层抽象（AUTHORITY依赖CORE_CONCEPTS），不依赖具体实现

### SSOT原则的务实平衡
- **纯宪法层（CORE_PRINCIPLES/FRAMEWORK_CORE）**: 严格遵守SSOT，100%单一真相源
- **CHARTER文档（L1/L2/L3_CHARTER.md）**: 允许适度违背SSOT
  - **理由**: CHARTER是"落地指导"而非"纯宪法"，需要自完备性确保AI Agent可用性
  - **平衡**: 包含具体内容（如artifact列表）与AUTHORITY有适度重复，但避免使用者跨文件查找
  - **原则**: 务实主义 > 教条主义，可用性 > 完美抽象
- **AUTHORITY文档**: 作为“强制要求/验收要求”的权威源，与CHARTER互补而非冲突

---

## 📊 完全自依赖验证

✅ **验证时间**: 2025-12-10
✅ **验证结果**: PASS

**验证清单**:
- ✅ **本目录内文档间无外部依赖**: 所有`.md`引用都在agentic_spec目录内，无跨目录文档引用
- ✅ 引用链路清晰：CORE → AUTHORITY → 应用层
- ✅ 单向依赖正确（无反向引用）
- ✅ 20个MD文件，4层架构完整
