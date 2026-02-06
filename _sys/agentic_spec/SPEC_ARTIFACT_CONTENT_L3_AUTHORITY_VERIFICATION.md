# SPEC Artifact 内容规范 L3-VERIFICATION 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L3-RIGOROUS VERIFICATION阶段内容深度要求 - 企业级完整性，审计级追溯
> 🎯 **职责边界**: CORE定义"是什么"，L3定义"L3级别怎么写"（企业级规则）
> 🔗 **相关文档**: L3_AUTHORITY_REQUIREMENTS.md（REQUIREMENTS阶段）、L3_AUTHORITY_DESIGN.md（DESIGN阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"
> ✅ **Plan-only（Stage 3）**: 只固化口径（AC/DoD + Evidence + Gate；由 GOAL/SC/AICTXT/STRUCT 承载；Verification Mapping 固化在 AICTXT），不产出代码/命令。

---

## 1. L3-VERIFICATION 内容深度策略

### 1.1 核心原则

**企业级完整性**:
- 完整业务分析和决策记录
- 审计级追溯链（depth=3+）
- 性能/安全/合规全覆盖

**L3-RIGOROUS VERIFICATION 内容要求**:
- **GOAL**: 包含优先级、实现路径规划、验收标准、性能/安全目标
- **SC**: Scenario Collection（Given/When/Then；可映射 Unit/Integration/E2E），覆盖正常+异常+边界（必要时扩展性能/安全场景）
- **STRUCT**: 项目结构，企业级模块化组织，代码分层与测试组织说明
- **AICTXT**: AI上下文，多维质量门禁、性能/安全测试策略、CI/CD工作流 + Verification Organization/Mapping（固定章节）
- **CONTRACT**: 在DESIGN阶段定义（见L3_AUTHORITY_DESIGN.md），VERIFICATION阶段消费与验证

---

## 2. VERIFICATION Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.3
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 VERIFICATION Artifacts 内容规范 (完整版)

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
- GOAL: 目标描述、验收准则、实现路径规划、测试关联
- SC: Given-When-Then、优先级与覆盖范围
- STRUCT: 目录结构、模块划分、测试组织与位置（按技术栈最佳实践；
  例（非穷尽）：`tests/`、`test/`、`src/test/`、`src/__tests__/`、`src/test/java/`）。
  若单元/集成/E2E 合并或映射，必须写清区分规则（目录/命名/标签）。
  本地运行入口（服务拓扑/端口/healthcheck/关键URL；不写脚本流水线）
- AICTXT: TDD策略、质量门禁、Runnable Demo Contract（最小启动/验证步骤 + 可观察信号；证据不在本阶段记账）

**L3增强要求**:

#### 2.1.1 GOAL 内容规范 - L3增强

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L3-RIGOROUS):
- **Verification Organization（固定章节；必须）**: `## Verification Organization`
- **Verification Mapping（固定槽位；必须）**: `### Verification Mapping` 表格（列固定为 `Dimension | Primary Verification | Evidence`）
- **目标描述**: 完整说明要实现什么（包含业务背景、技术上下文）
- **US Snapshot（verbatim; non-SSOT）**: 在 GOAL 正文增加 `## Source US Snapshot`，
  逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）
- **验收准则**: 5-8个完整准则（可量化、可审计）
- **性能目标**: 明确的性能指标（响应时间、吞吐量等）
- **安全目标**: 安全要求和验证（认证、授权、审计等）
- **实现路径规划**: 详细分步说明（规划，非编码）
- **优先级**: P0/P1/P2（含理由）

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
- ✅ 验收准则完整: 5-8个可审计的准则
- ✅ 性能量化: 明确P95/P99等指标
- ✅ 安全完整: 覆盖认证/授权/审计
- ✅ 审计级追溯: 通过Git commit历史、PR记录和Changelog实现

---

#### 2.1.2 SC (Scenario Collection) 内容规范 - L3增强

