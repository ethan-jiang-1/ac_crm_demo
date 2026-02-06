# SPEC 命名规范核心概念权威定义

> **🎯 文档定位**: SPEC 命名规范体系的唯一核心概念定义源 (Single Source of Truth)
> **🔑 核心对象**: 本命名体系针对 **Artifact (制品)** - 软件开发过程中产生的可追溯文档化实体
> **📋 核心价值**: 定义命名核心术语的精确概念，为所有级别定义文档提供统一语义基础
> **🔗 引用规则**:
> - 本文档是命名体系内所有核心术语的唯一权威定义源
> - 其他文档 (级别权威定义、实施指南) **必须引用**本文档，**不得重复定义**核心术语
> - 遵循 SOLID 原则: Single Responsibility (SRP) - 本文档只负责术语定义，不负责级别选择和执行细节

---

## 1. 核心术语定义

### 职责划分说明 (SOLID Single Responsibility)

本文档与 AUTHORITY 文件的职责清晰划分如下：

**CORE_CONCEPTS.md 的职责**:
- ✅ 定义核心术语（Artifact, PREFIX, SN, NNN, etc.）
- ✅ 定义命名格式规范（PREFIX-SN-NNN）
- ✅ 说明追溯链字段的**语义**和**设计原则**
- ✅ 为所有 artifacts 提供单一权威清单（Section 1.6）
- ❌ 不定义具体的强制约束（这是 AUTHORITY 文件的职责）

**L[1-3]_AUTHORITY.md 的职责**:
- ✅ 定义该级别**支持的** artifacts
- ✅ 定义该级别**强制的** Front Matter 字段
- ✅ 定义该级别**必填的** 追溯链约束
- ✅ 提供该级别**特定的** 执行指导

**CHARTER 文件的职责**:
- ✅ 映射宪法原则到具体级别的实现

---

### 1.1 Artifact (制品)

> 🔗 **Artifact定义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 3.1
>
> 💡 **本文档职责**: 定义如何**标识**和**命名** Artifact（不定义Artifact本身）

**命名职责**: 本文档定义如何为 Artifact 创建唯一标识符（ID）和结构化的 Front Matter，确保每个 artifact 可追溯、可引用、可检索。

### 1.2 PREFIX (前缀)

**定义**: artifact 类型标识符 (如 `US`, `SC`, `VS`)。

**规范**: 全大写、唯一，完整清单及格式约束详见本文档 Section 1.6 和 Section 2.3

### 1.3 SN (Story Namespace)

**定义**: 业务域命名空间，2-6 位大写字母 (推荐 3-6 位)。

**规范**:
- 格式: 全大写字母，可选尾巴数字 (如 `AUTH`, `PAY`, `AUTH2`)
- 尾部数字: 可以用于版本号, 版本迭代号
- 必选: 不允许省略

#### 1.3.1 SN 语义维度

**定义**：SN 表达系统内的业务/技术边界(Uppercase In English)

**三种语义策略**：
1. **业务领域**（推荐）：按业务能力分组（AUTH, PAY, ORDER）
2. **用户角色**：按使用者分组（ADMIN, USER, GUEST）
3. **价值链**：按流程阶段分组（INBOUND, PROCESS, OUTBOUND）

**质量标准**（"好域"的判断）：
- 语义独立：能一句话解释清楚
- 边界清晰：知道什么属于、什么不属于
- 业务语言：非技术人员能理解
- 演化独立：变化不强制其他域变化

**MAIN 使用原则**：
- 仅限单一业务主题的极简项目
- 如能列举多个职能，应进行域划分

#### 1.3.2 SN 策略选择指南

| 场景 | 推荐策略 | 示例 | 说明 |
|------|---------|------|------|
| **传统分层架构** | 业务领域 | AUTH, PAY, ORDER | 按业务能力边界划分域 |
| **权限复杂系统** | 用户角色 + 业务领域 | ADMIN, USER, GUEST (+ CORE) | 角色决定权限边界，业务决定分区 |
| **价值链导向** | 价值链流程 | INTAKE, PROCESS, DELIVER | 按流程阶段划分，支持端到端跟踪 |
| **极简单体项目** | MAIN（临时）| MAIN | 仅限一个业务主题；建议后期重构为多域 |

> **💡 决策原则**: 选择能让团队成员一致理解"什么属于这个域"的策略。具体强制要求由各级别 AUTHORITY 文档定义（如 L3 强制 DDD 战略设计）。

#### 1.3.3 NFR 的 SN 特殊规则

**核心区别**：NFR (Non-Functional Requirements) 的 SN 语义与 US/AC 不同

| Artifact类型 | SN 语义 | 示例 | 说明 |
|------------|--------|------|------|
| **US / AC** | 业务域命名空间 | AUTH, PAY, ORDER | 按业务能力边界划分 |
| **NFR** | 约束类型命名空间 | PERF, SEC, USA | 按非功能约束类型划分 |

**典型约束类型**：PERF (性能)、SEC (安全)、USA (可用性)、REL (可靠性)、COMP (合规性) 等

> **⚠️ 注意**: NFR 的 SN 表示约束类型（如 PERF、SEC），而非业务域（如 AUTH、PAY）

### 1.4 NNN (序号)

**定义**: 3 位起步十进制数字，在同一 SN 下按 PREFIX 独立递增。

**规范**: 起始 001，可跳号不回退，可扩展到 4 位

**ID永久占用原则**: artifact ID一经生成即为永久占用，不得在后续迭代中复用

**扫描分配机制**: 生成新artifact时，必须扫描 Artifact Host File（制品宿主文件）中所有同PREFIX+SN的现有IDs，取最大序号+1进行分配

**扫描规则**:
- **单文件场景**: 扫描当前文件内所有同PREFIX+SN的artifacts
- **多文件场景**: 扫描同目录下所有包含同PREFIX+SN的文件
- **SN独立计数**: 不同SN的序号独立计算（如AUTH域和MAIN域分别计数）

**ID分配示例**:
```yaml
# Artifact Host File（制品宿主文件）现有内容：
US-AUTH-001: 用户登录需求
US-AUTH-003: 用户注册需求  
US-MAIN-001: 主页展示需求

# 新增需求时的ID分配：
US-AUTH-004  # AUTH域最大003，分配004
US-MAIN-002  # MAIN域最大001，分配002
```

#### 1.4.1 Stage 3（VERIFICATION）GOAL/SC 编号配对例外

