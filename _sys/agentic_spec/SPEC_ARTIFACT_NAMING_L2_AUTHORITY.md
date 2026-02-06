# SPEC 命名规范 L2 级权威定义

> **🎯 文档定位**: L2-BALANCED 级别命名执行要求的唯一权威定义源
> **🔑 核心对象**: 本级别命名针对 **Artifact (制品)** - 软件开发过程中产生的可追溯文档化实体
> **📋 核心价值**: 定义全量命名和完整追溯链的详细执行要求，为团队协作和商业项目提供标准化流程
> **🔗 引用依赖**:
> - 核心概念定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`
> - 遵循 SOLID 原则: 本文档只定义 L2 级执行要求，不重复核心概念
>
> ⚠️ **VERIFICATION 边界**: VERIFICATION 阶段为 Plan-only（规划验收口径），不产出代码

---

## 1. L2 级别定位与约束

### 1.1 L2 核心对象与 Artifact 清单

L2 级别命名的核心对象是 **Artifact**（制品）- 软件开发过程中产生的文档化实体。

**L2-BALANCED 支持统一的 12 个 artifacts**（结构与 L1/L3 一致；差异仅体现在内容深度）：

**REQUIREMENTS 阶段**：US, AC, NFR (3个)
**DESIGN 阶段**：VS, SD, DM, UID, CONTRACT (5个)
**VERIFICATION 阶段**：STRUCT, GOAL, AICTXT, SC (4个)

**L2 级别 Artifact 说明**：
- 结构与 L1/L3 保持一致（统一 12 项）；L2 的差异体现在内容深度与约束强度
- CONTRACT 为标准版（更完整的接口定义、错误处理与边界说明）
- AICTXT 必须包含固定章节（Verification Organization/Mapping），用于验证组织与证据口径
- SC 仍保持核心地位（TDD/BDD 口径承载）

#### 核心原则
- **三阶段流程**：REQUIREMENTS(US+AC+NFR) → DESIGN(VS+SD+DM+UID+CONTRACT) → VERIFICATION(STRUCT+AICTXT+GOAL+SC)
- **GOAL 强制性**：每个价值流必须有至少一个 GOAL 作为开发目标汇聚点
- **一个 US 可派生 1-3 个 VS**（通过 source_us 追溯）
- **AICTXT 关联**：每条活跃的 VS 必须能明确找到适用的 AICTXT（通过 registry 或 AICTXT 正文声明覆盖/共享边界）

### 1.2 选择此级别的含义

> 💡 **自由选择原则**: 用户可根据时间资源和深度需求自主选择级别，不受项目类型限制。

**选择 L2-BALANCED 意味着**:
- 适中维度标准验收，兼顾主要方面
- 标准时间投入，平衡质量与效率
- 双层追溯链 (TraceDepth=2)

**适合场景参考** (非强制):
- 需要标准化流程保障
- 团队协作需要清晰追溯
- 质量与效率平衡考量

### 1.3 信息链路（直接/间接汇聚）

> **术语定义**:
> - **追溯主链**: 使用 `source_*` Front Matter 字段建立的正向派生链路（例: US → VS → GOAL）
> - **引用关系**: 通过正文引用或 `related_*` 字段建立的横向/治理关系，不改变追溯主链

```
US → AC (验收线)
US → VS → SD/DM/(UID)/CONTRACT (设计细节)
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

> 注：DESIGN 输入（SD/DM/(UID)/CONTRACT）属于实现输入链路口径，见 `1.4`。

### 1.4 设计输入链（正文引用/一致性验证）

**定位**：本节只补齐"DESIGN 输入被如何消费/验证"，不改变 `1.3` 的追溯主链口径。

