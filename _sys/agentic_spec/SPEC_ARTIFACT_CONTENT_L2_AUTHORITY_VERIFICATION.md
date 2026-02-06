# SPEC Artifact 内容规范 L2-VERIFICATION 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L2-BALANCED VERIFICATION阶段内容深度要求 - 标准协作，平衡质量与效率
> 🎯 **职责边界**: CORE定义"是什么"，L2定义"L2级别怎么写"（标准化规则）
> 🔗 **相关文档**: L2_AUTHORITY_REQUIREMENTS.md（REQUIREMENTS阶段）、L2_AUTHORITY_DESIGN.md（DESIGN阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"
> ✅ **Plan-only（Stage 3）**: 只固化口径（AC/DoD + Evidence + Gate；由 GOAL/SC/AICTXT/STRUCT 承载；Verification Mapping 固化在 AICTXT），不产出代码/命令。

---

## 1. L2-VERIFICATION 内容深度策略

### 1.1 核心原则

**标准化协作**:
- 完整业务上下文，支持团队讨论
- 标准化模板，便于协作理解
- 平衡详细度与效率

**L2-BALANCED VERIFICATION 内容要求**:
- **GOAL**: 包含优先级、实现路径规划、验收标准
- **SC**: Scenario Collection（Given/When/Then；可映射 Unit/Integration/E2E），覆盖正常+异常场景（必要时含边界用例）
- **STRUCT**: 项目结构，标准化模块组织与测试组织说明
- **AICTXT**: AI上下文，测试策略+工作流完整定义 + Verification Organization/Mapping（固定章节）

---

## 2. VERIFICATION Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.3
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 VERIFICATION Artifacts 内容规范 (详细版)

> 🔗 **语义职责**: 见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.3

> 📌 **追溯链字段说明**:
> - **追溯主链**: 通过`source_*`字段建立的纵向派生链路
>   - 验收线: `US → AC` (验收标准从需求派生)
>   - 价值主线: `US → VS` (设计价值流；不在本阶段反向定义)
>   - 验证追踪线: `US → GOAL/SC` (默认SSOT；`source_vs` 仅可选横向校验)
> - **引用关系**: 通过`related_*`字段建立的横向关联网络
>
> **详细定义**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.4

**基础规范** (本节内重复列出):
- GOAL: 目标描述、验收准则、颗粒度原则
- SC: Given-When-Then、BDD粒度控制
- STRUCT: 目录结构、模块划分、测试组织与位置（按技术栈最佳实践；
  例（非穷尽）：`tests/`、`test/`、`src/test/`、`src/__tests__/`、`src/test/java/`）。
  若单元/集成/E2E 合并或映射，必须写清区分规则（目录/命名/标签）。
  本地运行入口（端口/healthcheck/关键URL；不写脚本流水线）
- AICTXT: TDD策略、质量门禁、Runnable Demo Contract（最小启动/验证步骤 + 可观察信号；证据不在本阶段记账）

**L2增强要求**:

#### 2.1.1 GOAL 内容规范 - L2增强

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L2-BALANCED):
- **Verification Organization（固定章节；必须）**: `## Verification Organization`
- **Verification Mapping（固定槽位；必须）**: `### Verification Mapping` 表格（列固定为 `Dimension | Primary Verification | Evidence`）
- **目标描述**: 清晰说明要实现什么（2-3句，包含上下文）
- **US Snapshot（verbatim; non-SSOT）**: 在 GOAL 正文增加 `## Source US Snapshot`，
  逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）
- **验收准则**: 3-5个详细准则（可量化）
- **实现路径规划**: 分步说明（规划，非编码）
- **优先级**: P0/P1/P2

**Front Matter要求**:
```yaml
---
id: GOAL-{SN}-NNN
sn: {SN}
slice_id: {slice_id}
primary_us: US-{SN}-NNN
source_us: US-{SN}-NNN  # 默认 1 个；合并时可为列表（需 merge_reason）
sc_ref: SC-{SN}-NNN
source_vs: VS-{SN}-NNN  # 可选（横向校验）
---
```

**US 集合口径**:
- 本 slice 的 US 集合以对应 VS 的 `source_us + related_us` 为准
- GOAL 的 `primary_us/source_us` 必须覆盖该集合；多 US 用列表写 `source_us`

**质量标准**:
- ✅ 验收准则详细: 3-5个可量化的准则
- ✅ 实现路径规划: 分步说明如何实现（规划，非编码）
- ✅ 验证映射: 能在 AICTXT 的 Verification Mapping 中定位到对应维度的主验证与证据

---

#### 2.1.2 SC (Scenario Collection) 内容规范 - L2增强

**结构要求**: SC 文件必须包含 `## Scenarios`，并用多个 `### Scenario:` 子块组织场景。

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 🔗 **冒烟测试策略**: 详见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.4.2 (AICTXT)
> - 冒烟测试应覆盖核心业务路径（P0场景）
> - P0场景选择标准定义于AICTXT
> - SC负责定义具体场景和优先级标记

