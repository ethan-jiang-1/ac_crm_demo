# SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS

> **文档定位**: 框架元数据文件的权威定义 (Constitutional Authority)
> **适用范围**: 所有Level (L1/L2/L3)，所有协作模式 (C1/C2/C3)
> **稳定性**: 宪法级文档，修改需谨慎

---

## Section 1: 元数据文件体系

### 1.1 定义

**元数据文件**: AGENTIC SPEC FORGE（ASF）自动维护的**基础设施文件**，用于记录 spec 阶段状态、变量、进度和 artifact 注册。

**核心特征**:
- ❌ **不是artifact** - 无PREFIX-SN-NNN格式ID
- ❌ **不在追溯链中** - 不参与source_*/related_*关系
- ✅ **框架维护** - 由框架自动创建和更新
- ✅ **级别无关** - L1/L2/L3格式完全一致

### 1.2 元数据文件 vs Artifact

| 维度 | 元数据文件 | Artifact |
|------|-----------|----------|
| **数量** | 固定3个 | 固定12种（ALL_LEVELS；Level差异仅内容深度） |
| **命名** | 固定文件名 | PREFIX-SN-NNN格式 |
| **ID格式** | 无ID | 有唯一ID（如US-AUTH-001） |
| **追溯链** | 不参与 | 通过source_*/related_*追溯 |
| **维护方** | 框架自动 | 用户创建 |

### 1.3 封闭性约束

> 🔒 **强制约束**: ASF **仅支持以下3个元数据文件**，**禁止自定义新的元数据文件**。

**标准3文件**:
1. `spec_artifacts_registry.md` - Artifact ID注册表
2. `spec_variables.md` - 核心变量状态
3. `spec_dashboard.md` - 项目进度仪表盘

**禁止行为**:
- ❌ 自定义新的元数据文件（如`project_registry.md`、`task_tracker.md`）
- ❌ 修改标准文件名（如改成`artifacts.md`）
- ❌ 创建级别特定变体（如`spec_registry_l1.md`）
- ❌ 将元数据文件当作artifact（如分配ID `SYS-001`）

---

## Section 2: spec_artifacts_registry.md

### 2.1 目的

**核心职责**: 集中注册所有artifact的ID、宿主文件路径和标题，提供**单一注册源(SSOT)**。

### 2.2 要求

#### 2.2.1 Artifact注册边界（明确定义）

> **CRITICAL**: 此边界定义消除artifact vs metadata的概念混淆，是注册表正确使用的根本保证。

**核心概念：Artifact是信息块（Information Block），不是文件**

> Artifact是**信息流中的独立实体**，寄宿在markdown文件（host file）中，位于特定目录（host directory）下。文件只是容器，不是artifact本身。

**注册对象**:
- ✅ **仅注册具有 PREFIX-SN-NNN 格式 ID 的 artifact信息块**
- ✅ **12种标准artifact类型**: US, AC, NFR, VS, SD, DM, UID, CONTRACT, STRUCT, AICTXT, GOAL, SC

**禁止注册**:
- ❌ **Metadata文件**: spec_variables.md, spec_dashboard.md, spec_artifacts_registry.md（基础设施，不是追溯链中的artifact）
- ❌ **目录/配置文件/其他文档**: 不注册目录、系统配置（.gitignore等）、项目文档（README等）

#### 2.2.2 Artifact vs Metadata 对比（注册行为差异）

| 维度 | Artifacts | Metadata Files |
|------|-----------|----------------|
| **定义** | 信息流中的独立实体（信息块） | 基础设施文件 |
| **ID格式** | PREFIX-SN-NNN (如US-AUTH-001) | 固定文件名（spec_*.md）|
| **位置** | spec/{requirements,design,verification}/ | spec/ 根目录 |
| **追溯性** | 不可变（Front Matter追溯链）| 可修改（无追溯链）|
| **注册行为** | ✅ 必须注册 | ❌ 不注册（避免自指循环）|

### 2.3 标准格式 (SSOT)

> **权威格式定义**: 此处定义的格式是**唯一权威源**。

