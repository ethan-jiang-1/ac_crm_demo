# SPEC 命名规范 L1 级权威定义

> **🎯 文档定位**: L1-STREAMLINED 级别命名执行要求的唯一权威定义源
> **🔑 核心对象**: 本级别命名针对 **Artifact (制品)** - 软件开发过程中产生的可追溯文档化实体
> **📋 核心价值**: 定义最小必要命名集的详细执行要求，为快速原型和个人项目提供轻量级追溯能力
> **🔗 引用依赖**:
> - 核心概念定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`
> - 遵循 SOLID 原则: 本文档只定义 L1 级执行要求，不重复核心概念

---

## 1. L1 级别定位与约束

### 1.1 L1 核心对象与 Artifact 清单

L1 级别命名的核心对象是 **Artifact**（制品）- 软件开发过程中产生的文档化实体。

**L1-STREAMLINED 支持以下 12 个 artifacts**（完整定义见 CORE_CONCEPTS.md Section 1.6）：

**REQUIREMENTS 阶段**：US, AC, NFR (3个)
**DESIGN 阶段**：VS, SD, DM, UID, CONTRACT (5个)
**VERIFICATION 阶段**：STRUCT, AICTXT, GOAL, SC (4个)

**L1 级别补充说明**：
- DESIGN 阶段以 VS（Vertical Slice）作为评审入口；VERIFICATION 的 GOAL/SC 默认以 `primary_us/source_us` 为追溯 SSOT，`source_vs` 仅为可选横向校验
- GOAL 强制为统一汇聚点
- CONTRACT 支持简化版接口契约定义（基础接口定义 + 请求/响应格式）
- 溯源主要通过 source_* 字段实现（STRUCT/AICTXT 不使用追溯字段）
- 不需要独立“测试套件”类 artifact；验证组织可通过 AICTXT 的固定章节与 SC 的结构化分组表达

#### 核心原则
- **三阶段流程**：REQUIREMENTS(US+AC+NFR) → DESIGN(VS+SD+DM+UID+CONTRACT) → VERIFICATION(STRUCT+AICTXT+GOAL+SC)
- **GOAL 强制性**：每个价值流必须有至少一个 GOAL 作为开发目标汇聚点
- **一个 US 可派生 1-3 个 VS**（通过 source_us 追溯）
- **AICTXT 关联**：每条活跃的 VS 必须能明确找到适用的 AICTXT（通过 registry 或 AICTXT 正文声明覆盖/共享边界）

### 1.2 选择此级别的含义

> 💡 **自由选择原则**: 用户可根据时间资源和深度需求自主选择级别，不受项目类型限制。

**选择 L1-STREAMLINED 意味着**:
- 少维度快速验收，聚焦核心路径
- 最小化时间投入，快速完成
- 单层追溯链 (TraceDepth=1)

**适合场景参考** (非强制):
- 时间紧迫需要快速交付
- 核心功能验证优先
- 有经验用户追求高效

### 1.3 信息链路（直接/间接汇聚）

> **术语定义**:
> - **追溯主链**: 使用 `source_*` Front Matter 字段建立的正向派生链路（例: US → VS → GOAL）
> - **引用关系**: 通过正文引用或 `related_*` 字段建立的横向/治理关系，不改变追溯主链

```
US → AC (验收线)
US → SD/DM/(UID)/CONTRACT (设计输入，锚定需求)
US → VS (切片定义 + Design Inputs Index)
US → SC (Scenario Collection；追溯US；可选 `source_vs` 横向校验)
US → GOAL ← **汇聚点**（`sc_ref` 配对SC；引用STRUCT/AICTXT）
         ↑
         └─ STRUCT/AICTXT (正文引用)
```

**汇聚机制**：
- AC 通过 `source_us` 直接追溯 US（验收线）
- GOAL 通过 `primary_us/source_us` 追溯 US；`source_vs` 可选用于横向校验
- SC 通过 `primary_us/source_us` 追溯 US；GOAL 通过 `sc_ref` 指向配对 SC
- STRUCT/AICTXT 无追溯字段，GOAL 在正文中引用以获取实现约束与环境上下文

> 注：DESIGN 输入（SD/DM/(UID)/CONTRACT）属于设计输入链口径，见 `1.4`。

### 1.4 设计输入链（正文引用/一致性验证）

**定位**：本节只补齐"DESIGN 输入被如何消费/验证"，不改变 `1.3` 的追溯主链口径。

**L1 DESIGN 输入集合**：
- SD / DM / (UID) / CONTRACT 作为 DESIGN 输入资产，均通过 `source_us/related_us` 锚定需求
  - (UID) **条件化必需**：仅在需求/设计讨论存在视觉 UI 界面时创建；unclear 必须HITL
  - CONTRACT 定义接口/边界协议

**消费与验证原则**：
- GOAL/SC 在正文中引用上述设计输入（必要时引用其 ID），并以其为一致性依据
- STRUCT/AICTXT 通过正文引用承载实现约束与上下文，不承担 `source_*` 追溯责任（参见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` 的 `4.4.2/4.4.3` 相关说明）