**适用范围**: 仅适用于 VERIFICATION 阶段的 `GOAL` 与 `SC`（不影响其他 PREFIX）。

**例外规则**: 同一 `SN` 下，`GOAL` 与 `SC` **共享同一套 NNN 序列**，以 `<SN>-<NNN>` 作为配对键（一个可切割单元 = 一对 GOAL+SC）。

**分配算法**（扫描分配；写死）:
- `next_nnn = max(max_nnn(GOAL-<SN>-*), max_nnn(SC-<SN>-*)) + 1`

**目的**: 让人和 Agent 仅通过编号即可快速对齐同一个验证单元，降低管理与协作成本。

### 1.5 Composite ID (复合标识符)

**定义**: `<PREFIX>-<SN>-NNN(-SUFFIX)` 格式的完整标识符。

**SUFFIX** (可选): `-L`/`-P` (逻辑/物理层), `-POST`/`-GET` (HTTP方法), `-P1`/`-P2` (阶段)

### 1.6 PREFIX权威清单与标准 Artifact Host File

> **🎯 定位**: 定义所有artifact的PREFIX、完整名称、中文含义及推荐 **Artifact Host File（制品宿主文件）** 占位符
> **📊 全集定义**: 本清单定义AGENTIC SPEC FORGE（ASF）体系支持的**所有artifact类型（统一12个）**
>
> **🎚️ 级别子集明确定义**: 不同约束级别支持不同artifacts子集（非大小关系，而是适配模式）
>
> | Level | Artifacts数量 | 分布 (REQ+DESIGN+VERIFICATION) | 包含 | 不含 | 差异 |
> |-------|---------------|------------------------|------|------|------|
> | **L1-STREAMLINED** | 12 | 3+5+4 | US/AC/NFR/VS/SD/DM/UID/CONTRACT/STRUCT/AICTXT/GOAL/SC | - | 内容最简（深度最浅） |
> | **L2-BALANCED** | 12 | 3+5+4 | 同上（结构一致） | - | 内容加深（更多细节与门禁） |
> | **L3-RIGOROUS** | 12 | 3+5+4 | 同上（结构一致） | - | 内容最严（审计/性能/安全等深度） |
>
> **⚙️ 级别决策**: 级别差异只体现在内容深度与约束强度，不再体现在 artifact 类型/数量
> **📋 占位符规则**: 使用`[snake_case_file]`格式,实际文件名由项目决定
> **🔗 引用方式**: 各级别AUTHORITY文档在artifact描述中引用此表的占位符
> **📌 来源说明**: Artifact Host File 占位符由本规范权威定义，作为全体系唯一占位符口径

#### REQUIREMENTS阶段

| PREFIX | 完整名称 | 中文含义 | 推荐 Artifact Host File |
|--------|---------|---------|------------|
| `US` | User Story | 用户故事 | `[user_stories_file]` |
| `AC` | Acceptance Criteria | 验收标准 | `[acceptance_criteria_file]` |
| `NFR` | Non-Functional Requirements | 非功能需求 | `[non_functional_requirements_file]` |


**其他REQUIREMENTS阶段 Artifact Host File** (无直接artifact对应):
- `[business_requirements_file]` - 业务需求文档
- `[compliance_requirements_file]` - 合规需求文档

#### DESIGN阶段

| PREFIX | 完整名称 | 中文含义 | 推荐 Artifact Host File |
|--------|---------|---------|------------|
| `VS` | Vertical Slice | 垂直切片 | `[vertical_slice_file]` |
| `SD` | System Design | 系统设计 | `[system_design_file]` |
| `DM` | Data Model | 数据模型 | `[data_model_file]` |
| `UID` | User Interface Design | 用户界面设计 | `[ui_design_file]` |
| `CONTRACT` | Interface Contract | 接口契约 | `[module_contracts_file]` |

> **🔍 UID 条件化创建规则** (所有级别L1/L2/L3):
>
> **创建触发条件**:
> - **优先判断**: VS-D1中明确声明 `Visual UI: yes/no`
> - **默认判断**: 无明确声明时，由LLM基于VS-D1语义判断（是否涉及视觉UI界面）
> - **强度差异**:
>   - L1/L2: 默认判断，可跳过（无明确UI界面的项目）
>   - L3: 强制HITL（Human-in-the-Loop）确认，不确定时不能跳过
>
> **跳过条件**:
> - VS-D1明确声明 `Visual UI: no`
> - 或明确为后端/API/CLI/批处理项目
>
> **混合项目**: 按VS级别独立判断（某个VS有UI则创建对应UID，其他VS无UI则跳过）
>
> **示例**:
> ```yaml
> ---
> id: VS-AUTH-001
> sn: AUTH
> Visual UI: yes  # 明确声明，必须创建对应的UID-AUTH-001
> ---
> ```

**其他DESIGN阶段 Artifact Host File** (无直接artifact对应):
- `[deployment_design_file]` - 部署架构设计
- `[performance_design_file]` - 性能设计规范
- `[security_design_file]` - 安全架构设计
- `[system_integration_file]` - 系统集成设计

#### VERIFICATION阶段

| PREFIX | 完整名称 | 中文含义 | 推荐 Artifact Host File |
|--------|---------|---------|------------|
| `STRUCT` | Project Structure | 项目结构 | `[project_structure_file]` |
| `AICTXT` | AI Context | AI上下文/TDD策略 | `[aictxt_file]` |
| `GOAL` ⭐ | Goal | 目标（**系统汇聚点**）⚓ | `[goal_file]`（位于 `spec/verification/[slice_id]/goal.md`；固定文件名；1 dir ↔ 1 GOAL+SC） |
| `SC` | Scenario Collection | Scenario Collection（层级无关） | `[scenario_collection_file]`（位于 `spec/verification/[slice_id]/sc.md`；固定文件名；1 dir ↔ 1 GOAL+SC） |

> 📝 **命名说明（避免误导层级）**：SC 表达“验证口径/场景集合”，可映射到 Unit/Integration/E2E；默认宿主形态为 slice_dir + 固定文件名（`spec/verification/[slice_id]/sc.md`），避免聚合宿主造成误读。

**其他VERIFICATION阶段 Artifact Host File** (无直接artifact对应):
- `[integration_test_plan_file]` - 集成测试编排文档
- `[performance_testing_file]` - 性能测试计划文档
- `[security_testing_file]` - 安全测试计划文档（L3）
- `[ci_cd_pipeline_file]` - CI/CD自动化管道文档（L3）