#### 2.3.1 初始状态

> **CRITICAL**: 明确初始状态防止AI Agent自由发挥。初始registry必须为空，不包含任何artifact条目。

**标准初始内容**:

```markdown
# Artifact ID注册表

> **注册表说明**: `spec/` 元数据（Metadata）- 项目内所有 Artifact 的 `ID → 相对路径 → 标题` 单一注册源（SSOT；PREFIX 缩写来自通用软件工程/敏捷产物类型）。
> **条目格式**: 仅允许 `- {ARTIFACT_ID}: {相对路径}, {标题}`
> **ID格式**: `PREFIX-SN-NNN(-SUFFIX)`（示例：`US-AUTH-001`）
> **Stage标题**: 必须使用 `Stage 1/2/3: REQUIREMENTS/DESIGN/VERIFICATION`（禁止简称）

---

## PREFIX 白名单对照（简写/全称/Level）

> 本节是“缩写词典”，用于第三方快速读懂 PREFIX；不参与条目解析。

### Stage 1: REQUIREMENTS
- `US` — User Story — L1+
- `AC` — Acceptance Criteria — L1+
- `NFR` — Non-Functional Requirements — L1+

### Stage 2: DESIGN
- `VS` — Vertical Slice — L1+
- `SD` — System Design — L1+
- `DM` — Data Model — L1+
- `UID` — User Interface Design — L1+
- `CONTRACT` — Interface Contract — L1+

### Stage 3: VERIFICATION
- `STRUCT` — Project Structure — L1+
- `AICTXT` — AI Context — L1+
- `GOAL` — Goal — L1+
- `SC` — Scenario Collection — L1+

## 追溯字段说明（source_*/related_*）

> 本节是“最小语义入口”，用于第三方理解追溯字段；不参与条目解析。

- `source_*`：指向直接上游 artifact（单个），用于纵向派生追溯
- `related_*`：指向相关 artifacts（列表），用于横向关联/引用，不改变纵向追溯链

## Story Namespace（SN）注册表

> 本节用于解释 SN（Story Namespace / story names base）的含义，并登记本项目的所有 SN。
> 新增 SN 时必须在此处补充（每个 SN 需写清楚它是什么）。
> SN 注册表为项目级命名空间清单，与单个故事数量/单次迭代无关。
> 每个 SN 必须写清覆盖范围 + 排除范围（避免“泛化主域/边界重叠”）。
> SN 是业务域分类桶，不是项目大桶；若范围无法用 1-2 句说清，
> 或出现多角色/多核心流程/多业务域混杂，必须拆分 SN。
> SN 注册表仅覆盖业务域 SN（US/AC/VS/GOAL/SC 使用）；NFR 的 SN=约束类型不在此表登记。

| SN | 含义/范围 | 备注 |
|----|----------|------|
| [待定义] | [本项目尚未登记 SN] | |

## 当前最大序号（按PREFIX）

**REQUIREMENTS**: US=000, AC=000, NFR=000
**DESIGN**: VS=000, SD=000, DM=000, UID=000, CONTRACT=000
**VERIFICATION**: STRUCT=000, AICTXT=000, GOAL=000, SC=000

---

## Stage 1: REQUIREMENTS

[本阶段尚未分配Artifact ID]

## Stage 2: DESIGN

[本阶段尚未分配Artifact ID]

## Stage 3: VERIFICATION

[本阶段尚未分配Artifact ID]

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

**初始状态特征**:
- ✅ 所有PREFIX的最大序号初始化为000
- ✅ 三个Stage章节均为空，使用标准占位符 `[本阶段尚未分配Artifact ID]`
- ✅ 包含完整的引用块（注册表说明/条目格式/ID格式/Stage标题）
- ✅ 包含 SN 注册表区块（`## Story Namespace（SN）注册表`）
- ❌ **不包含任何artifact条目**（因为此时还未创建任何artifact）
- ❌ **不注册metadata文件**（spec_variables.md等不是artifacts）

#### 2.3.2 有artifact状态（示例）

