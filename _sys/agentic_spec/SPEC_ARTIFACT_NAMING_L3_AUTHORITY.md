# SPEC 命名规范 L3 级权威定义

> **🎯 文档定位**: L3-RIGOROUS 级别命名执行要求的唯一权威定义源
> **🔑 核心对象**: 本级别命名针对 **Artifact (制品)** - 软件开发过程中产生的可追溯文档化实体
> **📋 核心价值**: 定义溯源级命名的详细执行要求，为关键系统和高合规项目提供完整追溯链和决策记录能力
> **🔗 引用依赖**:
> - 核心概念定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`
> - 遵循 SOLID 原则: 本文档只定义 L3 级执行要求，不重复核心概念
>
> ⚠️ **VERIFICATION 边界**: VERIFICATION 阶段为 Plan-only（规划验收口径），不产出代码

---

## 1. L3 级别定位与约束

### 1.1 L3 核心对象与 Artifact 清单

L3 级别命名的核心对象是 **Artifact**（制品）- 软件开发过程中产生的文档化实体。

**L3-RIGOROUS 支持统一的 12 个 artifacts**（结构与 L1/L2 一致；差异仅体现在内容深度与门禁强度）：

**REQUIREMENTS 阶段**：US, AC, NFR (3个)
**DESIGN 阶段**：VS, SD, DM, UID, CONTRACT (5个)
**VERIFICATION 阶段**：STRUCT, GOAL, AICTXT, SC (4个)

**L3 级别补充说明**：
- 结构与 L1/L2 保持一致（统一 12 项）；L3 的差异体现在内容深度与门禁强度（性能/安全/合规/审计等）
- CONTRACT 为审计级接口契约（更完整的接口定义、版本管理与错误处理）
- AICTXT 必须包含固定章节（Verification Organization/Mapping），作为验证组织与证据口径的唯一权威
- 关键决策记录不再单独用 artifact 承载：写入 SD（System Design）的“Decision Log/Tradeoffs”小节即可

#### 核心原则
- **三阶段流程**：REQUIREMENTS(US+AC+NFR) → DESIGN(VS+SD+DM+UID+CONTRACT) → VERIFICATION(STRUCT+AICTXT+GOAL+SC)
- **GOAL 强制性**：每个价值流必须有至少一个 GOAL 作为开发目标汇聚点
- **一个 US 可派生 1-3 个 VS**（通过 source_us 追溯）
- **AICTXT 关联**：每条活跃的 VS 必须能明确找到适用的 AICTXT（通过 registry 或 AICTXT 正文声明覆盖/共享边界）
- **CONTRACT 必填**：所有接口边界必须有正式契约定义（DESIGN阶段产物）

### 1.2 选择此级别的含义

> 💡 **自由选择原则**: 用户可根据时间资源和深度需求自主选择级别，不受项目类型限制。

**选择 L3-RIGOROUS 意味着**:
- 多维度全面验收，深度覆盖
- 充足时间投入，完整性优先
- 多层追溯链 (TraceDepth=3+)

**适合场景参考** (非强制):
- 需要完整决策追溯
- 高合规性验证需求
- 追求全面覆盖的深度工作

### 1.3 信息链路（直接/间接汇聚，溯源级）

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

> 注：CONTRACT 属于 DESIGN 的边界治理输入；其追溯口径见 `1.4`。

### 1.4 设计输入链（正文引用/一致性验证）

**定位**：本节只补齐"DESIGN 输入被如何消费/验证"，不改变 `1.3` 的追溯主链口径。

**L3 DESIGN 输入集合（分层表达）**：
- **设计输入（Design Inputs）**：SD / DM / (UID) / CONTRACT
  - (UID) **条件化必需**：仅在需求/设计讨论存在视觉 UI 界面时创建；unclear 必须HITL
- **治理输入（Governance Inputs）**：CONTRACT（边界治理）
  - CONTRACT：接口边界治理节点，定义可验证的外部行为协议；通过 `source_us/related_us` 锚定需求，可选 `related_sd`/`related_dm`；
    不要求 SC 通过字段追溯到 CONTRACT

**消费与验证原则**：
- GOAL/SC 在正文中引用上述设计输入（必要时引用其 ID），并以其为一致性依据
- 治理输入（CONTRACT）用于强化一致性/合规性/边界验证与影响分析，但不改变 VS 主线与 `source_*` 追溯口径

### 1.5 Artifact 封闭性约束

> **🔒 强制约束**：L3-RIGOROUS **当前仅支持统一的 12 个 artifacts**。不允许自定义新的 PREFIX 类型。未定义的 artifact 无法汇总到 GOAL，成为信息孤岛，对开发过程无驱动力。

**禁止行为**：
- ❌ 自定义新 PREFIX（任何不在上述 12 个中的类型）
- ❌ 在 STRUCT/AICTXT 中添加 `source_*` 或 `related_*` 字段
- ❌ 跳过 CONTRACT（接口契约必填，DESIGN阶段产物）

**说明**：L3-RIGOROUS 是当前框架的最高级别。未来如需扩展，应创建新的级别定义（如 L4-EXTREME）而非在现有级别中自定义新类型。

---

## 2. 强制要求

### 2.1 必填 Artifacts (溯源级核心链)

**说明**: L3 要求统一的12个核心 artifacts 必须命名，确保完整溯源链（深度/门禁/追溯更严格，但不新增类型/不改变结构数量）。

按生产阶段顺序排列：

| Artifact | PREFIX | 生产阶段 | Front Matter 必填字段 | 说明 |
|----------|--------|---------|---------------------|------|
| User Story | `US` | REQUIREMENTS | `id`, `sn`, `related_ac`(至少1个) | 用户故事，溯源级，完整角色视角 + 合规需求，必须建立下游关联 |
| Acceptance Criteria | `AC` | REQUIREMENTS | `id`, `sn`, `source_us` | 验收标准，溯源级，可追溯性 + 全面验证条件，必须追溯到源US |
| Non-Functional Requirements | `NFR` | REQUIREMENTS | `id`, `sn` | 非功能需求，溯源级，完整合规性 + 性能/安全/可用性全覆盖 |
| Vertical Slice | `VS` | DESIGN | `id`, `sn`, `source_us` | 端到端切片，溯源级，完整价值链 + 追溯要求，设计阶段技术实现路径 |
| System Design | `SD` | DESIGN | `id`, `sn`, `source_us`, `related_contract`(推荐) | 系统设计，溯源级，可追溯性 + 完整交互设计与关键取舍 |
| Data Model | `DM` | DESIGN | `id`, `sn`, `source_us` | 数据模型，溯源级，数据治理 + 完整关系建模与约束管理 |
| User Interface Design | `UID` | DESIGN | `id`, `sn`, `source_us` | 界面设计（条件化必需；内容深度分级） |
| Interface Contract | `CONTRACT` | DESIGN | `id`, `sn`, `source_us` | 接口契约，溯源级，完整接口定义 + 请求/响应格式 + 版本管理 + 错误处理 |
| Project Structure | `STRUCT` | VERIFICATION | `id`, `sn` | 项目结构，溯源级，合规性 + 企业级组织结构与模块化设计 |
| Goal | `GOAL` | VERIFICATION | `id`, `sn`, `primary_us`, `source_us` | 开发目标，溯源级，完整版 + 企业级目标管理，统一汇聚点 |
| AI Context | `AICTXT` | VERIFICATION | `id`, `sn` | AI上下文，溯源级，完整版 + 企业级执行语境与合规约束 |
| Scenario Collection | `SC` | VERIFICATION | `id`, `sn`, `primary_us`, `source_us` | Scenario Collection（Given/When/Then；可映射 Unit/Integration/E2E；⚡TDD核心⚡；`source_vs` 可选横向校验） |

#### 2.1.1 DESIGN Artifacts 级别说明

**L3-RIGOROUS 支持的 DESIGN artifacts** (5个):
- **VS (Vertical Slice)**: 垂直切片设计，端到端完整实现路径
- **SD (System Design)**: 系统设计，完整交互设计与数据流
- **DM (Data Model)**: 数据模型，审计级数据设计与关系建模
- **UID (User Interface Design)**: 用户界面设计，条件化必需，内容深度分级
- **CONTRACT (Interface Contract)**: 接口契约，审计级接口定义与版本管理

**L3级别要求**:
- ✅ 所有DESIGN artifacts支持完整追溯链
- ✅ 关键取舍需可审计：写入 SD 的 Key Decisions/Tradeoffs，并给出 Evidence 指针
- ✅ CONTRACT必填，定义所有接口边界（支持可选追溯字段）

---

### 2.2 Front Matter 必填规范

**ID管理要求**:
- 遵循`SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`中的"ID永久占用原则"和"扫描分配机制"
- 严禁复用已生成的artifact IDs，L3溯源级追溯网中必须保持引用完整性

**基础字段** (所有 artifacts 必填):

| 字段 | 格式 | 示例 | 规则 |
|------|------|------|------|
| `id` | `<PREFIX>-<SN>-NNN` | `US-AUTH-002`, `VS-PAY-025` | 2-4位PREFIX + 2-6位SN + 3位序号 |
| `sn` | `[A-Z]{2,6}` | `AUTH`, `PAY`, `MAIN` | 全大写字母,不可省略 |

**追溯字段** (根据 artifact 类型必填):

| 字段类型 | 格式 | 示例 | 说明 |
|---------|------|------|------|
| `source_*` | `<PREFIX>-<SN>-XXX` | `source_us: US-AUTH-002` | 指向直接上游artifact (单个) |
| `related_*` | 列表 | `related_ac: [AC-AUTH-005, AC-AUTH-006]` | 指向相关artifacts (多个) |

**可选字段定义 (组织网)**:

| 字段 | 值类型 | 说明 | 示例 |
|------|--------|------|------|
| `related_us` | Array | 关联的 User Stories | `[US-AUTH-002, US-AUTH-003]` |
| `related_vs` | Array | 关联的 Vertical Slices | `[VS-AUTH-001, VS-PAY-001]` |
| `related_ac` | Array | 关联的 Acceptance Criteria | `[AC-AUTH-005, AC-AUTH-006]` |
| `related_nfr` | Array | 关联的 Non-Functional Requirements | `[NFR-PERF-001]` |
| `related_contract` | Array | 关联的 Contracts | `[CONTRACT-API-001]` |
| `related_sd` | Array | 关联的 System Design | `[SD-AUTH-001]` |
| `related_dm` | Array | 关联的 Data Models | `[DM-USER-001]` |
| `related_uid` | Array | 关联的 UID ID列表（可选） | `[UID-AUTH-001, UID-PAY-001]` |

**注意事项**:
- 所有 `related_*` 字段都是**可选**的，按需使用
- `source_*` 字段用于建立纵向追溯链（派生关系），`related_*` 字段用于建立横向关联网（协作关系）
- L3 级别采用完整追溯网（source派生链 + related组织网），提供溯源级追溯能力

---

**必填 Artifacts 示例** (L3核心12个artifacts):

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

**CONTRACT (Interface Contract)** - 必填字段: `id` + `sn` + `source_us`，可选字段: `related_sd`/`related_dm`
```yaml
---
id: CONTRACT-AUTH-002
sn: AUTH
source_us: US-AUTH-002
---
```

### 2.3 SN (Story Namespace) 规则

> **🔗 核心参考**: SN 的完整定义和语义维度见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3

**L3 级别特性**：
- **策略**: DDD 战略设计，由 bounded context 决定
- **管理**: 通过 `spec/spec_artifacts_registry.md` 的 `## Story Namespace（SN）注册表`
- **MAIN**: 严格禁止（必须按域划分）
- **原则**: 正式域架构，严格治理