> ✅ **TR (Traceability Matrix) 说明**：TR 已被定位为基于 `source_*` 字段和 registry 派生的审计报表，不再作为独立 artifact（无 PREFIX、无 ID）。因此未出现在上述 master list，避免与 10→12→14 artifact 体系冲突。


#### 关键Artifact详细说明

> ⚓ **GOAL 统一锚点**: 无论如何组装上游 artifacts，所有质量门禁与下游工具链都以 GOAL 标识作为唯一承接点；各级 Authority 文档需说明如何将本级产物汇聚到 GOAL。**GOAL 是整个 ASF体系的最终汇聚点**，其 Front Matter 字段体系支撑追溯主链：GOAL/SC 默认以 `primary_us/source_us` 作为追溯 SSOT；`source_vs` 仅作为可选横向校验（存在则应指向相关 VS）。验证组织与映射由 AICTXT 固定章节统一承载（不通过 GOAL/SC 的 `related_*` 字段横向挂载测试套件）。
>
> ⚠️ **GOAL ID命名规范**（严格遵循）:
> - **格式**: `GOAL-{SN}-NNN` （示例: `GOAL-AUTH-001`, `GOAL-STUDY-002`）
> - **SN规则**: `sn` 必须与 `primary_us/source_us` 的 SN 一致；若填写 `source_vs`，其 SN 也必须一致（用于可选横向校验）
> - **NNN编号**: 同一SN下按自然顺序递增（001, 002, 003...）
> - **宿主形态**: GOAL/SC 以 slice_dir 形式配对存放在 `spec/verification/[slice_id]/`（固定文件名 `goal.md`+`sc.md`；1 dir ↔ 1 GOAL+SC）；禁止聚合宿主与平铺宿主族作为默认结构。
>
> **具体字段的强制/可选取决于级别 Authority**（例如：GOAL/SC 在 L1/L2/L3 均强制 `primary_us/source_us`；`source_vs` 为可选横向校验；AICTXT 的 Verification Mapping 章节在所有级别均存在但内容深度不同）。

### 1.7 value_path：结构化端到端价值流

> **🎯 定位**: 端到端价值链路的核心结构化表达，体现用户价值从交互到反馈的完整流动
> **📋 适用范围**: 主要用于 DESIGN 阶段的 VS，延伸至 VERIFICATION 阶段
> **⚠️ 级别差异**: 不同约束级别在命名和语义上有显著差异，详见各级别AUTHORITY文档的value_path使用规范章节

**定义**: value_path（价值路径四向度，Value Path Four Dimensions）是**结构化端到端价值流（Structured End-to-End Value Flow）**的分解框架。

**行业标准对照**:
- **Value Stream Mapping（价值流图）**: value_path 是 Lean 方法论中 Value Stream Mapping 在软件开发领域的具体实现，专注于从用户交互到价值交付的完整流程
- **End-to-End Traceability（端到端追溯性）**: 四向度设计确保从需求(US)→设计(VS)→执行(GOAL/SC)的完整追溯链路，并通过 AICTXT 固定章节提供验证组织与证据口径
- **Test Pyramid（测试金字塔）**: value_path 的四向度天然映射到不同测试层级（D3→单元测试70%，D2/D4→集成测试20%，D1→E2E测试10%），支持70/20/10测试金字塔最佳实践

**核心语义**:
- **End-to-End Flow**: 从用户触发操作到最终看到结果的完整路径
  - 起点: 用户在界面上的操作（D1 前端交互）
  - 终点: 用户看到的最终结果和反馈（D4 结果反馈）
- **Value-Driven**: 聚焦业务价值流动，而非技术实现细节
  - 强调"用户得到什么价值"，而非"系统如何实现"
  - 使用业务语言（70%+）描述，降低技术概念密度（≤30%）
- **Structured Decomposition**: 通过固定的四维度将复杂流程系统化分解
  - **D1 前端交互**: UI组件 + 用户操作 + 交互反馈
  - **D2 数据流转**: Request + Response + 状态管理
  - **D3 后端处理**: 业务逻辑 + 数据操作 + 异常处理
  - **D4 结果反馈**: 成功路径 + 失败路径

#### 核心四向度（Four Dimensions）

| 向度序号 | 向度名称（中文） | 向度名称（英文） | 核心语义 |
|---------|----------------|----------------|---------|
| **D1** | 前端交互 | Frontend Interaction | 用户看到什么界面，点击/输入什么，界面如何响应 |
| **D2** | 数据流转 | Data Flow | 发送什么数据（Request），返回什么数据（Response），本地状态如何变化 |
| **D3** | 后端处理 | Backend Processing | 核心业务逻辑处理流程，读/写哪些数据，如何处理异常 |
| **D4** | 结果反馈 | Result Feedback | 成功时的反馈（正常路径），失败时的处理（错误路径） |

> **💡 设计原则**: 四个向度**缺一不可**，共同构成端到端价值闭环，确保用户价值从交互输入到反馈输出的完整性。

#### 渐进式深度

不同约束级别对 value_path 有不同的详细度要求：

- **L1-STREAMLINED**: 每维度2-3句话，够用即可
- **L2-BALANCED**: 每维度3-5点，详细说明
- **L3-RIGOROUS**: 每维度5-8点，包含性能/安全/审计要求

> 💡 **级别实现差异**: 各约束级别对 value_path 的具体命名格式、字段要求、详细度标准详见对应级别的 AUTHORITY 文档

#### 价值闭环

```
用户操作 (D1) → 数据提交 (D2) → 业务处理 (D3) → 结果反馈 (D4) → 用户感知
   ↑___________________________________________________________________|
                           端到端价值闭环
```

#### 与其他概念的关系

- **US (User Story)**: 描述"要什么"（业务需求）
- **VS (Vertical Slice)**: 通过 `value_path` 四向度描述"怎么实现"（端到端设计）
- **GOAL**: 基于 `value_path` 拆解为可执行步骤
- **SC (Scenario Collection)**: 将 `value_path` 各维度转化为可验证场景集合（多个 Given/When/Then 子场景）
- **AICTXT (AI Context)**: 定义 TDD-First 执行约束，并承载 Verification Mapping（固定章节：`## Verification Organization` / `### Verification Mapping`）

> 💡 **别名/相关术语**:
> - `value_path 四向度` = 本概念的完整表达
> - `四维度` = 简称（D1/D2/D3/D4）
> - `value_path 验证映射` = value_path 到测试策略的映射关系（见 Section 1.7.2）