### 1.5 Artifact 封闭性约束

> **🔒 强制约束**：L1-STREAMLINED **当前仅支持上述 12 个 artifacts**。不允许自定义新的 PREFIX 类型（如 TASK, EPIC, MODULE）。未定义的 artifact 无法汇总到 GOAL，成为信息孤岛，对开发过程无驱动力。

**禁止行为**：
- ❌ 自定义新 PREFIX（任何不在上述 12 个中的类型）
- ❌ 在 STRUCT/AICTXT 中添加 `source_*` 或 `related_*` 字段
- ❌ 修改 artifact 的语义或用途

**约束边界**：L1-STREAMLINED 当前仅支持上述 12 个 artifacts。如需支持更多 artifact 类型，应选择对应的其他级别约束定义，而非在 L1 内自定义新类型。

---

## 2. 强制要求

### 2.1 必填 Artifacts

按生产阶段顺序排列：

| Artifact | PREFIX | 生产阶段 | Front Matter 必填字段 | 说明 |
|----------|--------|---------|---------------------|------|
| User Story | `US` | REQUIREMENTS | `id`, `sn` | 用户故事，基础版，角色视角的业务需求 |
| Acceptance Criteria | `AC` | REQUIREMENTS | `id`, `sn`, `source_us` | 验收标准，基础版，验证US的简化条件 |
| Non-Functional Requirements | `NFR` | REQUIREMENTS | `id`, `sn` | 非功能需求，基础版，关键约束（语言/框架/环境） |
| Vertical Slice | `VS` | DESIGN | `id`, `sn`, `source_us` | 端到端切片，简化版，快速原型导向 |
| System Design | `SD` | DESIGN | `id`, `sn`, `source_us` | 系统设计，简化版，关键交互流程 + 关键取舍 |
| Data Model | `DM` | DESIGN | `id`, `sn`, `source_us` | 数据模型，简化版，核心数据结构 |
| User Interface Design | `UID` | DESIGN | `id`, `sn`, `source_us` | 界面设计（条件化必需；内容深度分级） |
| Interface Contract | `CONTRACT` | DESIGN | `id`, `sn`, `source_us` | 接口契约，简化版，基础接口定义+请求/响应格式 |
| Project Structure | `STRUCT` | VERIFICATION | `id`, `sn` | 项目结构，简化版，基本目录结构 |
| AI Context | `AICTXT` | VERIFICATION | `id`, `sn` | AI上下文，简化版，基础执行约束 |
| Goal | `GOAL` | VERIFICATION | `id`, `sn`, `primary_us`, `source_us` | 开发目标，简化版，快速原型目标 |
| Scenario Collection | `SC` | VERIFICATION | `id`, `sn`, `primary_us`, `source_us` | 场景集合（Given/When/Then 格式；可映射 Unit/Integration/E2E；⚡TDD核心⚡） |

#### 2.1.1 DESIGN Artifacts 级别说明

**L1-STREAMLINED 支持的 DESIGN artifacts** (5个):
- **VS (Vertical Slice)**: 垂直切片设计，端到端快速原型路径
- **SD (System Design)**: 系统设计，关键交互流程
- **DM (Data Model)**: 数据模型，核心数据结构
- **UID (User Interface Design)**: 用户界面设计，条件化必需，内容深度分级
- **CONTRACT (Interface Contract)**: 接口契约，简化版，基础接口定义 + 请求/响应格式

**L1级别限制**:
- ✅ **结构统一**: 本级别不引入额外 artifacts（结构与 L2/L3 一致；差异只体现在内容深度）
- 设计主线为 VS，快速原型导向

---

### 2.2 Front Matter 必填规范

**ID管理要求**:
- 遵循`SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`中的"ID永久占用原则"和"扫描分配机制"
- 严禁复用已生成的artifact IDs，迭代过程中必须保持引用完整性

**必填字段定义**:

| 字段 | 格式 | 示例 | 规则 |
|------|------|------|------|
| `id` | `<PREFIX>-<SN>-NNN` | `US-AUTH-001`, `VS-AUTH-001` | 2-4位PREFIX + 2-6位SN + 3位序号 |
| `sn` | `[A-Z]{2,6}` | `AUTH`, `PAY`, `MAIN` | 全大写字母,不可省略 |
| `primary_us` | `US-<SN>-XXX` | `US-AUTH-001` | GOAL/SC必填（用于稳定ID构造；必须也出现在 `source_us`） |
| `source_us` | `US-<SN>-XXX` | `US-AUTH-001` | AC/VS/SD/DM/UID/CONTRACT/GOAL/SC必填；GOAL/SC允许列表（合并时需 `merge_reason`） |
| `source_vs` | `VS-<SN>-XXX` | `VS-AUTH-001` | GOAL/SC可选（横向校验；存在则应指向相关VS） |
| `sc_ref` | `SC-<SN>-XXX` | `SC-AUTH-001` | GOAL必填（指向配对SC；SC不反向引用GOAL） |