**SN 注册表要求**（`spec/spec_artifacts_registry.md` 的 `## Story Namespace（SN）注册表`）：
- 每个域的职责声明（bounded context 定义）
- 域边界和依赖关系
- 核心域/支撑域/通用域分类（DDD 战略设计）
- 域演化历史（以变更记录/版本历史留痕）

### 2.4 L3 级别 value_path 使用规范

> 🔗 **核心概念参考**: value_path 的通用定义见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7

**L3 术语**: `value_path`（VS 的价值路径四向度；审计级端到端价值切片表达）

**适用 Artifact**:
- VS (Vertical Slice) - 必用：在 VS 中写 `value_path` 四向度（更严格的边界/异常/性能/安全说明）
- AICTXT (AI Context) - 必用：在 AICTXT 的固定章节中写 Verification Mapping（验证组织与证据口径，审计级）

**L3 强制点**:
- VS 的 value_path 需覆盖关键异常路径、边界条件与关键NFR关注点（性能/安全/合规）
- AICTXT 必须包含固定章节与固定表格（Verification Organization/Mapping），并给出可审阅的证据口径（Evidence 指针必须可验证）

**示例（写在 AICTXT 的固定章节中）**:

```md
## Verification Organization

### Verification Mapping

| Dimension | Primary Verification | Evidence |
|----------|----------------------|----------|
| D1 | E2E | 运行命令 + 截图/录屏/日志指针 + 失败复现步骤 |
| D2 | API | 契约样例 + 断言输出 + 关键边界用例清单 |
| D3 | Unit | 覆盖清单 + 通过报告 + 关键分支/异常用例 |
| D4 | Integration | 集成测试报告 + 关键链路证据 + NFR相关验证摘要 |
```