**结构要求**: SC 文件必须包含 `## Scenarios`，并用多个 `### Scenario:` 子块组织场景。

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 🔗 **冒烟测试完整策略**: 详见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.4.2 (AICTXT)
> - 冒烟测试场景清单和失败处理策略定义于AICTXT
> - SC负责定义所有优先级场景（P0/P1/P2）和详细验证步骤
> - P0场景必须支持快速执行（2-5分钟）

**核心元素** (L3-RIGOROUS):
- **多个子场景**: 一个 SC 文件承载一组场景（Scenario Collection），覆盖 P0/P1/P2 等级
- **Scenario 块**: 每个子场景包含 Given/When/Then（可含 And/But）
- **Then 断言**: 可包含性能/安全/审计相关断言（按 L3 门禁要求）

**BDD粒度控制** (L3完整版):
- **主流程场景**: 3-5个（Happy Path），所有P0场景用于冒烟测试
- **替代路径**: 2-3个（Alternative Flow）
- **边界案例**: 2-3个（Edge Case）
- **性能场景**: 1-2个（Performance Test）
- **安全场景**: 1-2个（Security Test）
- **数量不是目的**: 以“US/AC（或 GOAL 验收准则）的验收检查点是否覆盖 + 四维度（性能/安全/集成/自动化）是否覆盖”为充分性判断依据
- **建议起步**: 常见为 6-10 个 `### Scenario:`（覆盖主流程+替代+边界+性能+安全）
- **结构建议（强烈）**: 在 SC 中增加 `## Coverage (AC/DoD → Scenario)`，逐条列出“验收检查点 → 覆盖的 Scenario”

**优先级分级** (L3必填):
- **P0**: 核心业务路径，冒烟测试必含，失败阻断部署
- **P1**: 重要功能，集成测试覆盖
- **P2**: 边界和异常，完整测试覆盖

**Front Matter要求**:
```yaml
---
id: SC-{SN}-NNN
sn: {SN}
slice_id: {slice_id}
primary_us: US-{SN}-NNN
source_us: US-{SN}-NNN  # 默认 1 个；合并时可为列表（需 merge_reason）
source_vs: VS-{SN}-NNN  # 可选（横向校验）
priority: {P0/P1/P2}  # L3新增
---
```

**质量标准**:
- ✅ 五类场景完整: 主流程+替代+边界+性能+安全
- ✅ 性能量化: 性能场景包含具体指标
- ✅ 安全验证: 安全场景覆盖关键威胁
- ✅ 审计日志: 关键操作有审计说明

---