**L2 DESIGN 输入集合**：
- SD / DM / (UID) / CONTRACT 作为 DESIGN 输入资产，均通过 `source_us/related_us` 锚定需求
  - (UID) **条件化必需**：仅在需求/设计讨论存在视觉 UI 界面时创建；unclear 必须HITL
  - CONTRACT 定义接口/边界协议；架构概览/关键模块/关键接口/关键数据流归入 SD（System Design）
  - 注：`source_vs` 可用于 VERIFICATION（GOAL/SC 横向校验 VS），但不是拆分/追溯 SSOT

**消费与验证原则**：
- GOAL/SC 在正文中引用上述设计输入（必要时引用其 ID），并以其为一致性依据
- 验证映射与验证组织由 AICTXT 固定章节承载（Verification Organization/Mapping）

### 1.5 Artifact 封闭性约束

> **🔒 强制约束**：L2-BALANCED **仅支持统一的 12 个 artifacts**。不允许自定义新的 PREFIX 类型。未定义的 artifact 无法汇总到 GOAL，成为信息孤岛，对开发过程无驱动力。

**禁止行为**：
- ❌ 自定义新 PREFIX（任何不在上述 12 个中的类型）
- ❌ 在 STRUCT/AICTXT 中添加 `source_*` 或 `related_*` 字段
- ❌ 修改 artifact 的语义或用途

**约束边界**：L2-BALANCED 仅支持上述 12 个 artifacts。不支持在 L2 内自定义新类型。

---

## 2. 强制要求

### 2.1 必填 Artifacts (核心追溯链)

按生产阶段顺序排列：

| Artifact | PREFIX | 生产阶段 | Front Matter 必填字段 | 说明 |
|----------|--------|---------|---------------------|------|
| User Story | `US` | REQUIREMENTS | `id`, `sn`, `related_ac`(至少1个) | 用户故事，完整版，团队协作核心需求定义 |
| Acceptance Criteria | `AC` | REQUIREMENTS | `id`, `sn`, `source_us` | 验收标准，完整版，每个US 3-5个AC，必须追溯到US |
| Non-Functional Requirements | `NFR` | REQUIREMENTS | `id`, `sn` | 非功能需求，完整版，全面性能/安全/可用性约束 |
| Vertical Slice | `VS` | DESIGN | `id`, `sn`, `source_us` | 端到端切片，完整版，团队协作导向，设计阶段技术实现路径 |
| System Design | `SD` | DESIGN | `id`, `sn`, `source_us` | 系统设计，完整版，交互时序 + 架构概览 + 关键数据流 |
| Data Model | `DM` | DESIGN | `id`, `sn`, `source_us` | 数据模型，完整版，全面数据设计与关系建模 |
| User Interface Design | `UID` | DESIGN | `id`, `sn`, `source_us` | 界面设计（条件化必需；内容深度分级） |
| Interface Contract | `CONTRACT` | DESIGN | `id`, `sn`, `source_us` | 接口契约，标准版，完整接口定义 + 请求/响应格式 + 错误处理 |
| Project Structure | `STRUCT` | VERIFICATION | `id`, `sn` | 项目结构，完整版，标准化模块化组织 |
| Goal | `GOAL` | VERIFICATION | `id`, `sn`, `primary_us`, `source_us` | 开发目标，完整版，团队协作导向，统一汇聚点 |
| AI Context | `AICTXT` | VERIFICATION | `id`, `sn` | AI上下文，完整版，团队协作约束与共享知证体系 |
| Scenario Collection | `SC` | VERIFICATION | `id`, `sn`, `primary_us`, `source_us` | Scenario Collection（Given/When/Then；可映射 Unit/Integration/E2E；⚡TDD核心⚡；`source_vs` 可选横向校验） |

#### 2.1.1 DESIGN Artifacts 级别说明

**L2-BALANCED 支持的 DESIGN artifacts** (5个):
- **VS (Vertical Slice)**: 垂直切片设计，端到端技术实现路径
- **SD (System Design)**: 系统设计，详细交互设计与数据流
- **DM (Data Model)**: 数据模型，全面数据设计与关系建模
- **UID (User Interface Design)**: 用户界面设计，条件化必需，内容深度分级
- **CONTRACT (Interface Contract)**: 接口契约，标准版，完整接口定义 + 请求/响应格式 + 错误处理