---

## 3. 权威要求（Authority Requirements）

### 3.1 正文标题格式

**强制要求**: front matter 的 `id` 字段是权威标识，正文标题必须包含完整ID。

**格式要求**:
- ✅ **必须**: `## US-AUTH-002 用户登录功能`
- ❌ **禁止**: `## US-002 ...` (缺少SN)
- ❌ **禁止**: `## 用户登录功能` (缺少ID)

**约束**: 正文ID必须与 front matter 的 `id` 严格一致，支持追溯和自动化检查。

### 3.2 核心 Artifacts 与 GOAL 注册表

> 🧭 **GOAL/SC 宿主形态指引**: GOAL/SC 以 slice_dir 形式配对存放在 `spec/verification/[slice_id]/`（固定文件名 `goal.md`+`sc.md`；1 dir ↔ 1 GOAL+SC）；禁止聚合宿主与平铺宿主族作为默认结构。
>
> 🔁 **Stage 3 编号配对**: 同一 `SN` 下，GOAL 与 SC 共享同一套 NNN 序列（配对键 `<SN>-<NNN>`）。

**L3级别执行策略**: L3 在结构上与 L1/L2 一致（统一12项），通过更严格的内容深度与门禁口径体现溯源级完整性（性能/安全/合规/审计）。