#### 2.1.3 AICTXT 内容规范 - L3-RIGOROUS

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 🔗 **核心概念见**: `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.4.2

**核心元素** (L3-RIGOROUS):
- **TDD策略**: 70/20/10严格 + 审计追溯、代码审查集成
- **Mock策略**: Mock/Stub/Fake + 审计级验证
- **环境管理完整策略** (L3新增): 环境隔离严格化、配置管理增强、测试数据管理、CI/CD环境配置
- **冒烟测试完整策略** (L3新增): 场景清单、执行时机、失败处理、CI/CD集成
- **质量门禁**: 覆盖率≥90%、多维扫描（ESLint/SonarQube/CodeQL）、性能测试、安全扫描
- **Runnable Demo Contract（必须）**: 最小启动/验证步骤 + 可观察信号（只写可复用事实；本次执行证据不在本阶段记账）

**TDD策略详解** (L3审计级):
- **Red-Green-Refactor循环** + 代码审查:
  - Red: 编写失败的测试 + Peer Review
  - Green: 编写代码使测试通过 + Code Review
  - Refactor: 重构 + 审计追溯（记录重构原因）
- **测试金字塔** (70/20/10严格遵守 + 审计):
  - 70% 单元测试（强制，带审计追溯）
  - 20% 集成测试（强制，带审计追溯）
  - 10% E2E测试（强制，带审计追溯）
  - 每季度审计金字塔比例合规性
- **CI/CD + 代码审查**: Pre-commit hook + PR自动运行 + 代码审查 + 合并前必须通过

**Mock策略详解** (L3审计级):
- **Mock**: 行为验证 + 审计日志
  - 示例: 验证sendEmail被调用1次 + 记录审计日志
- **Stub**: 状态验证 + 版本管理
  - 示例: getUser() 返回测试用户对象 + 记录Stub版本
- **Fake**: 轻量实现 + 审计追溯
  - 示例: InMemoryDatabase + 审计数据操作

**环境管理完整策略详解** (L3新增):

**环境隔离严格化**:
- **开发/测试/预发布/生产环境完全隔离**:
  - 开发环境 (development): 本地开发，热重载
  - 测试环境 (test): 单元/集成测试，隔离数据库
  - 预发布环境 (staging): 生产镜像，完整验证
  - 生产环境 (production): 部署环境
- **环境间禁止数据共享**: 每个环境独立数据库、独立配置
- **权限分级管理 (RBAC)**: 开发者只能访问开发/测试环境、运维可访问全部环境

**配置管理增强**:
- **技术栈适配**: 优先以环境变量作为跨技术栈（可多栈）的统一配置接口；不适用时采用等价注入机制，并保持测试可切换性
- **敏感信息治理**: 密钥/凭证/令牌等由 Secret Manager / CI 平台注入，禁止入库；配置文件不包含明文敏感信息
- **最小权限与轮换**: 按环境分级授权；具备轮换与泄露应对流程
- **可审计性**: 配置变更需评审且可审计（通过平台审计记录或评审流程，工具无关）

**测试数据管理**:
- **数据工厂 (Data Factories)**: 自动化生成复杂关系的测试数据
  - 示例: 生成用户-订单-支付的完整关系数据
- **数据快照 (Snapshots)**: 测试前后自动恢复，避免数据污染
  - 示例: 每次测试前快照、测试后恢复
- **数据隔离**: 多租户测试数据完全隔离
- **数据脱敏**: 生产数据用于测试需脱敏（PII保护）
  - 示例: 手机号137****1234、邮箱u***@example.com

**CI/CD环境配置**:
- **环境自动化部署**: 基础设施与配置自动化
- **环境健康检查**: 标准化健康检查与失败判定
- **环境监控和告警**: 可观测性与告警机制

**冒烟测试完整策略详解** (L3新增):

**场景清单** (L3详细):
- **核心业务路径**: 所有P0场景完整验证
- **数据库**: 连接池状态 + 基础CRUD操作 + 事务完整性
- **关键API**: 所有核心API端点响应验证
- **认证/授权**: 登录/登出/权限验证完整流程
- **第三方服务**: 支付/短信/邮件/OSS等关键服务集成验证
- **缓存服务**: Redis/Memcached可用性检查
- **消息队列** (如适用): RabbitMQ/Kafka连通性验证

**执行时机** (L3严格):
- **开发阶段**:
  - 每次提交前本地运行（强制）
  - Pre-commit hook自动触发（强制）
- **CI/CD阶段**:
  - PR提交时自动运行（强制）
  - 合并到主分支前必须通过（强制）
- **部署后**:
  - 自动触发冒烟测试（强制）
  - 通过后标记部署成功（强制）
- **定时健康检查**:
  - 生产环境每小时运行一次（推荐）
  - 失败则触发告警（强制）

**失败处理机制** (L3新增):
- **回滚策略**: 冒烟测试失败自动回滚到上一版本（强制）
- **告警机制**:
  - 立即通知DevOps团队（Slack/Email/PagerDuty）（强制）
  - 记录失败详情到日志系统（强制）
- **降级策略**:
  - 部分服务失败时启用降级模式（推荐）
  - 关键服务失败则完全回滚（强制）

**CI/CD集成** (L3必填):
- **冒烟测试作为Pipeline的质量门禁**: 失败阻断后续步骤（强制）
- **测试报告自动生成和归档**: 每次运行生成报告（强制）
- **覆盖率和性能趋势监控**: 监控测试覆盖率和性能指标趋势（推荐）

**AICTXT 格式约定（L3）**:

L3 的 AICTXT 正文必须包含以下三个固定标题（标题逐字一致）：

- `## Scope / Coverage Boundary（覆盖边界）`
  - 最小字段：`covered_vs`、`shared_boundary`
  - 要求：覆盖范围必须可审计（例如列出 VS ID 清单或给出明确规则）