**可选字段定义（组织网）**:

L1-STREAMLINED 支持以下 7 个可选的 `related_*` 字段，用于建立 artifacts 之间的横向关联：

| 字段 | 值类型 | 说明 | 示例 |
|------|--------|------|------|
| `related_us` | Array | 关联的 User Stories | `[US-AUTH-001, US-AUTH-002]` |
| `related_vs` | Array | 关联的 Vertical Slices | `[VS-AUTH-001, VS-PAY-001]` |
| `related_ac` | Array | 关联的 Acceptance Criteria | `[AC-AUTH-005, AC-AUTH-006]` |
| `related_nfr` | Array | 关联的 Non-Functional Requirements | `[NFR-PERF-001]` |
| `related_contract` | Array | 关联的 Contracts | `[CONTRACT-API-001]` |
| `related_sd` | Array | 关联的 System Design | `[SD-AUTH-001]` |
| `related_dm` | Array | 关联的 Data Models | `[DM-USER-001]` |

**注意事项**:
- 所有 `related_*` 字段都是**可选**的，按需使用
- `source_*` 字段用于建立纵向追溯链（派生关系），`related_*` 字段用于建立横向关联网（协作关系）
- L1 级别鼓励使用 `source_*` 字段建立核心追溯链，`related_*` 字段在需要时使用

---

**必填 Artifacts 示例**:

**US (User Story)** - 必填字段: `id` + `sn`
```yaml
---
id: US-AUTH-001
sn: AUTH
---
```

**AC (Acceptance Criteria)** - 必填字段: `id` + `sn` + `source_us`
```yaml
---
id: AC-AUTH-005
sn: AUTH
source_us: US-AUTH-001
---
```

**VS (Vertical Slice)** - 必填字段: `id` + `sn` + `source_us`
```yaml
---
id: VS-AUTH-001
sn: AUTH
source_us: US-AUTH-001
---
```



**GOAL (Goal)** - 必填字段: `id` + `sn` + `primary_us` + `source_us` + `sc_ref`
```yaml
---
id: GOAL-AUTH-001
sn: AUTH
primary_us: US-AUTH-001
source_us: US-AUTH-001
sc_ref: SC-AUTH-001
source_vs: VS-AUTH-001 # 可选（横向校验）
---
```

**SC (Scenario Collection)** - 必填字段: `id` + `sn` + `primary_us` + `source_us`
```yaml
---
id: SC-AUTH-001
sn: AUTH
primary_us: US-AUTH-001
source_us: US-AUTH-001
source_vs: VS-AUTH-001 # 可选（横向校验）
---

## Scenario: 用户登录成功

Given 用户已注册账号 "test@example.com"
When 用户输入正确的密码并点击登录
Then 系统应该返回JWT token
And 用户应该被重定向到 "/dashboard"
```

**说明**:
- SC 采用 Given-When-Then (Gherkin) 格式
- SC 默认通过 primary_us/source_us 字段追溯到 User Story
- SC 的 sn 字段与 primary_us/source_us 的 SN 对齐（`source_vs` 若存在也应一致）

**AICTXT (AI Context)** - 必填字段: `id` + `sn`
```yaml
---
id: AICTXT-AUTH-055
sn: AUTH
---
```

### 2.3 SN (Story Namespace) 规则

> **🔗 核心参考**: SN 的完整定义和语义维度见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3

**L1 级别特性**：
- **策略**: 自然分类，快速识别即可
- **数量**: 无限制，业务驱动
- **管理**: 口头共识，无需正式文档
- **MAIN**: 仅限单主题项目使用, 当鼓励多选择主题分类如果可能

### 2.4 L1 级别 value_path 使用规范

> **🔗 核心概念参考**: value_path 的通用定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7

**L1 术语**: `value_path`（VS的价值路径四向度：Value Path Four Dimensions）

**适用 Artifact**: VS (Vertical Slice)

**核心语义**: 端到端价值切片，跨层穿透技术栈，快速原型导向

**L1 标准格式**:
```yaml
---
id: VS-<SN>-NNN
sn: <SN>
source_us: US-<SN>-NNN
---

## value_path

- **前端交互**: [用户界面操作和交互流程]
- **数据流转**: [前后端数据交换和传递]
- **后端处理**: [业务逻辑处理和状态变更]
- **结果反馈**: [用户可见结果和状态呈现]
```