> **AICTXT 生产提示**: 若一个 AICTXT 服务多个 GOAL，请在 AICTXT 正文中明示共享边界；如某条价值流需要额外的执行 guardrail，应为对应 GOAL 单独生成 AICTXT。

### 3.3 追溯链字段

**核心原则**: L3采用完整追溯网（source派生链 + related组织网）

**必填 Artifacts 追溯字段要求**:

| Artifact | 生产阶段 | source_us | source_vs | related_* | 说明 |
|----------|---------|-----------|-----------|-----------|------|
| **US** | REQUIREMENTS | - | - | `related_ac` **必填** | 需求起点，必须关联下游AC |
| **AC** | REQUIREMENTS | **必填** | - | - | 验证US，必须追溯到源US |
| **NFR** | REQUIREMENTS | - | - | 推荐 | 非功能需求，可选关联其他artifacts |
| **VS** | DESIGN | **必填** | - | - | 设计切片，必须追溯到源US |
| **SD/DM** | DESIGN | **必填** | ❌ 禁止 | - | 设计输入，锚定需求（source_us/related_us）|
| **UID** | DESIGN | **必填** | ❌ 禁止 | `related_dm`(可选) | 界面设计，锚定需求（source_us/related_us） |
| **CONTRACT** | DESIGN | **必填** | ❌ 禁止 | - | 接口契约，锚定需求（source_us/related_us） |
| **STRUCT** | VERIFICATION | - | - | - | 项目结构，仅基础字段，禁止追溯字段 |
| **GOAL** | VERIFICATION | **必填** | 可选 | - | 开发目标（`primary_us/source_us/sc_ref`；`source_vs` 横向校验） |
| **AICTXT** | VERIFICATION | - | - | - | AI上下文，仅基础字段，禁止追溯字段 |
| **SC** | VERIFICATION | **必填** | 可选 | - | Scenario Collection（`primary_us/source_us`；`source_vs` 横向校验） |

### 3.4 禁止行为