#### 质量标准

- **完整性**: 四个向度**缺一不可**（前端交互 + 数据流转 + 后端处理 + 结果反馈）
- **端到端性**: 必须覆盖从用户交互到结果反馈的完整闭环
- **可追溯性**: 在 DESIGN → VERIFICATION 阶段保持一致传递
- **可验证性**: value_path 必须可转化为可执行的测试场景

> **🔗 引用规则**: 其他文档引用 value_path 概念时，应明确指明约束级别（L1/L2/L3），并查阅对应AUTHORITY文档获取详细使用规范

#### 1.7.1 End-to-End Flow 完整链路

**从需求到测试的端到端流动**:

```
[REQUIREMENTS 阶段]
US (业务需求) + AC (验收标准)
        ↓
[DESIGN 阶段]
VS (垂直切片)
  └─ value_path 四向度 (D1→D2→D3→D4)  ← 🎯 结构化端到端价值流
        ↓
[VERIFICATION 阶段]
GOAL (开发目标)
  └─ 基于 value_path 分解步骤
        ↓
SC (成功标准)
  └─ 验证 value_path 各维度
        ↓
AICTXT (验证组织与映射)
  └─ Verification Mapping（固定章节）:
      • D1 → E2E测试（前端交互验证）
      • D2 → 接口测试（数据契约验证）
      • D3 → 单元测试（业务逻辑验证）
      • D4 → 集成测试（端到端验证）
```

**关键转换点**:

1. **US → VS (需求到设计)**:
   - US 描述"用户要什么"（业务价值）
   - VS 通过 `value_path` 详细设计"如何交付这个价值"

2. **VS → GOAL (设计到实现)**:
   - VS 的 `value_path` 描述完整端到端流程
   - GOAL 将其拆解为可执行的实现步骤

3. **VS → SC (设计到验证)**:
   - VS 的 `value_path` 定义预期行为
   - SC 定义如何验证这些行为是否正确

4. **SC → Verification Mapping（标准到验证组织）**:
   - SC 定义"验收标准是什么"
   - AICTXT 定义"如何验证"（验证组织与证据口径）

5. **value_path → Verification Mapping (验证映射)**:
   - `value_path` 的四个维度天然对应不同测试层级
   - 这种映射关系称为 **value_path 验证映射**（见 Section 1.7.2）

#### 1.7.2 value_path 验证映射 (Verification Mapping)

**定义**: value_path 验证映射（Value Path Verification Mapping）是指将 `value_path` 四向度映射到对应测试策略的系统化规则。

**映射关系**（全级别；深度随 L1/L2/L3 递增）:

| value_path 维度 | 测试层级 | 验证目标 | Test Pyramid占比 | 示例 |
|----------------|---------|---------|-----------------|------|
| **D1 前端交互** | E2E测试 | 验证用户操作和界面响应 | 10% (金字塔顶端) | Cypress点击按钮，验证表单提交 |
| **D2 数据流转** | 接口测试 | 验证请求/响应数据契约 | 10% (集成层) | API测试验证JSON Schema |
| **D3 后端处理** | 单元测试 | 验证业务逻辑正确性 | 70% (金字塔基座) | Jest测试业务函数 |
| **D4 结果反馈** | 集成测试 | 验证端到端结果正确性 | 10% (集成层) | 验证成功/失败路径完整性 |

> 💡 **Test Pyramid（测试金字塔）对照**: 四向度验证映射天然符合70/20/10测试金字塔原则 —— D3业务逻辑占70%（单元测试），D2/D4数据流转+结果验证占20%（接口/集成测试），D1用户交互占10%（E2E测试）。这种分布确保测试效率和维护成本的最优平衡。

**级别差异**:
- **L1-STREAMLINED**: 必须给出“简化版映射”（表格可最小化，只要四向度均有主验证方式与证据口径）
- **L2-BALANCED**: 建议给出更完整的覆盖说明（例如补充主要用例/测试类型与执行顺序）
- **L3-RIGOROUS**: 必须给出审计级映射与门禁口径（性能/安全/合规等可作为加严维度）

**在文档中的使用**:
- **下游阶段指南**: 指导如何建立映射
- **下游验收规则**: 检查映射是否完整
- **AICTXT 固定章节**: 在 `## Verification Organization` / `### Verification Mapping` 中以表格固化映射关系

**YAML Front Matter 键名规范**:
- **推荐键名**: `verification_mapping`（简洁清晰）
- **备选键名**: `test_coverage_map`（强调测试覆盖）
- **废弃键名**: ~~`value_path_mapping`~~（语义不够精确，已废弃）

**示例（写在 AICTXT 的固定章节中）**:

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

> 💡 **术语别名**:
> - `value_path 验证映射` = 正式术语（文档描述用）
> - `verification_mapping` = YAML键名（代码实现用）
> - ~~`value_path_mapping`~~ = 已废弃（统一使用上述术语）

---

### 1.8 Artifact Host File（制品宿主文件）命名规范

> **🎯 定位**: 定义 Artifact Host File 的命名映射规则和执行要求
> **📋 适用范围**: 所有阶段的 artifact 生产和验收
> **🔗 引用方式**: 任何下游文档通过引用此 Section 确保命名一致性

#### 1.8.1 映射规则

1. **基础映射**: 占位符 `[abc_def_file]` → 默认实际文件名 `abc_def.md`
2. **多文件拆分**: 可在基础名后追加**有语义的后缀 token**：
   - 示例：`abc_def_web.md`、`abc_def_mobile.md`、`abc_def_auth.md` 等
   - 约束：必须保留基础名前缀 `abc_def` 以便 LLM 模式识别
   - 禁止：使用无语义的顺序分片后缀（如 `_part1/_part2`）
3. **子目录拆分**: 若因内容量过大需要拆分到子目录，也应保持同名规则，例如 `design/vertical_slice_api.md`、`design/vertical_slice_admin.md`
4. **UPIR一致性**: Artifact Host File 文件名 **不得** 以 `_` 开头（UPIR: Underscore-Prefixed Ignore Rule）
   否则在 `spec/` 目录的默认读取/扫描中会被跳过，导致制品发现与验收失效
5. **snake_case命名**: Artifact Host File 文件名必须全小写（snake_case），仅允许 a-z0-9_；禁止大写/空格/驼峰（扩展名固定为 .md）

#### 1.8.2 推荐映射清单