---

### 2.2 Front Matter 必填规范

**ID管理要求**:
- 遵循`SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`中的"ID永久占用原则"和"扫描分配机制"
- 严禁复用已生成的artifact IDs，L2双向追溯网中必须保持引用完整性

| 字段 | 格式 | 示例 | 规则 |
|------|------|------|------|
| `id` | `<PREFIX>-<SN>-NNN` | `US-AUTH-002`, `VS-PAY-025` | 2-4位PREFIX + 2-6位SN + 3位序号 |
| `sn` | `[A-Z]{2,6}` | `AUTH`, `PAY`, `MAIN` | 全大写字母,不可省略 |
| `source_*` | `<PREFIX>-<SN>-XXX` | `source_us: US-AUTH-002` | 指向直接上游artifact |
| `related_*` | 列表 | `related_sd: [SD-AUTH-025]` | 指向相关artifacts |

**可选字段定义（组织网）**:

L2-BALANCED 支持以下 7 个可选的 `related_*` 字段，用于建立 artifacts 之间的横向关联：

| 字段 | 值类型 | 说明 | 示例 |
|------|--------|------|------|
| `related_us` | Array | 关联的 User Stories | `[US-AUTH-002, US-AUTH-003]` |
| `related_vs` | Array | 关联的 Vertical Slices | `[VS-AUTH-001, VS-PAY-001]` |
| `related_ac` | Array | 关联的 Acceptance Criteria | `[AC-AUTH-005, AC-AUTH-006]` |
| `related_nfr` | Array | 关联的 Non-Functional Requirements | `[NFR-PERF-001]` |
| `related_sd` | Array | 关联的 System Design | `[SD-AUTH-001]` |
| `related_dm` | Array | 关联的 Data Models | `[DM-USER-001]` |
| `related_uid` | Array | 关联的 UID ID列表（可选） | `[UID-AUTH-001, UID-PAY-001]` |

**注意事项**:
- 所有 `related_*` 字段都是**可选**的，按需使用
- `source_*` 字段用于建立纵向追溯链（派生关系），`related_*` 字段用于建立横向关联网（协作关系）
- L2不支持 `related_contract` 字段
- L2 级别采用双向追溯网（source派生链 + related组织网），提供标准追溯能力

---

**必填 Artifacts 示例** (统一12个artifacts):

**US (User Story)** - 必填字段: `id` + `sn` + `related_ac`(至少1个)
```yaml
---
id: US-AUTH-002
sn: AUTH
related_ac: [AC-AUTH-005, AC-AUTH-006]
---
```

**AC (Acceptance Criteria)** - 必填字段: `id` + `sn` + `source_us`
```yaml
---
id: AC-AUTH-005
sn: AUTH
source_us: US-AUTH-002
---
```

**VS (Vertical Slice)** - 必填字段: `id` + `sn` + `source_us`
```yaml
---
id: VS-AUTH-001
sn: AUTH
source_us: US-AUTH-002
---
```

**STRUCT (Project Structure)** - 必填字段: `id` + `sn`
```yaml
---
id: STRUCT-AUTH-001
sn: AUTH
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

**AICTXT (AI Context)** - 必填字段: `id` + `sn`
```yaml
---
id: AICTXT-AUTH-055
sn: AUTH
---
```

### 2.3 SN (Story Namespace) 规则

> **🔗 核心参考**: SN 的完整定义和语义维度见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3

**L2 级别特性**：
- **策略**: 团队讨论域建模，需要领域专家参与
- **数量**: 无限制，团队共识决策
- **管理**: 在需求文档顶部正式记录域定义
- **MAIN**: 仅限单主题项目, 完全不推荐, 绝对鼓励多选择主题分类

### 2.4 L2 级别 value_path 使用规范

> 🔗 **核心概念参考**: value_path 的通用定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7

**L2 术语**: `value_path`（VS 的价值路径四向度；用于端到端价值切片表达）

**适用 Artifact**:
- VS (Vertical Slice) - 必用：在 VS 中写 `value_path` 四向度
- AICTXT (AI Context) - 必用：在 AICTXT 的固定章节中写 Verification Mapping（验证组织与证据口径）

**核心语义**:
- VS 负责定义端到端价值路径（D1/D2/D3/D4）
- AICTXT 负责把四向度映射为可执行的验证方式与证据口径（固定标题 + 固定表格），供编译/巡检/履约侧机械读取

**L2 标准格式**（示例）

**VS 中的 value_path**:
```yaml
---
id: VS-<SN>-NNN
sn: <SN>
source_us: US-<SN>-NNN
---