| 禁止内容 | 说明 |
|---------|------|
| ❌ **缺少Front Matter** | 所有artifact必须有`id`+`sn` |
| ❌ **追溯链断裂** | 所有artifact必须有完整`source_*`或`related_*` (根据类型要求) |
| ❌ **正文格式错误** | 标题必须完整ID格式: `## US-AUTH-001 ...` |
| ❌ **缺少决策记录** | 关键决策、架构变更、需求变更必须有记录 |
| ❌ **SN省略** | 禁止`US-001`格式,必须`US-<SN>-001` |
| ❌ **source多值** | `source_*`只能指向单个上游，禁止列表 |

---

## 4. 使用建议和场景指导

### 4.1 L3溯源级配置

L3级别专注于统一12个核心artifacts的溯源级命名，提供完整追溯能力：

**核心配置**:
- **核心artifacts**: US, AC, NFR, VS, SD, DM, UID, CONTRACT, STRUCT, GOAL, AICTXT, SC (12个)
- **追溯深度**: 3+ 层级完整追溯链，支持正向/反向查询
- **质量标准**: 溯源级完整性和可追溯性
- **决策记录**: 通过 SD 的 Key Decisions/Tradeoffs 记录所有重要关键取舍
- **接口契约**: 通过CONTRACT定义组件边界，支持团队解耦

**溯源级特征**:
- **完整追溯**: 所有artifacts建立完整追溯关系
- **决策透明**: 重要关键取舍通过 SD 的 Key Decisions/Tradeoffs 记录
- **标识规范**: 所有artifacts使用标准化命名格式

### 4.2 典型应用场景

**适用项目**:
- 关键系统 (金融、医疗、政务)
- 高合规要求项目
- 需要完整决策追溯的系统

**核心价值**:
- 通过 SD 的 Key Decisions/Tradeoffs 记录重要关键取舍
- 建立完整的artifact追溯链
- 提供完整的追溯和验证能力

---

## 5. 验收标准

### 5.1 最低要求 (必须满足)

- [ ] **核心12个artifacts命名完整**
  - US, AC, NFR, VS, SD, DM, UID, CONTRACT, STRUCT, GOAL, AICTXT, SC 都有 `id` + `sn`
  - front matter 格式正确

- [ ] **完整追溯链可用**
  - AC 有 `source_us` 指向有效US
  - VS 有 `source_us` 指向有效US
  - GOAL/SC 有 `primary_us/source_us`（且 GOAL 有 `sc_ref`）；`source_vs` 若存在则指向有效VS
  - GOAL 默认不要求 `source_vs`；若填写则指向有效VS（横向校验）
  - DESIGN 输入（SD/DM/UID/CONTRACT）有 `source_us`（或 `related_us`）指向有效US
  - STRUCT/AICTXT 仅有基础字段，禁止追溯字段
  - 能通过source字段追踪完整派生链路

- [ ] **追溯体系完整**
  - 所有关键决策有记录和追溯
  - CONTRACT覆盖所有组件接口边界

- [ ] **SN不省略**
  - 所有artifact的 `id` 都包含SN
  - 格式正确: `<PREFIX>-<SN>-NNN`

### 5.2 推荐标准 (建议满足)

- [ ] **核心artifacts完整性**
  - 12个核心artifacts全部命名并建立追溯关系
  - 所有artifacts遵循完整Front Matter规范

- [ ] **横向追溯网建立**
  - 使用 `related_*` 字段建立artifact之间的横向关联
  - 支持双向追溯查询 (正向: 需求→设计→实现, 反向: 实现→设计→需求)

- [ ] **关键取舍体系完善（SD Key Decisions/Tradeoffs）**
  - 所有架构决策有Context-Decision-Consequences完整描述
  - 关键取舍状态管理规范（proposed/accepted/superseded/deprecated）
  - 相关artifacts引用SD中的关键取舍条目，建立可审计追溯

- [ ] **CONTRACT接口契约完善**
  - 所有组件接口有正式契约定义
  - 支持版本管理和兼容性追踪
  - 前后端接口有明确数据规格

- [ ] **质量门禁基础**
  - Front Matter必填字段自动验证
  - 追溯链断裂检查和报告
  - 基础的命名规范一致性检查

---