> **💡 说明**: 与 Section 1.6 PREFIX 权威清单保持一致，此处提供完整的占位符到文件名映射示例

| Stage | Artifact | 占位符 | 默认 Artifact Host File 示例 |
|-------|----------|--------|------------------------------|
| REQUIREMENTS | User Stories (US) | `[user_stories_file]` | `user_stories.md` |
| REQUIREMENTS | Acceptance Criteria (AC) | `[acceptance_criteria_file]` | `acceptance_criteria.md` |
| REQUIREMENTS | Non-Functional Requirements (NFR) | `[non_functional_requirements_file]` | `non_functional_requirements.md` |
| DESIGN | Vertical Slice (VS) | `[vertical_slice_file]` | `vertical_slice.md` |
| DESIGN | System Design (SD) | `[system_design_file]` | `system_design.md` |
| DESIGN | Data Model (DM) | `[data_model_file]` | `data_model.md` |
| DESIGN | User Interface Design (UID) | `[ui_design_file]` | `ui_design.md` |
| VERIFICATION | Project Structure (STRUCT) | `[project_structure_file]` | `project_structure.md` |
| VERIFICATION | Goal (GOAL) | `[goal_file]` | `auth_001_user_login/goal.md`（示例；slice_dir 配对；固定文件名） |
| VERIFICATION | AI Context (AICTXT) | `[aictxt_file]` | `aictxt.md` |
| VERIFICATION | Scenario Collection (SC) | `[scenario_collection_file]` | `auth_001_user_login/sc.md`（示例；slice_dir 配对；固定文件名） |

#### 1.8.2.1 AICTXT (AI Context for Testing) 命名详细说明

> **🎯 定位**: AICTXT artifact host file的命名模式和Front Matter要求
> **📋 适用范围**: VERIFICATION阶段AICTXT artifact生产
> **🔗 引用方式**: 任何下游文档通过此规范确保AICTXT命名一致性

**命名模式**:
- **单文件模式**: `aictxt.md` (最简单，适用于单SN项目)
- **带token模式**: `aictxt_[scope_token].md` (推荐，多SN项目；token 通常以 sn 的小写开头，示例: `aictxt_auth.md`, `aictxt_payment.md`)
- **多文件模式**: `aictxt_[scope_token].md` (复杂项目，按策略分类，示例: `aictxt_auth_strategy.md`, `aictxt_payment_integration.md`)

**Front Matter要求**:
- **必填**: `id`, `sn`
- **不使用**: `source_vs` (VS覆盖/共享边界在AICTXT正文中说明即可，无需Front Matter追溯)
- **级别差异**:
  - L1/L2: Front Matter最小化 (仅id/sn)
  - L3: 使用Git commit历史和PR记录提供审计追溯，不使用owner/version字段

**文件位置**: VERIFICATION 阶段工作区（由工程约定与 registry 记录真实路径）

**示例**:
```yaml
---
id: AICTXT-AUTH-001
sn: AUTH
---
# AI Context for Authentication Module
...
```

#### 1.8.3 后缀命名约定

拆分多文件时仅允许追加**有语义的后缀 token**（`lower_snake_case`；能一句话解释其语义）：

**[scope_token]（语义拆分 token；宿主文件拆分专用）**：
- 含义：宿主文件的语义拆分 token（业务域/模块/平台/主题）；用于把同族宿主文件按语义拆分，降低单文件膨胀。
- 用法（文件后缀）：基础名 + `_[scope_token]`（例如 `user_stories_auth.md`、`aictxt_payment.md`、`vertical_slice_mobile.md`）
- 格式：`lower_snake_case`（a-z0-9_）；不得以下划线开头（避免 UPIR）；禁止 `_partN` 与 `_core/_main/_all` 等聚合语义

**[slice_id]（垂直切片追溯 ID；slice_dir 专用）**：
- 含义：垂直切片（Vertical Slice）的唯一追溯标识符（全生命周期锚点）。
- 用法（VERIFICATION slice_dir）：`spec/verification/[slice_id]/`（例如 `auth_001_user_login/`；每 dir 固定 `goal.md` + `sc.md`）
- 格式：`lower_snake_case`（a-z0-9_）；不得以下划线开头（避免 UPIR）；禁止 `_partN` 与 `_core/_main/_all` 等聚合语义
- **可读性强约束（不得过短）**：`sn_nnn` 之后必须追加语义 `name_token`，
  且 `name_token` 至少包含 2 个语义词（动词+对象 / 对象+动作）。
  - 禁止：仅 `sn_nnn`（如 `auth_001`）、单词/单字符（如 `login`/`a`）、
    含义模糊（如 `feat1`/`misc`）。

**slice_id 命名思考（Why/How）**：
- 定位：`slice_id` 是文件系统层面的“迭代锚点/切片边界”。命名的首要目标是让人和弱模型
  用同一个标识稳定追溯与组织切片（spec → exec → code → evidence），降低误读与漂移。
- 稳定性优先：`slice_id` 一旦定下，应尽量不改名；后续需求细化用内容与证据演进承载，而非频繁重命名。
- 推荐形态（VERIFICATION slice_dir）：`sn_nnn_action_object[_qualifier]`，并与 `GOAL-<SN>-<NNN>` / `SC-<SN>-<NNN>` / `US-<SN>-<NNN>` 的 `<SN>-<NNN>` 对齐。
  - 例：`auth_001_login_with_email_password`、`log_003_search_entries`
  - `name_token` 用于补足语义（动词/对象/限定词均可；可一句话解释）；避免机械槽位强制。

**特殊切片（系统/集成类）**：
- 也必须使用 `slice_id`（用于路径与锚点一致性）；但其跟踪权重更低（更偏“一次性过眼烟云”的推进记录）。
**slice_dir（VERIFICATION 专用目录宿主）**:
- 定义：`spec/verification/[slice_id]/` 下的一个子目录（`[slice_id]` 为语义 token）；用于把 1 个 GOAL 与 1 个 SC 配对成一个独立单元
- 强约束：每个 slice_dir 内必须同时存在且仅以固定文件名出现：`goal.md` + `sc.md`（1 dir ↔ 1 GOAL+SC；每文件 1 block）
- 适用范围：仅用于 VERIFICATION 阶段的 GOAL/SC（STRUCT/AICTXT 仍为 `spec/verification/` 下的全局宿主文件）
- 机械验收：递归扫描 `spec/verification/*/goal.md` 与 `spec/verification/*/sc.md`；禁止出现 `goals*.md` / `goal_*.md` / `sc_*.md` / `verification_scenarios*.md` 作为默认宿主