**L1 追溯链传递**:
```
US-AUTH-002 (REQUIREMENTS)
  ↓ source_us
VS-AUTH-001 (DESIGN - 含 value_path 四向度)
  ↓ source_us（SC/GOAL） / （可选）source_vs（横向校验）
SC-AUTH-001 (VERIFICATION - Scenario Collection；primary_us/source_us)

# GOAL作为汇聚点，其他artifacts仅基础字段：
GOAL-AUTH-045 (VERIFICATION - primary_us/source_us + sc_ref；统一汇聚点)
STRUCT-AUTH-001 (VERIFICATION - 仅基础字段)
AICTXT-AUTH-055 (VERIFICATION - 仅基础字段)
```

**L1 特征**:
- VS 必须包含 `value_path` 四向度
- SC 以 US 为主单位组织场景（`primary_us/source_us`）；可选 `source_vs` 用于横向校验 VS/value_path 一致性
- GOAL 作为统一汇聚点，通过 `primary_us/source_us` 承载追溯，并以 `sc_ref` 配对 SC
- STRUCT/AICTXT 通过内容引用和文件组织与 VS 建立关联

---

## 3. 权威要求（Authority Requirements）

### 3.1 正文标题格式

**灵活性**: front matter 的 `id` 字段才是权威标识，正文标题可以：
- 包含完整ID: `## VS-MAIN-001 用户登录功能`
- 或简化描述: `## 用户登录功能`

**约束**: 如果正文包含ID，必须与 front matter 的 `id` 一致

### 3.2 其他 Artifacts 命名

**L1级别专注策略**: L1专注于12个核心artifacts的精简级命名，通过快速交付体现价值，不依赖额外artifacts数量。

> 🧭 **GOAL/SC 宿主形态指引**: GOAL/SC 以 slice_dir 形式配对存放在 `spec/verification/[slice_id]/`（固定文件名 `goal.md`+`sc.md`；1 dir ↔ 1 GOAL+SC）；禁止聚合宿主与平铺宿主族作为默认结构。
>
> 🔁 **Stage 3 编号配对**: 同一 `SN` 下，GOAL 与 SC 共享同一套 NNN 序列（配对键 `<SN>-<NNN>`）。

### 3.3 追溯链字段

**核心原则**: L1采用最小追溯链（US → AC 需求验收线 / US → VS 价值主线 / US → GOAL/SC 验证追踪线）

**必填 Artifacts 追溯字段要求**:

| Artifact | 生产阶段 | source_us | source_vs | 说明 |
|----------|---------|-----------|-----------|------|
| **US** | REQUIREMENTS | - | - | 需求起点，无上游追溯 |
| **AC** | REQUIREMENTS | **必填** | - | 验证US，必须追溯到源US |
| **NFR** | REQUIREMENTS | - | - | 非功能需求，仅基础字段 |
| **VS** | DESIGN | **必填** | - | 设计切片，必须追溯到源US |
| **SD** | DESIGN | **必填** | ❌ 禁止 | 序列图，锚定需求（source_us/related_us）|
| **DM** | DESIGN | **必填** | ❌ 禁止 | 数据模型，锚定需求（source_us/related_us）|
| **UID** | DESIGN | **必填** | ❌ 禁止 | 界面设计，锚定需求（source_us/related_us）|
| **STRUCT** | VERIFICATION | - | - | 项目结构，仅基础字段 |
| **GOAL** | VERIFICATION | **必填** | 可选 | 开发目标，统一汇聚点（`primary_us/source_us/sc_ref`；`source_vs` 横向校验） |
| **AICTXT** | VERIFICATION | - | - | AI上下文，仅基础字段 |
| **SC** | VERIFICATION | **必填** | 可选 | Scenario Collection（`primary_us/source_us`；`source_vs` 横向校验） |

### 3.4 禁止行为

| 禁止内容 | 说明 |
|---------|------|
| ❌ **缺少Front Matter** | 所有artifacts必须有`id`+`sn`; AC/VS/SD/DM/UID/CONTRACT必须有`source_us`; GOAL必须有`primary_us/source_us/sc_ref`；SC必须有`primary_us/source_us`（`source_vs`可选） |
| ❌ **省略SN** | 禁止`VS-001`格式,必须`VS-<SN>-001` |
| ❌ **追溯链断裂** | AC/VS必须有`source_us`指向有效US; GOAL/SC必须覆盖有效US且结构合规（若存在 `source_vs`，则必须指向有效VS） |
| ❌ **VERIFICATION阶段过度追溯** | STRUCT/AICTXT禁止source_*/related_*字段，遵循宪法级规范 |

---
