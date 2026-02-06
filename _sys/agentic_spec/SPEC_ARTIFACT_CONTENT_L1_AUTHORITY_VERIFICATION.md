# SPEC Artifact 内容规范 L1-VERIFICATION 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L1-STREAMLINED VERIFICATION阶段内容深度要求 - 快速原型，够用即可
> 🎯 **职责边界**: CORE定义"是什么"，L1定义"L1级别怎么写"（简化规则）
> 🔗 **相关文档**: L1_AUTHORITY_REQUIREMENTS.md（REQUIREMENTS阶段）、L1_AUTHORITY_DESIGN.md（DESIGN阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"
> ✅ **Plan-only（Stage 3）**: 只固化口径（AC/DoD + Evidence + Gate；由 GOAL/SC/AICTXT/STRUCT 承载；Verification Mapping 固化在 AICTXT），不产出代码/命令。

---

## 1. L1-VERIFICATION 内容深度策略

### 1.1 核心原则

**快速够用**:
- 用简短小段说明（几句话以内），避免长篇，但信息够让用户反馈
- 核心路径优先，非核心可省略
- MVP导向，追求可用不追求完美

**VERIFICATION阶段简化规则**:
- 基础STRUCT + 核心GOAL/SC
- TDD策略简要说明，测试覆盖≥70%
- 不引入额外 artifact 类型（仅 STRUCT/AICTXT/GOAL/SC）；验证组织与映射固化在 AICTXT
- 接口契约（CONTRACT）在DESIGN阶段定义，VERIFICATION阶段消费与验证

---

## 2. VERIFICATION Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.3
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 VERIFICATION Artifacts 内容规范

> 🔗 **语义职责**: 见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.3

> 📌 **追溯链字段说明**:
> - **追溯主链**: 通过`source_*`字段建立的纵向派生链路
>   - 验收线: `US → AC` (验收标准从需求派生)
>   - 价值主线: `US → VS` (设计价值流；不在本阶段反向定义)
>   - 验证追踪线: `US → GOAL/SC` (默认SSOT；`source_vs` 仅可选横向校验)
> - **引用关系**: 通过`related_*`字段建立的横向关联网络
>
> **详细定义**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.4

#### 2.1.1 GOAL 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **目标描述**: 清晰说明要实现什么（1-2句）
- **US Snapshot（verbatim; non-SSOT）**: 在 GOAL 正文增加 `## Source US Snapshot`，
  逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）
- **验收准则**: 如何判断完成（1-2个核心点）
- **优先级**: P0/P1/P2

**颗粒度原则** (L1简化版):
- ✅ **正确颗粒度**: 1-2个验收准则，1个开发者1-2天完成
- ❌ **过大**: 超过3个验收准则，需要拆分
- ❌ **过小**: 只是函数级别，应该合并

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

**GOAL 信息流（默认以 US 为主单位；VS 仅可选横向校验）**:
- VS定义端到端价值路径 → GOAL定义具体开发目标
- VS的value_path四维度 → GOAL的验收准则覆盖

---

#### 2.1.2 SC (Scenario Collection) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **多个子场景**: 一个 SC 文件承载一组场景（Scenario Collection）
- **Scenario 块**: 每个子场景包含 Given/When/Then（可含 And/But）
- **验收导向**: 场景覆盖主流程为主，能判定真/假

**BDD粒度控制** (L1简化版):

**最小结构骨架**（示例；一个文件内可有多个 Scenario）:
```text
## Scenarios
### Scenario: Happy Path - <Scenario Name>
Given ...
When ...
Then ...

### Scenario: Alternative Flow - <Scenario Name>
Given ...
When ...
Then ...

### Scenario: Edge / Boundary - <Scenario Name>
Given ...
When ...
Then ...
```
- **主流程场景**: 2-3个（Happy Path）
- **替代路径**: 1-2个（Alternative Flow）
- **边界案例**: 0-1个（Edge / Boundary）
- **数量不是目的**: 以“US/AC（或 GOAL 验收准则）的验收检查点是否覆盖”为充分性判断依据
- **建议起步**: 常见为 3-5 个 `### Scenario:`（主流程≥2 + 关键异常/边界≥1）；若明显更少，需能解释为何仍覆盖全部验收检查点
- **结构建议（强烈）**: 在 SC 中增加 `## Coverage (AC/DoD → Scenario)`，逐条列出“验收检查点 → 覆盖的 Scenario”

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

---

#### 2.1.3 STRUCT 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **目录结构**: 主要目录组织
- **模块划分**: 核心模块说明（简化）
- **测试组织与位置**: 按技术栈最佳实践说明（例（非穷尽）：`tests/`、`test/`、`src/test/`、`src/__tests__/`、`src/test/java/`）
- **合并/映射规则**: 单元/集成/E2E 共用目录或命名时，必须写清区分规则（目录/命名/标签）
- **本地运行入口**: 最小启动入口（服务/脚本位置）+ 最小可观察信号（端口/healthcheck/关键URL；不写脚本流水线）

**Front Matter要求**:
```yaml
---
id: STRUCT-{SN}-001
sn: {SN}
---
```

---

#### 2.1.4 AICTXT 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 🔗 **核心概念见**: `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.4.2