**slice_dir 归档命名（ARCHIVE_KEY）**:
- 当前：`spec/verification/<slice_id>/`
- 归档：`spec/_verification_archive_<ARCHIVE_KEY>/<slice_id>/`
- `<ARCHIVE_KEY>` 采用 `YYYYMMDD_HHMM`（本地时间，24小时制）；`<slice_id>` 保持不变（见 `SPEC_ARCHIVE_KEY_SSOT.md`）

#### 1.8.4 执行要求

1. **集中管理优先**: 新建 Artifact 时优先写入对应的 Artifact Host File，确保同一类型集中管理；仅当内容超过 500 行或有明确的语义拆分需求时才拆分多个文件（并使用有语义的后缀 token）
2. **后缀规范遵循**: 拆分文件必须保留基础名+后缀的格式，后缀选择遵循上述"后缀命名约定"，便于 LLM 自动匹配
3. **重命名限制**: 在推敲迭代中不要随意重命名基础名，防止流程中断；确需重命名时，先更新所有引用方（含下游阶段指南/验收规则）再更新实际文件

### 1.9 术语对照表 (Terminology Reference)

> **🎯 定位**: 汇总所有关键术语及其权威定义位置，便于快速查阅
> **📋 适用范围**: 全局术语查询和引用
> **🔗 引用方式**: 其他文档引用术语时可参考本表确定权威定义位置

本节汇总所有关键术语及其权威定义位置，便于快速查阅。

| 术语 | 英文 | 定义位置 | 简要说明 |
|------|------|---------|---------|
| **value_path** | Value Path Four Dimensions | Section 1.7 | 结构化端到端价值流的四向度分解框架 |
| **四向度** | Four Dimensions (D1/D2/D3/D4) | Section 1.7 | value_path的四个维度简称 |
| **value_path 验证映射** | Verification Mapping | Section 1.7.2 | 四向度到测试策略的映射规则 |
| **End-to-End Flow** | - | Section 1.7.1 | 从用户操作到结果反馈的完整流程链路 |
| **Structured Decomposition** | - | Section 1.7 | 通过固定维度将复杂流程系统化分解 |
| **Artifact** | - | Section 1.1 | 软件开发过程中产生的可追溯文档化实体 |
| **PREFIX** | - | Section 1.2 | artifact 类型标识符 (如 US, SC, VS) |
| **SN** | Story Namespace | Section 1.3 | 业务域命名空间 |
| **NNN** | - | Section 1.4 | 3位起步十进制序号 |
| **slice_id** | - | Section 1.8.3 | 垂直切片追溯锚点（slice_dir 专用；尽量稳定） |
| **ARCHIVE_KEY** | Archive Key | `SPEC_ARCHIVE_KEY_SSOT.md` | 归档对齐锚点（`YYYYMMDD_HHMM`；spec/exec 双侧一致） |
| **GOAL** | Goal | Section 1.6 | 系统汇聚点，统一承接VS的所有执行信息 |
| **汇聚点** | Convergence Point | Section 1.6 | 所有执行信息汇集的统一承接点，通过GOAL artifact体现 |
| **冒烟测试** | Smoke Test | CONTENT_CORE Section 2.4.2 | 部署后快速验证系统核心功能的测试类型（2-5分钟内完成） |
| **追溯主链** | Traceability Chain | Section 4.4 | 使用`source_*`字段建立的正向派生链路（正式术语） |
| **派生链** | Source Chain | Section 4.4.2, 5.1 | 追溯主链的技术术语，指`source_*`字段 |
| **引用关系** | Reference Relationship | Section 4.4 | 通过正文引用或`related_*`字段建立的横向关系（正式术语） |
| **组织网** | Related Network | Section 4.4.2, 5.1 | 引用关系的技术术语，指`related_*`字段 |

**行业标准术语对照**:
| SPEC术语 | 对应行业标准 | 关联说明 |
|----------|-------------|---------|
| **value_path** | Value Stream Mapping | Lean方法论在软件开发中的具体实现 |
| **四向度分解** | End-to-End Traceability | 确保需求→设计→实现→测试的完整追溯链路 |
| **验证映射** | Test Pyramid (70/20/10) | D3→70%单元测试，D2/D4→20%集成测试，D1→10%E2E测试 |

**已废弃术语**:
- ~~`value_path_mapping`~~ → 使用 `value_path 验证映射`
- ~~`价值路径映射`~~ → 使用 `value_path 验证映射`

**常见缩写**:
- `VS四维` = value_path四向度
- `D1/D2/D3/D4` = 四向度的维度编号

### 1.10 级别特定Front Matter扩展字段

> **🎯 定位**: 定义各约束级别的特殊Front Matter扩展字段
>
> **📋 适用范围**: L2/L3级别的artifact生产
>
> **🔗 基础字段**: 标准追溯链字段（Section 4.2）和组织网字段（Section 4.3）适用于所有级别

**L2-BALANCED 扩展字段**:

| 字段 | 适用artifact | 类型 | 说明 |
|------|------------|------|------|
| `related_nfr` | US, VS | 列表 | 关联的非功能需求 |

**L3-RIGOROUS 扩展字段** (在L2基础上新增):

| 字段 | 适用artifact | 类型 | 说明 |
|------|------------|------|------|
| `data_classification` | DM | 枚举 | 数据分类等级（`public`/`internal`/`confidential`/`restricted`） |
| `retention_policy` | DM | 字符串 | 数据保留策略（如`30 days`、`1 year`、`permanent`） |
| `status` | CONTRACT | 枚举 | 状态标记（`draft`/`active`/`deprecated`） |
| `api_version` | CONTRACT | 字符串 | API版本号（如`v1.0.0`） |

**使用原则**:
- L1-STREAMLINED: 仅使用标准字段（Section 4.2/4.3）
- L2-BALANCED: 标准字段 + L2扩展字段
- L3-RIGOROUS: 标准字段 + L2扩展字段 + L3扩展字段

**示例**:

**L3 DM Front Matter**:
```yaml
---
id: DM-AUTH-001
sn: AUTH
source_vs: VS-AUTH-001
data_classification: confidential  # L3扩展字段
retention_policy: "90 days"        # L3扩展字段
---
```


---

## 2. 命名格式规范

### 2.1 基本格式

```
<PREFIX>-<SN>-NNN
```