**文件结构**:
```markdown
# Artifact ID注册表

> **条目格式**: 仅允许 `- {ARTIFACT_ID}: {相对路径}, {标题}`
> **ID格式**: `PREFIX-SN-NNN(-SUFFIX)`（示例：`US-AUTH-001`）
> **Stage标题**: 必须使用 `Stage 1/2/3: REQUIREMENTS/DESIGN/VERIFICATION`（禁止简称）

---

## PREFIX 白名单对照（简写/全称/Level）

[同初始状态：词典区，模板固定，不随项目变更]

## 追溯字段说明（source_*/related_*）

[同初始状态：追溯字段说明区，模板固定，不随项目变更]

## Story Namespace（SN）注册表

[同初始状态：SN 注册表区，需登记本项目 SN]

## 当前最大序号（按PREFIX）

**REQUIREMENTS**: US={max}, AC={max}, NFR={max}
**DESIGN**: VS={max}, SD={max}, DM={max}, UID={max}, CONTRACT={max}
**VERIFICATION**: STRUCT={max}, AICTXT={max}, GOAL={max}, SC={max}

---

## Stage 1: REQUIREMENTS

- {ARTIFACT_ID}: {相对路径}, {标题}
- {ARTIFACT_ID}: {相对路径}, {标题}

## Stage 2: DESIGN

- {ARTIFACT_ID}: {相对路径}, {标题}

## Stage 3: VERIFICATION

- {ARTIFACT_ID}: {相对路径}, {标题}

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

### 2.4 条目格式规范 (Critical)

**标准格式**:
```
- {ARTIFACT_ID}: {相对路径}, {标题}
```

**格式要素**:
1. `- ` (短横线+空格)
2. `{ARTIFACT_ID}` - PREFIX-SN-NNN格式（如`US-AUTH-001`）
3. `: ` (冒号+空格)
4. `{相对路径}` - 相对spec/目录（如`requirements/user_stories_auth.md`）
5. `, ` (逗号+空格)
6. `{标题}` - 描述性标题（不含ID部分）

**✅ 正确示例**:
```markdown
## Stage 1: REQUIREMENTS
- US-AUTH-001: requirements/user_stories_auth.md, 用户邮箱登录
- AC-AUTH-001: requirements/acceptance_criteria_auth.md, 登录成功场景验收
- NFR-PERF-001: requirements/non_functional_requirements.md, 登录响应时间

## Stage 2: DESIGN
- VS-AUTH-001: design/vertical_slice_auth.md, 用户登录完整路径
- SD-AUTH-001: design/system_design_auth.md, 认证系统交互设计

## Stage 3: VERIFICATION
- GOAL-AUTH-001: verification/goal_auth.md, 实现用户登录功能
- SC-AUTH-001: verification/success_criteria_auth.md, 登录功能验收
```

**❌ 常见错误**:

| 错误类型 | 错误示例 | 问题 | 正确写法 |
|---------|---------|------|---------|
| 缺少路径 | `- US-AUTH-001: 用户登录` | 缺文件路径 | `- US-AUTH-001: requirements/user_stories.md, 用户登录` |
| 元数据当artifact | `- SYS-001: spec_variables.md, 变量` | 元数据不是artifact | 不应出现在registry |
| 错误PREFIX | `- REQ-001: requirements/overview.md, 需求` | 应该用US/AC/NFR | `- US-MAIN-001: requirements/...` |
| 下划线/Stage拼接 | `- REQ_US_001: requirements/user_stories.md, 登录` | 不符合PREFIX-SN-NNN且把Stage当PREFIX | `- US-MAIN-001: requirements/user_stories.md, 登录` |
| Stage简称标题 | `### 需求阶段 (REQ)` | REQ/DES/IMP 容易与 artifact PREFIX 混淆 | 使用标准 Stage 标题：`## Stage 1: REQUIREMENTS` |
| 缺少SN | `- US-001: requirements/user_stories.md, 登录` | 缺少SN | `- US-AUTH-001: ...` 或 `- US-MAIN-001: ...` |

### 2.5 禁止行为 (Critical)