**核心元素** (L2-BALANCED):
- **多个子场景**: 一个 SC 文件承载一组场景（Scenario Collection），覆盖主流程+替代+边界
- **Scenario 块**: 每个子场景包含 Given/When/Then（允许 And/But）
- **Then 断言**: Then 可包含多个断言，并能在 AICTXT 的 Verification Mapping 中定位证据口径

**BDD粒度控制** (L2标准版):
- **主流程场景**: 2-3个（Happy Path），其中P0场景用于冒烟测试
- **替代路径**: 1-2个（Alternative Flow）
- **边界案例**: 1-2个（Edge Case）
- **数量不是目的**: 以“US/AC（或 GOAL 验收准则）的验收检查点是否覆盖”为充分性判断依据
- **建议起步**: 常见为 4-6 个 `### Scenario:`（覆盖主流程+替代+边界）
- **结构建议（强烈）**: 在 SC 中增加 `## Coverage (AC/DoD → Scenario)`，逐条列出“验收检查点 → 覆盖的 Scenario”

**优先级标记** (L2推荐):
- 使用Front Matter字段`priority: P0`标记核心业务路径（冒烟测试场景）
- P0场景应简洁、快速（2-5分钟内可执行，见AICTXT冒烟测试策略）

**Front Matter要求**:
```yaml
---
id: SC-{SN}-NNN
sn: {SN}
slice_id: {slice_id}
primary_us: US-{SN}-NNN
source_us: US-{SN}-NNN  # 默认 1 个；合并时可为列表（需 merge_reason）
source_vs: VS-{SN}-NNN  # 可选（横向校验）
---
```

**质量标准**:
- ✅ 场景完整: 主流程 + 替代 + 边界
- ✅ And步骤: 复杂场景使用And组织
- ✅ 验证映射: 该场景在 AICTXT 的 Verification Mapping 中有对应的主验证与证据

---

#### 2.1.3 AICTXT 内容规范 - L2-BALANCED

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 🔗 **核心概念见**: `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.4.2

**核心元素** (L2-BALANCED):
- **TDD策略**: Red-Green-Refactor + CI集成、测试金字塔70/20/10（严格）
- **Mock策略**: Mock/Stub/Fake详细说明
- **测试环境管理** (L2新增): 环境隔离、配置管理、测试数据准备
- **冒烟测试策略** (L2新增): 执行时机、验证范围、失败处理
- **质量门禁**: 覆盖率≥80%、静态扫描（ESLint/SonarQube）、CI/CD集成
- **Runnable Demo Contract（必须）**: 最小启动/验证步骤 + 可观察信号（只写可复用事实；本次执行证据不在本阶段记账）

**TDD策略详解** (L2标准):
- **Red-Green-Refactor循环**:
  - Red: 编写失败的测试
  - Green: 编写最少代码使测试通过
  - Refactor: 重构代码，保持测试通过
- **测试金字塔** (70/20/10严格遵守):
  - 70% 单元测试（快速、隔离、细粒度）
  - 20% 集成测试（模块协作验证）
  - 10% E2E测试（端到端全流程验证）
- **CI集成**: 提交前本地测试 + PR自动运行 + 合并前必须通过

**Mock策略详解** (L2标准):
- **Mock**: 行为验证（验证调用次数、参数）
  - 示例: 验证sendEmail被调用1次且参数正确
- **Stub**: 状态验证（返回固定值）
  - 示例: getUser() 返回测试用户对象
- **Fake**: 轻量实现（内存数据库）
  - 示例: InMemoryDatabase代替MySQL

**测试环境管理详解** (L2新增):

**环境隔离策略**:
- **开发环境** (development): 本地开发，热重载
- **测试环境** (test): 单元/集成测试，隔离数据库
- **生产环境** (production): 部署运行环境（AICTXT 只声明配置接口/注入口径与 fail-fast，不描述基础设施与敏感值）

**配置管理原则**:
- **技术栈适配**: 优先以环境变量作为跨技术栈（可多栈）的统一配置接口；不适用时采用等价注入机制，并保持测试可切换性
- **隔离与最小化**: 测试环境与开发/生产配置隔离；仅声明必要变量与默认值策略
- **敏感信息治理**: 密钥/令牌等敏感信息不入库，由运行环境/CI 的 Secret 注入
- **失败策略**: 关键变量缺失应 fail-fast

**测试数据准备**:
- **Fixtures**: 预定义测试数据（JSON/YAML文件）
- **Factories**: 动态生成测试数据（Faker.js/Factory Bot）
- **数据隔离**: 测试数据库独立（test.db或test schema）

**冒烟测试策略详解** (L2新增):

**定义**:
- 部署后快速验证系统核心功能是否正常
- 执行时间：2-5分钟内完成
- 覆盖范围：核心业务路径（通常是SC中的P0场景）

**执行时机**:
- **开发阶段**: 提交前本地运行
- **CI/CD阶段**: 自动触发
- **部署后**: 验证部署成功

**验证范围**:
- 核心业务流程（最小可行功能）
- 数据库连接检查
- 关键API响应验证
- 第三方服务连通性（如需要）

**质量门禁**:
- **L2推荐**: 在关键节点强制通过冒烟测试（如 PR/合并前、部署后）；其余提交可按团队节奏执行
- CI/CD阶段冒烟测试失败则阻断部署（当该门禁被启用时）
- SC 中用 `priority: P0` 标记冒烟场景；Verification Mapping 中应覆盖 P0 的主验证与证据槽位

**AICTXT 格式约定（L2）**:

L2 的 AICTXT 正文必须包含以下三个固定标题（标题逐字一致）：

- `## Scope / Coverage Boundary（覆盖边界）`
  - 最小字段：`covered_vs`、`shared_boundary`