**示例**:
- `US-AUTH-001`: AUTH 域的第 1 个 User Story
- `GOAL-CART-042`: CART 域的第 42 个 Goal

### 2.2 带后缀格式

```
<PREFIX>-<SN>-NNN-<SUFFIX>
```

**示例**:
- `DM-AUTH-010-L`: AUTH 域的第 10 个数据模型 (逻辑层)
- `SD-PAY-020`: PAY 域的第 20 个 System Design
- `GOAL-AUTH-030`: AUTH 域的第 30 个 Goal

### 2.3 格式约束

| 元素 | 规则 | 示例 |
|------|------|------|
| PREFIX | 2-4 位大写字母 | `US`, `VS`, `SC` |
| SN | 2-6 位大写字母，可选数字 (详见 Section 1.3) | `AUTH`, `PAY`, `CORE` |
| NNN | 3 位起步递增，可扩展到 4 位 (详见 Section 1.4) | `001`, `205`, `1001` |
| SUFFIX | 可选，大写字母或数字，用 `-` 连接 (详见 Section 1.5) | `-L`, `-POST`, `-P1` |

### 2.4 分隔符规范

- 主要分隔符: `-` (连字符)
- 禁止使用: `_` (下划线)、`.` (点)、`/` (斜杠)

**正确**:
```
US-AUTH-001
GOAL-PAY-020-P1
```

**错误**:
```
US_AUTH_001    # 使用了下划线
US.AUTH.001    # 使用了点
US/AUTH/001    # 使用了斜杠
```

---

## 3. Front Matter 元数据规范

| 字段 | 必选性 | 格式 | 说明 |
|------|-------|------|------|
| `id` | 必选 | `<PREFIX>-<SN>-NNN` | artifact 唯一标识符 |
| `sn` | 必选 | `[A-Z]{2,6}` | 业务域命名空间 |
| `source_*` | 可选 | `source_<TYPE>` | 直接上游 artifact (单个) |
| `related_*` | 可选 | `related_<TYPE>` | 相关 artifacts (列表) |

> **💡 说明**: 除 `id` 和 `sn` 为必选字段外，追溯链字段的使用由各级别AUTHORITY文档定义

---

## 4. 追溯链字段规范

### 4.1 字段命名规则

```
source_<TYPE>:     指向直接上游 (单个)
related_<TYPE>:    指向相关 artifacts (多个)
```

**示例**:
- `source_us`: 来源的 User Story (单个)
- `source_vs`: 来源的 Vertical Slice (单个)
- `related_us`: 相关的 User Stories (多个)
- `related_dm`: 相关的 Data Models (多个)

### 4.2 标准追溯链字段

**source_* 字段示例**:

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| `source_us` | 单个 | 直接来源的 User Story | `US-AUTH-002` |
| `source_vs` | 单个 | 直接来源的 Vertical Slice | `VS-AUTH-001` |

**related_* 字段示例**:

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| `related_us` | 列表 | 相关的 User Stories | `[US-AUTH-002, US-AUTH-003]` |
| `related_vs` | 列表 | 相关的 Vertical Slices | `[VS-AUTH-001]` |
| `related_dm` | 列表 | 相关的 Data Models | `[DM-AUTH-030, DM-AUTH-035]` |

> **💡 说明**: 更多追溯链字段遵循相同命名模式 `source_<type>` 和 `related_<type>`，其中 `<type>` 为小写PREFIX

### 4.3 追溯链语义

**`source_*` (直接上游)**: 指向单个上游 artifact，标识直接来源

**`related_*` (相关制品)**: 指向多个相关 artifacts，标识横向关联

### 4.4 追溯链设计原则

> **🎯 定位**: 本节说明追溯链的核心设计原则，不涉及具体的强制约束。具体的强制约束（哪些字段必填、哪些禁止等）由各级别 AUTHORITY 文档在 Section 3.3 中定义，以支持不同约束级别的差异化需求。

> **术语定义** (SSOT):
> - **追溯主链** (Traceability Chain): 使用 `source_*` Front Matter 字段建立的正向派生链路（例: US → VS → GOAL）
>   - **技术名称**: 派生链 (source_*) - 本文档其余部分使用此技术术语
> - **引用关系** (Reference Relationship): 通过正文引用或 `related_*` 字段建立的横向/治理关系，不改变追溯主链
>   - **技术名称**: 组织网 (related_*) - 本文档其余部分使用此技术术语
>
> **术语统一说明**:
> - "追溯主链" = "派生链 (source_*)" - 同一概念的正式术语与技术术语
> - "引用关系" = "组织网 (related_*)" - 同一概念的正式术语与技术术语
> - AUTHORITY文档使用正式术语（追溯主链、引用关系），便于用户理解
> - 本文档在技术说明中使用技术术语（派生链、组织网），保持文档延续性

**核心设计原则**: 追溯链的主要价值在需求分析和设计验证阶段。VERIFICATION 阶段以功能交付为主，通过简化的追溯机制减少管理复杂度。

#### 4.4.1 阶段追溯的设计价值

**REQUIREMENTS 阶段**：
- 需求到验收标准的追溯（US → AC）
- 建立需求间的横向关联（US ↔ AC ↔ NFR）
- **设计价值**: 确保需求的完整性和可验证性

**DESIGN 阶段**：
- 需求到设计的派生（US → VS）
- 需求到设计输入的锚定（US → SD/DM/UID/CONTRACT）
- VS 作为评审入口：通过 Design Inputs Index 汇总引用设计输入
- **设计价值**: 追溯技术决策的来源，支持设计验证

**VERIFICATION 阶段**：
- 验收驱动汇聚（US → GOAL/SC；`primary_us/source_us` 为默认追溯 SSOT；`source_vs` 仅可选横向校验）
- VERIFICATION 内部通过文件组织（slice_dir）和内容引用建立关联（GOAL 通过 `sc_ref` 配对 SC）
- **设计价值**: 通过 TDD 验证设计假设与契约，通过 GOAL 汇聚信息并驱动下游工具链

#### 4.4.2 追溯字段的使用模式

**派生链 (source_*)** 的作用：
- 标识直接上游的来源 artifact
- 支持正向追溯（从需求找到实现）和反向追溯（从实现回溯到需求）
- 跨阶段传递时，应遵循 REQUIREMENTS → DESIGN → VERIFICATION 的单向流向

**组织网 (related_*)** 的作用：
- 标识同阶段或相邻阶段的相关 artifacts
- 建立横向关联网络，补充派生链未覆盖的关系
- 支持同一 artifact 对应多个关联对象