❌ **禁止将元数据文件注册为artifact**:
```markdown
## 错误 - 禁止
- SYS-001: spec_dashboard.md, 进度快照  ❌
- SYS-002: spec_variables.md, 核心变量  ❌
```

❌ **禁止使用非标准PREFIX**:
```markdown
## 错误 - 禁止
- REQ-001: requirements/overview.md, 需求概览  ❌ 应该用US/AC/NFR
- REQ_US_001: requirements/user_stories.md, 登录  ❌ 下划线/Stage拼接，必须用PREFIX-SN-NNN
- DES-001: design/architecture.md, 架构  ❌ 应该用VS/SD/DM（架构概览写入SD）
- TASK-001: tasks/todo.md, 任务  ❌ TASK不是artifact类型
- EPIC-001: epics/user_mgmt.md, 史诗  ❌ EPIC不是artifact类型
```

**允许的PREFIX**: 详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6
- REQUIREMENTS: US/AC/NFR
- DESIGN: VS/SD/DM/UID/CONTRACT
- VERIFICATION: STRUCT/AICTXT/GOAL/SC

### 2.6 全局强制约束（创建与后续所有更新适用）

> **WHY**: spec_artifacts_registry.md 会在多个 Step/Stage 被持续更新，约束必须集中在宪法层定义，避免各处重复+漂移。
>
> **与 Section 2.3.1 的关系**: Section 2.3.1 定义了初始状态模板（WHAT - 文件应该长什么样），Section 2.6 定义了全局强制约束（WHY - 为什么必须这样+禁止什么）。两者互补：模板提供标准范例，约束防止后续更新漂移。

**必须遵守**：
1. **不得在 registry 中重定义命名规则**：不要新增“Artifact命名规范/注册规则”等章节；命名权威见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`
2. **Stage 标题必须全称**：只允许 `Stage 1/2/3: REQUIREMENTS/DESIGN/VERIFICATION`，禁止 `需求阶段 (REQ)` 等简称
3. **条目格式唯一**：必须使用 `- {ARTIFACT_ID}: {相对路径}, {标题}`（详见 Section 2.4）
4. **ID格式唯一**：`{ARTIFACT_ID}` 必须为 `PREFIX-SN-NNN(-SUFFIX)`；禁止 `REQ_US_001` / `{STAGE}_{CATEGORY}...` 等下划线拼接
5. **结构不可漂移**：必须保留引用块、PREFIX 词典区块、SN 注册表区块、最大序号区块、三个 Stage 章节、最后更新时间戳

---

## Section 3: spec_variables.md

### 3.1 目的

**核心职责**: 记录5个核心变量 + 1个补充变量 + 3个阶段状态，支持跨工作流运行上下文连续性。

### 3.2 要求

**必填内容**:
- 5个核心变量 (NAME/DESC/ROOT/LEVEL/MODE)
- 1个补充变量 (ENTRYPOINTS)
- 3个阶段状态块 (Stage 1/2/3，每个包含状态/开始时间/完成时间)
- 最后更新时间戳

### 3.3 标准格式

```markdown
# SPEC核心变量

> **文件定位**: `spec/` 元数据（Metadata）- 跨工作流运行上下文连续性的唯一变量与阶段状态记录（SSOT，非 Artifact）
> **更新边界**: 禁止自创变量；状态机只允许 `NOT_STARTED/INITIALIZED/REFINED/LOCKED`；入口类型只允许 `WEB_APP/API/JOB/CLI/LIB/MIXED/TBD`

## 核心变量 (5个+1个补充)

1. **SPEC_PRJ_NAME**: `{项目名称}`（人类可读的项目标题）
2. **SPEC_PRJ_DESC**: `{项目描述}`（业务语义，1-3句，≤200字；不写技术栈/实现细节）
3. **SPEC_PRJ_ROOT_DIR**: `{项目根目录绝对路径}`
4. **SPEC_PRJ_LEVEL**: `L1-STREAMLINED` | `L2-BALANCED` | `L3-RIGOROUS`
5. **SPEC_USER_COLLABORATION_MODE**: `C1-CONFIRM` | `C2-PARTICIPATE` | `C3-LEAD`
6. **SPEC_PRJ_ENTRYPOINTS**: `{入口类型标签}`（`WEB_APP`/`API`/`JOB`/`CLI`/`LIB`/`MIXED`/`TBD`）