- `## Project Profile（Evidence-Based）`
  - 最小字段：`data_complexity`、`ui_complexity`、`integration_complexity`、`async_degree`、`quality_profile`
  - 必须包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)` 子块（标题逐字一致），并逐条给出 `- DRY:` / `- SSOT:` / `- SRP:`（不适用允许 `N/A + reason`；三条仍需出现）
  - 每个字段应给出 evidence 指针（引用相关 artifacts 的 ID）；证据不足允许写 `N/A + reason`，并在 `### Assumptions` 中写出保守策略
- `## Config Contract (Env Vars)`
  - 必须以表格声明最少需要的 env vars（Key/Meaning/Sensitive/Dev/Test/Fail-fast）；即便项目当前没有专用端口/主机，也要追加 `NO_DEDICATED_PORTS`（或等价声明）行，用于说明“全部走系统分配/外部配置”，避免后续自由发挥。
  - 必须明确“环境集合与切换方式”（例如 dev/test/ci 等）与“注入来源与覆盖优先级”（本地/CI/平台）；`NO_DEDICATED_PORTS` 行同样要注明遵循的环境集合与 fail-fast 策略。
  - 注意：只写 key 与注入来源口径；敏感值禁止写入文档/仓库；**该表是端口/主机/运行期配置的 SSOT**，如需新增键必须先回到 AICTXT 更新。
  - 若项目存在排他端口/资源并发需求：Dev/Test 写范围，Prod 写固定值，并注明并发选择规则（如按 agent 编号映射槽位）；端口/排他资源只允许运行期注入（env/CLI），禁止通过改源码/配置文件切换端口（避免并发冲突与合并漂移）；不适用则写 `NO_DEDICATED_PORTS` 或明确声明无此需求。
  - 若项目存在本地日志文件输出（如 `logs/`），在表内声明 `LOG_DIR`/`LOG_FILE_PATTERN`（或等价键）并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略。
  - 若测试需要启动长驻服务，注明“非阻塞启动/停止策略”（仅原则，不写命令）。
- **补充要求（放在三块之后）**：必须包含 `## Verification Organization`，并在其下包含 `### Verification Mapping` 表格（列固定为 `Dimension | Primary Verification | Evidence`）；同时写明最小启动/验证步骤与可观察信号（UI/CLI/healthcheck/测试摘要之一）；不在 AICTXT 记录本次执行证据（证据不在本阶段记账 `Progress Snapshot`）。

**Front Matter要求**:
```yaml
---
id: AICTXT-{SN}-001
sn: {SN}
# 注: 不使用source_vs字段（见 NAMING_CORE Section 1.8.2.1：VS覆盖/共享边界在AICTXT正文中说明即可，无需Front Matter追溯）
---
```

**质量标准**:
- ✅ 70/20/10严格遵守
- ✅ 测试环境隔离清晰
- ✅ 冒烟测试策略完整
- ✅ 覆盖率≥80%
- ✅ 工程纪律契约可执行（EDC-DRY-SSOT-SRP；DRY/SSOT/SRP 三条可判定句齐备）

**与其他Artifacts协同** (L2重点):
- **与SC协同**: AICTXT定义P0场景选择标准，SC定义具体场景
- **与GOAL协同**: AICTXT固化验证组织与映射（Verification Mapping）；GOAL提供验收准则与完成判定
- **与STRUCT协同**: AICTXT定义环境与测试策略，STRUCT定义物理位置（含测试位置）

---

## 3. L2-VERIFICATION 典型示例

（示例内容与原文件保持一致，此处略）

---

## 4. L2-VERIFICATION 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| STRUCT | 目录分层 + 测试组织/位置说明（含区分规则） + 命名规范 | 3/3通过 |
| GOAL | priority + 验收≥3 + 实现路径规划 + 依赖 | 4/4通过 |
| AICTXT | 金字塔70/20/10 + Verification Mapping + 规范详细 | 3/3通过 |
| SC | 正常+异常+边界覆盖 + And验证 + priority标注 | 3/3通过 |

---

## 5. L2-VERIFICATION 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| GOAL缺优先级 | 没有priority字段 | 必须标注priority: 高/中/低 |
| SC缺And验证 | 只有Given-When-Then | Then后应有And额外验证 |
| AICTXT缺Verification Mapping | 只写策略不写映射 | 必须用固定表格覆盖主要维度并给出证据槽位 |
| AICTXT金字塔错误 | "80/10/10" | 必须遵循70/20/10标准 |