#### 4.4.3 VERIFICATION 阶段的简化原则 (权威定义 - SSOT)

VERIFICATION 阶段 artifacts 在追溯机制上分为两类：

**汇聚型** (通过 Front Matter 追溯):
- **GOAL**: 统一汇聚点（默认 `primary_us/source_us` 追溯 US；并以 `sc_ref` 配对 SC）
- **SC**: Scenario Collection（默认 `primary_us/source_us` 追溯 US；`source_vs` 仅可选横向校验）

**组织型** (通过文件结构和内容引用):
- **STRUCT**: 项目结构和文件组织
- **AICTXT**: AI 上下文约束

这种分化的目的是：**最小化 VERIFICATION 阶段的追溯开销，让团队专注于功能交付**。

> **术语映射** (与 AUTHORITY Section 1.3/1.4 对应):
> - "汇聚型artifacts使用 `source_*` 字段" = "进入追溯主链" (AUTHORITY文档术语)
> - "组织型artifacts通过正文引用" = "通过引用关系关联" (AUTHORITY文档术语)

> **📝 注**: CONTRACT在DESIGN阶段定义（详见Section 1.6），通过 `source_us/related_us` 锚定需求，可选 `related_sd`/`related_dm` 等治理关联。

> **💡 说明**: 具体的约束定义（哪些字段强制、哪些禁止、哪些可选）由各级别 AUTHORITY 文档定义。示例见：
> - L1 定义: `SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` Section 3.3
> - L2 定义: `SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` Section 3.3
> - L3 定义: `SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md` Section 3.3

---

## 5. 概念间关系与协作模式

### 5.1 派生链 (source_*) vs 组织网 (related_*)

**派生链 (source_*)** - 纵向追溯:
- **单向传递**: 指向1个上游 artifact (禁止列表)
- **阶段传递**: 需求 → 设计 → 实现
- **示例**: `AC` ← `source_us` ← `US`（全级别通用）；`GOAL`/`SC` ← (`primary_us`/`source_us`) ← `US`（默认）；（可选）`GOAL`/`SC` ← `source_vs` ← `VS`（横向校验）

**组织网 (related_*)** - 横向关联:
- **多向引用**: 指向多个 artifacts (列表形式)
- **跨阶段协作**: 建立同级或跨级关联网络
- **示例**: `US` ↔ `related_ac` ↔ `AC`, `VS` ↔ `related_sd` ↔ `SD`, `VS` ↔ `related_dm` ↔ `DM`

### 5.2 协作模式分类

**核心原则**: 一个 artifact 可同时拥有派生链和组织网，两者协作建立完整追溯体系。

| 模式类型 | source_* | related_* | 典型示例 | 说明 |
|---------|----------|-----------|---------|------|
| **纯派生型** | ✅ 有 | ❌ 无 | AC, SC | 从单一上游派生，无横向关联 |
| **纯组织型** | ❌ 无 | ❌ 无 | STRUCT, AICTXT | 无追溯链字段，通过内容引用关联 |
| **混合协作型** | ✅ 有 | ✅ 有 | VS, GOAL, CONTRACT | 既从上游派生，又建立横向关联 |

**混合协作型示例** (VS):
```yaml
id: VS-AUTH-010
source_us: US-AUTH-001            # 派生链: 从需求派生
related_sd: [SD-AUTH-002]         # 组织网: 关联到序列图
related_dm: [DM-AUTH-004]         # 组织网: 关联到数据模型
```

### 5.3 追溯机制说明

#### 5.3.1 追溯链构建原则

**派生链构建** (`source_*`):
- 每个artifact可选择性指向1个直接上游artifact
- 典型派生路径: REQUIREMENTS → DESIGN → VERIFICATION
- 不同级别和阶段可选择不同的派生起点（如 `source_us`；`source_vs` 在 VERIFICATION 中仅作为可选横向校验）

**组织网构建** (`related_*`):
- 建立横向关联和跨阶段引用
- 支持多对多关系,增强追溯完整性
- 补充派生链未覆盖的关联关系

#### 5.3.2 追溯链示例

**标准追溯链骨架** (遵循宪法级规范):
```
US-AUTH-002 (REQUIREMENTS - 用户故事)
  ↓ source_us
AC-AUTH-005 (REQUIREMENTS - 验收标准)  # source_us
VS-AUTH-001 (DESIGN - 垂直切片)  # source_us
CONTRACT-AUTH-002 (DESIGN - 接口契约)  # source_us, related_sd/related_dm(可选)

# VERIFICATION 默认追溯 US（可选 source_vs 横向校验）:
GOAL-AUTH-045 (VERIFICATION - 开发目标)  # primary_us/source_us + sc_ref；（可选）source_vs
SC-AUTH-001 (VERIFICATION - Scenario Collection)  # primary_us/source_us；（可选）source_vs

# 组织型artifacts（通过正文引用建立关联）：
STRUCT-AUTH-001 (VERIFICATION - 项目结构)  # 仅基础字段
AICTXT-AUTH-055 (VERIFICATION - AI上下文)  # 仅基础字段
```

**级别差异说明**:
不同约束级别在 artifact 结构上保持一致（统一12项）；差异仅体现在内容深度与约束强度（详见各级别 AUTHORITY 文档）。

**追溯能力** (遵循宪法级规范):
- **正向追溯** (顺着source_*): `US` → `AC` (验收链) / `US` → `GOAL`/`SC`（默认；`primary_us/source_us`）
- **反向追溯** (逆着source_*): `GOAL`/`SC` → `US`（默认；`source_us`）；（可选）`GOAL`/`SC` → `VS` → `US`（若填写 `source_vs`）
- **横向追溯** (通过related_*): 仅限REQUIREMENTS/DESIGN阶段内部关联

> **💡 说明**: 三阶段架构中，VERIFICATION 默认通过 GOAL/SC 的 `primary_us/source_us` 建立到 REQUIREMENTS 的追溯主链；`source_vs` 若存在仅用于横向校验 DESIGN 的 VS/value_path 一致性；
> DESIGN 阶段的输入文档（SD/DM/UID/CONTRACT）通过 `source_us/related_us` 锚定需求，并由 VS 在正文索引汇总；
> VERIFICATION 阶段其他 artifacts (STRUCT/AICTXT) 通过内容引用和文件组织建立关联，无需 Front Matter 追溯字段