## 阶段状态 (3个)

### Stage 1: REQUIREMENTS
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **完成时间**: `TBD`

### Stage 2: DESIGN
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **完成时间**: `TBD`

### Stage 3: VERIFICATION
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **完成时间**: `TBD`

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

### 3.4 状态转换

```
NOT_STARTED → INITIALIZED → REFINED → LOCKED
```

| 状态 | 触发时机 |
|------|---------|
| **INITIALIZED** | 各阶段Setup完成时 |
| **REFINED** | 推敲阶段完成时 |
| **LOCKED** | 用户明确锁定时 |

---

## Section 4: spec_dashboard.md

### 4.1 目的

**核心职责**: 可视化展示项目进度，提供 Stage 1/2/3 阶段状态、artifact 统计、里程碑追踪；ExecSpec 进度不在此处记录。

### 4.2 要求

**必填内容**:
- 项目概览 (NAME/LEVEL/MODE/启动时间)
- 3个阶段进度块 (Stage 1/2/3，每个包含状态/开始时间/Artifact统计)
- 里程碑列表
- 最后更新时间戳

### 4.3 标准格式

```markdown
# 项目进度仪表盘

> **文件定位**: `spec/` 元数据（Metadata）- 项目进度的可视化快照（非 Artifact，不参与追溯链）
> **更新口径**: 以 [spec_artifacts_registry.md](./spec_artifacts_registry.md) 为计数来源；状态机只允许 `NOT_STARTED/INITIALIZED/REFINED/LOCKED`

## 项目概览
- **项目名称**: `{SPEC_PRJ_NAME}`
- **执行级别**: `{SPEC_PRJ_LEVEL}`
- **协作模式**: `{SPEC_USER_COLLABORATION_MODE}`
- **启动时间**: `{YYYY-MM-DD HH:MM:SS}`

## 阶段进度

### Stage 1: REQUIREMENTS
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **Artifact统计**: US={count}, AC={count}, NFR={count}

### Stage 2: DESIGN
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **Artifact统计**: VS={count}, SD={count}, DM={count}, UID={count}, CONTRACT={count}

### Stage 3: VERIFICATION
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **Artifact统计**: STRUCT={count}, AICTXT={count}, GOAL={count}, SC={count}

## 意图状态追踪

> **意图提示**: 本表仅跟踪 `spec/` 推敲的 **3 个意图**（Stage 1/2/3）。
> 本表只做“状态记录/前置依赖声明”，不作为执行指令（避免越界）。

| 意图 | 状态 | 备注 |
|------|------|------|
| REQUIREMENTS 推敲 | ⬜ 待开始 | 参考 `spec/spec_variables.md` 中 Stage 1 状态推进（NOT_STARTED → ... → LOCKED） |
| DESIGN 推敲 | ⬜ 待开始 | 参考 `spec/spec_variables.md` 中 Stage 2 状态推进（NOT_STARTED → ... → LOCKED） |
| VERIFICATION 推敲 | ⬜ 待开始 | 参考 `spec/spec_variables.md` 中 Stage 3 状态推进（NOT_STARTED → ... → LOCKED） |

> **状态说明**: ⬜ 待开始 → 🔄 进行中 → ✅ 已完成 | 🔒 未就绪（有前置依赖）

## 里程碑
- **TBD**: 脚手架搭建完成
- **TBD**: REQUIREMENTS推敲完成
- **TBD**: DESIGN推敲完成
- **TBD**: VERIFICATION推敲完成

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

---

## Section 6: 引用关系

**引用层级**:
```
SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md (本文件 - 权威定义)
    ↓ 被引用
执行层文档 (CRAFT/CONSTRAINT/WORKFLOW)
```

**引用示例**:
```markdown
> **权威参考**: 详见 `agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3
```

---

*SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md - 框架元数据文件权威定义 (Constitutional Authority)*