- `## Project Profile（Evidence-Based）`
  - 最小字段：`data_complexity`、`ui_complexity`、`integration_complexity`、`async_degree`、`quality_profile`
  - 必须包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)` 子块（标题逐字一致），并逐条给出 `- DRY:` / `- SSOT:` / `- SRP:`（不适用允许 `N/A + reason`；三条仍需出现）
  - 每个字段必须给出 evidence 指针（引用相关 artifacts 的 ID）；证据不足允许写 `N/A + reason`，并在 `### Assumptions` 中写出保守策略与风险
- `## Config Contract (Env Vars)`
  - 必须以表格声明最少需要的 env vars（Key/Meaning/Sensitive/Dev/Test/Staging/Prod/Fail-fast）；即使没有专用端口/主机，也要写 `NO_DEDICATED_PORTS`（或等价声明）行，说明“全部使用系统分配/外部配置”，并列出 fail-fast 策略及审计记录方式。
  - 必须明确环境集合与切换方式（development/test/staging/production 等）与注入来源/覆盖优先级（本地/CI/平台/Secret Manager）；多环境场景需说明冲突解决/优先级策略。
  - 注意：只写 key 与注入来源口径；敏感值禁止写入文档/仓库（由 Secret Manager/平台注入）；**该表是端口/主机/运行期配置的审计级 SSOT**，如需新增键必须先更新 AICTXT 并同步审计记录。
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
- ✅ 70/20/10严格遵守 + 审计追溯
- ✅ 环境管理完整策略（隔离/加密/数据工厂/CI/CD）
- ✅ 冒烟测试完整策略（场景清单/执行时机/失败处理/CI/CD集成）
- ✅ 覆盖率≥90%
- ✅ 审计级追溯（通过Git commit历史、PR记录和Changelog）
- ✅ 工程纪律契约可执行（EDC-DRY-SSOT-SRP；DRY/SSOT/SRP 三条可判定句齐备，且可审计）

**与其他Artifacts协同** (L3完整):
- **与SC协同**: AICTXT定义P0场景选择标准和优先级，SC定义完整场景（含性能/安全）
- **与GOAL协同**: AICTXT固化验证组织与映射（Verification Mapping）；GOAL提供验收准则、性能/安全目标与完成判定
- **与STRUCT协同**: AICTXT定义环境规范与测试策略，STRUCT定义物理位置与测试位置

**L3审计要求**:
- 所有测试策略变更必须有Git commit历史和PR审查记录
- 所有配置变更必须有审计日志
- 所有失败必须有完整的事后分析报告（Post-Mortem）

---

## 3. L3-VERIFICATION 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| STRUCT | 目录分层 + 测试组织/位置（含区分规则；性能/安全如适用） + 依赖管理 | 3/3通过 |
| GOAL | 验收≥5 + 性能/安全标准 + 审计追溯 | 3/3通过 |
| AICTXT | 70/20/10 + Verification Mapping + 性能/安全门禁 | 3/3通过 |
| SC | priority + 五类场景 + 性能量化 + 审计日志 | 4/4通过 |

---

## 4. L3-VERIFICATION 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| AICTXT缺Verification Mapping | 只有策略没有映射 | 必须用固定表格覆盖主要维度并给出证据槽位（性能/安全含在内） |
| SC缺性能边界 | 只有功能场景 | 必须包含性能边界和异常恢复场景 |
| GOAL缺审计追溯 | 无Git历史追溯 | 通过Git commit和PR记录建立审计链 |