**核心元素** (L1-STREAMLINED):
- **TDD策略**: 简化的测试驱动开发指导
  - Red-Green-Refactor基础循环
  - 测试金字塔：70/20/10（建议遵循，比例不做强制）
  - Mock策略简述（Mock/Stub/Fake基本概念）
- **质量门禁**: 基本的质量要求
  - 核心路径覆盖≥70%
  - 基本的提交前检查
  - 可选：快速验证测试（冒烟测试）
- **Runnable Demo Contract**: 最小启动/验证步骤 + 可观察信号（只写可复用事实；执行证据不在本阶段记账）
- **测试环境** (简要): 简要说明测试配置（不做长篇展开）
  - 优先以环境变量作为配置接口；不适用时采用等价注入机制，并保持测试可切换性
  - 本地开发/测试可使用技术栈常见的 env 加载方式；密钥/凭证等敏感信息不入库，交由运行环境注入
  - 准备基础测试数据（fixtures/或test/data/）

**AICTXT 格式约定（L1）**:

L1 的 AICTXT 正文必须包含以下三个固定标题（标题逐字一致）：

- `## Scope / Coverage Boundary（覆盖边界）`
  - 最小字段：`covered_vs`、`shared_boundary`（允许极简；若无共享边界写 `none`）
- `## Project Profile（Evidence-Based）`
  - 最小字段：`data_complexity`、`ui_complexity`、`integration_complexity`、`async_degree`、`quality_profile`
  - 必须包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)` 子块（标题逐字一致），并逐条给出 `- DRY:` / `- SSOT:` / `- SRP:`（不适用允许 `N/A + reason`；三条仍需出现）
  - 证据不足：允许写 `N/A + reason`，并在 `### Assumptions` 中写出保守策略
- `## Config Contract (Env Vars)`
  - 必须以表格声明最少需要的 env vars（Key/Meaning/Sensitive/Dev/Test/Fail-fast），即使项目没有专用端口/主机，也要写一行 `NO_DEDICATED_PORTS`（或等价声明）说明“全部使用系统分配/外部配置”，避免编译期随机发挥
  - 必须明确环境集合与切换方式（至少 development/test；若存在部署环境可补充 production），并说明注入来源口径
  - 注意：只写 key 与注入来源口径；敏感值禁止写入文档/仓库；**Env 表即为端口/主机/资源配置的 SSOT**，如需新增键必须先回到 AICTXT 更新
  - 若项目存在排他端口/资源并发需求：Dev/Test 写范围，Prod 写固定值，并注明并发选择规则（如按 agent 编号映射槽位）；端口/排他资源只允许运行期注入（env/CLI），禁止通过改源码/配置文件切换端口（避免并发冲突与合并漂移）；不适用则写 `NO_DEDICATED_PORTS` 或明确声明无此需求
  - 若项目存在本地日志文件输出（如 `logs/`），在表内声明 `LOG_DIR`/`LOG_FILE_PATTERN`（或等价键）并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略
  - 若测试需要启动长驻服务，注明“非阻塞启动/停止策略”（仅原则，不写命令）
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
- ✅ TDD循环说明清晰
- ✅ 测试金字塔比例明确（70/20/10）
- ✅ 覆盖率目标≥70%
- ✅ 工程纪律契约清晰（EDC-DRY-SSOT-SRP；DRY/SSOT/SRP 三条可判定句齐备）

**L1简化原则**:
- 最小化规范，够用即可
- 测试环境配置说明可选（1-2句话）
- 冒烟测试可选提及"快速验证"
- 避免过度设计，快速验证优先

---

## 3. L1-VERIFICATION 典型示例

### 3.1 GOAL示例（良好）

```markdown
---
id: GOAL-STUDY-001
sn: STUDY
slice_id: {slice_id}
primary_us: US-STUDY-001
source_us: US-STUDY-001
sc_ref: SC-STUDY-001
source_vs: VS-STUDY-001 # 可选（横向校验）
---

## 开发创建学习计划功能

## Source US Snapshot（verbatim; non-SSOT）

### US-STUDY-001
As a 学习者, I want to 创建学习计划, so that 我能持续跟踪学习目标。
Business Context: 需要把学习计划保存并在列表中回看。

### 目标定义
支持用户创建学习计划功能，包括表单输入和数据保存

### 验收标准
- 用户能输入计划名称和描述
- 用户能设置开始和结束日期
- 创建成功后在列表中显示
```

---

## 4. L1-VERIFICATION 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| STRUCT | Front Matter + 目录结构 + 测试/运行说明 | 3/3通过 |
| AICTXT | Front Matter + TDD策略 + 覆盖率 | 3/3通过 |
| GOAL | Front Matter + 目标明确 + 验收可测 | 3/3通过 |
| SC | Front Matter + Given-When-Then + 可验证 | 3/3通过 |

---

## 5. L1-VERIFICATION 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| GOAL目标模糊 | "优化性能" | "实现XX功能，包括YY" |
| SC场景不完整 | 只有Given-When | Given-When-Then必须全有 |
| STRUCT目录缺失 | 只有src/ | 必须说明测试组织/位置与运行入口/信号 |