## value_path

- D1 前端交互: ...
- D2 数据流转: ...
- D3 后端处理: ...
- D4 结果反馈: ...
```

**AICTXT 中的 Verification Mapping（固定章节）**:
```md
## Verification Organization

### Verification Mapping

| Dimension | Primary Verification | Evidence |
|----------|----------------------|----------|
| D1 | E2E | 运行命令 + 截图/录屏/日志指针 |
| D2 | API | 请求/响应样例 + 断言输出 |
| D3 | Unit | 测试用例清单 + 通过报告 |
| D4 | Integration | 集成测试报告 + 关键链路证据 |
```

**L2 追溯链传递**（结构统一后）:
```
US (REQUIREMENTS)
  ↓ source_us
VS (DESIGN - 含 value_path 四向度)
  ↓ source_us（GOAL/SC；默认） / （可选）source_vs（横向校验）
GOAL / SC (VERIFICATION)

# STRUCT/AICTXT 为组织型：通过内容引用与文件组织建立关联
STRUCT
AICTXT (含 Verification Organization/Mapping 固定章节)
```

**L2 特征**:
- VS 必须包含 `value_path` 四向度
- AICTXT 必须包含固定章节与固定表格（Verification Organization/Mapping）
- GOAL 作为统一汇聚点，通过 `primary_us/source_us` 承载追溯，并以 `sc_ref` 配对 SC（`source_vs` 可选横向校验）

---

## 3. 权威要求（Authority Requirements）

### 3.1 正文标题格式

**灵活性**: front matter 的 `id` 字段才是权威标识，正文标题可以：
- 包含完整ID: `## US-AUTH-002 用户登录功能`
- 或简化描述: `## 用户登录功能`

**约束**: 如果正文包含ID，必须与 front matter 的 `id` 一致

### 3.2 其他 Artifacts 命名

> 🧭 **GOAL 宿主形态指引**: GOAL blocks 分散维护在 slice_dir（`spec/verification/[slice_id]/goal.md`；固定文件名；1 file ↔ 1 block）；其他宿主文件仅引用 GOAL ID，不得重复定义。
>
> 🔁 **Stage 3 编号配对**: 同一 `SN` 下，GOAL 与 SC 共享同一套 NNN 序列（配对键 `SN-NNN`）。

**L2级别专注策略**: L2专注于统一的12个核心artifacts的平衡级命名，通过内容质量体现复杂度（深度/门禁/追溯），不依赖额外artifacts数量。

**扩展约束**: L2-BALANCED 支持统一12个核心artifacts。不支持在L2级别自定义新类型。

### 3.3 追溯链字段

**核心原则**: L2采用双向追溯网（source派生链 + related组织网）

**必填 Artifacts 追溯字段要求**:

| Artifact | 生产阶段 | source_us | source_vs | related_* | 说明 |
|----------|---------|-----------|-----------|-----------|------|
| **US** | REQUIREMENTS | - | - | `related_ac` **必填** | 需求起点，必须关联下游AC |
| **AC** | REQUIREMENTS | **必填** | - | - | 验证US，必须追溯到源US |
| **NFR** | REQUIREMENTS | - | - | 推荐 | 非功能需求，可选关联其他artifacts |
| **VS** | DESIGN | **必填** | - | 推荐 | 设计切片，必须追溯到源US |
| **SD/DM** | DESIGN | **必填** | ❌ 禁止 | - | 设计输入，锚定需求（source_us/related_us）|
| **UID** | DESIGN | **必填** | ❌ 禁止 | `related_dm`(L2+可选) | 界面设计，锚定需求（source_us/related_us）|
| **CONTRACT** | DESIGN | **必填** | ❌ 禁止 | - | 接口契约，锚定需求（source_us/related_us） |
| **STRUCT** | VERIFICATION | - | - | - | 项目结构，仅基础字段，禁止追溯字段 |
| **GOAL** | VERIFICATION | **必填** | 可选 | - | 开发目标（`primary_us/source_us/sc_ref`；`source_vs` 可选横向校验） |
| **AICTXT** | VERIFICATION | - | - | - | AI上下文，仅基础字段，禁止追溯字段 |
| **SC** | VERIFICATION | **必填** | 可选 | - | Scenario Collection（Given/When/Then；可映射 Unit/Integration/E2E；`source_vs` 可选横向校验） |

### 3.4 禁止行为

| 禁止内容 | 说明 |
|---------|------|
| ❌ **缺少Front Matter** | 核心12个artifacts必须有`id`+`sn`+必要追溯字段 |
| ❌ **追溯链断裂** | 核心追溯链artifacts必须有正确的`source_*`或`related_*` |
| ❌ **省略SN** | 禁止`US-001`格式,必须`US-<SN>-001` |
| ❌ **source多值** | `source_*` 默认只能指向单个上游；仅 GOAL/SC 的 `source_us` 允许列表（合并时需 `merge_reason`） |

---

## 4. 使用建议和场景指导

### 4.1 L2平衡级配置

L2级别专注于统一12个核心artifacts的平衡级命名，提供标准追溯能力：

**核心配置**:
- **核心artifacts**: US, AC, NFR, VS, SD, DM, UID, CONTRACT, STRUCT, GOAL, AICTXT, SC (12个)
- **追溯深度**: 2层级标准追溯链
- **质量标准**: 平衡级完整性和可追溯性

### 4.2 典型项目场景示例

1. **标准商业应用**:
   - 配置: 12个核心artifacts + 标准追溯链
   - 特点: 平衡级质量标准，支持团队协作

2. **前后端分离项目**:
   - 配置: 12个核心artifacts + 增强 System Design 深度
   - 特点: 清晰数据模型和序列图设计

3. **中等复杂度系统**:
   - 配置: 12个核心artifacts + 完整追溯网
   - 特点: 标准追溯深度，支持持续集成

---

## 5. 验收标准

### 5.1 最低要求 (必须满足)

- [ ] **核心12个artifacts命名完整**
  - US, AC, NFR, VS, SD, DM, UID, CONTRACT, STRUCT, GOAL, AICTXT, SC 都有 `id` + `sn`
  - front matter 格式正确

- [ ] **核心追溯链可用 (派生链)**
  - AC 有 `source_us` 指向有效US
  - VS 有 `source_us` 指向有效US
  - SD/DM/UID/CONTRACT 有 `source_us`（或 `related_us`）指向有效US
  - GOAL/SC 有 `primary_us/source_us`（且 GOAL 有 `sc_ref`）；`source_vs` 若存在则指向有效VS
  - STRUCT/AICTXT 仅有基础字段，禁止追溯字段
  - 能通过source字段追踪完整派生链路

- [ ] **验证组织基本建立（AICTXT 固定结构）**
  - AICTXT 包含 `## Verification Organization` / `### Verification Mapping` 固定章节与固定 3 列表格
  - 如 AICTXT 为共享上下文，正文需声明覆盖的VS范围及共享准则

- [ ] **双向引用网基本建立**
  - US 有 `related_ac`(至少1个)
  - VS 有至少一个 `related_*` 字段（如 related_sd/related_dm/related_uid）

---
