# SPEC Artifact 内容规范核心概念权威定义

> 📋 **文档定位**: Artifact内容宪法 - 定义每个artifact的语义职责、核心元素、质量标准
> 🎯 **设计原则**: 极简说根本，只定义语义职责与通用质量标准；不定义各级别的强制要求与量化门禁
> 🔗 **协同文档**: 与SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md对称，命名管"叫什么"，内容管"写什么"
> ⚖️ **职责边界**: CORE_CONCEPTS定义语义职责，L[1-3]_AUTHORITY定义执行要求

---

## 1. 核心术语定义

> **🌐 行业方法论基础**:
> AGENTIC SPEC FORGE（ASF）的artifact体系源于 **Value Stream Mapping (价值流图)** 和 **End-to-End Traceability (端到端追溯性)** 行业实践。value_path四向度设计基于Lean精益方法论，确保从用户交互到价值交付的完整流程可视化和可追溯。artifact内容规范遵循行业最佳实践，支持从需求到实现的完整价值流管理。

### 1.1 Artifact Content（制品内容）

> 🔗 **Artifact定义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 3: Artifact概念
>
> 💡 **本文档职责**: 定义 Artifact **包含什么内容**（不定义Artifact本身，不定义如何命名）

**定义**: Artifact内部需要编写的实质信息，包括业务描述、技术决策、验收标准等。

**三支柱职责分离**:
- **FRAMEWORK**: 定义 Artifact "是什么"（核心属性、分类、依赖链）
- **NAMING**: 定义 Artifact "如何标识"（ID格式、Front Matter结构）
- **CONTENT**: 定义 Artifact "包含什么"（正文语义元素、质量标准）

**示例对比**:
```yaml
# Naming职责: 定义Front Matter格式
---
id: US-AUTH-001
sn: AUTH
---

# Content职责: 定义正文应包含的语义元素
## 用户登录

**业务背景**: ...        ← Content规范
As a 注册用户           ← Content规范
I want to 登录系统      ← Content规范
So that 访问个人数据    ← Content规范
```

### 1.2 Semantic Element（语义元素）

**定义**: Artifact内容中具有明确业务或技术含义的必需组成部分。

**三类语义元素**:
1. **业务语义**: 角色、动作、价值、场景（User Story, Acceptance Criteria）
2. **技术语义**: 架构、组件、接口、数据结构（Architecture, Data Model）
3. **执行语义**: 目标、验收、测试场景（GOAL, SC）

**核心要求**: 每个artifact类型都有其必需的语义元素集合，缺失即不完整。

### 1.3 Bidirectional Engineering（双向工程）

**定义**: Artifact既能指导代码实现（正向），也能从代码提取重建（逆向）的能力。

**两个方向**:
- **正向工程（artifact → code）**: Artifact提供足够信息指导开发实现
- **逆向工程（code → artifact）**: 从现有代码提取信息重建artifact

**核心价值**:
- 支持文档与代码同步
- 支持遗留系统文档恢复
- 确保artifact的实用性和可验证性

### 1.4 汇聚型 vs 组织型 Artifact

> 🔗 **权威定义**: 详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.4.3
>
> 💡 **本节职责**: 从内容组织角度说明两类artifact的区别

**汇聚型 Artifact** (Convergent Artifacts):
- **定义**: 通过Front Matter追溯链建立联系的artifact
- **典型代表**: GOAL, SC
- **追溯方式**: 使用`source_*`字段建立追溯主链
- **内容特点**: 汇聚上游artifact的执行信息，作为统一承接点

**组织型 Artifact** (Organizational Artifacts):
- **定义**: 通过正文引用和文件结构建立联系的artifact
- **典型代表**: STRUCT, AICTXT
- **追溯方式**: 通过内容引用或文件组织，不使用`source_*`字段
- **内容特点**: 组织和管理具体的执行策略、结构和上下文
- **注意**: VERIFICATION 的验证组织由 AICTXT 固定章节承载；STRUCT/AICTXT 通过正文与文件组织建立关联

**设计意图**:
- 最小化VERIFICATION阶段的Front Matter追溯开销
- 让团队专注于功能交付而非元数据管理
- 保持必要的追溯性（通过GOAL/SC）同时简化执行（通过STRUCT/AICTXT）

### 1.5 Front Matter（YAML元数据）

> 🔗 **权威定义**: 详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 3 (Front Matter元数据规范)
>
> 💡 **本节职责**: 从内容角度说明Front Matter的作用和填写要求

**定义**: Artifact文件头部的YAML格式元数据块，包含artifact的标识信息和追溯字段。

**核心字段**:
- **id**: artifact的唯一标识符（如`US-AUTH-001`）
- **sn**: 业务域命名空间（如`AUTH`）
- **source_***: 追溯链字段，指向上游artifact（如`source_us`, `source_vs`）
- **related_***: 组织网字段，关联相关artifact（如`related_nfr`, `related_ac`）

**职责分离**:
- **NAMING_CORE**: 定义字段格式、命名规则、标准字段清单（Section 4.2/4.3）
- **CONTENT_AUTHORITY**: 定义各级别的字段填写要求、必填/可选约束

**Front Matter与正文的关系**:
- Front Matter提供**结构化的追溯和组织信息**，支持工具自动化处理
- 正文提供**语义化的业务和技术内容**，供人类阅读和理解
- 两者互补：元数据支持追溯，正文承载价值

**示例**:
```yaml
---
id: US-AUTH-001          # 标识符
sn: AUTH                 # 业务域
source_us: US-CORE-001   # 追溯主链（可选）
related_nfr: [NFR-SEC-001]  # 引用关系（可选）
---

## 用户登录              ← 正文开始

**业务背景**: ...
```

---

## 2. Artifact 语义职责清单

> 🔗 **三阶段定义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 2
>
> **组织原则**: 按SPEC三阶段（REQUIREMENTS → DESIGN → VERIFICATION）分类

### 2.1 Artifact名称对照表

**完整映射**（统一12个artifacts）:

| 简写 | 英文全称 | 中文名称 | 所属阶段 | 支持级别 |
|------|---------|---------|---------|---------|
| **US** | User Story | 用户故事 | REQUIREMENTS | L1/L2/L3 |
| **AC** | Acceptance Criteria | 验收标准 | REQUIREMENTS | L1/L2/L3 |
| **NFR** | Non-Functional Requirement | 非功能需求 | REQUIREMENTS | L1/L2/L3 |
| **VS** | Vertical Slice | 垂直切片 | DESIGN | L1/L2/L3 |
| **SD** | System Design | 系统设计 | DESIGN | L1/L2/L3 |
| **DM** | Data Model | 数据模型 | DESIGN | L1/L2/L3 |
| **UID** | User Interface Design | 用户界面设计 | DESIGN | L1/L2/L3 |
| **CONTRACT** | Interface Contract | 接口契约 | DESIGN | L1/L2/L3 |
| **STRUCT** | Project Structure | 项目结构 | VERIFICATION | L1/L2/L3 |
| **AICTXT** | AI Context | AI上下文 | VERIFICATION | L1/L2/L3 |
| **GOAL** | Goal | 目标 | VERIFICATION | L1/L2/L3 |
| **SC** | Scenario Collection | 场景集合（Given/When/Then 格式） | VERIFICATION | L1/L2/L3 |

**级别支持说明**:
- L1/L2/L3 的 artifact 结构与数量一致（统一12项）；差异仅体现在内容深度与约束强度

---

### 2.2 REQUIREMENTS Artifacts 语义定义

> 🔗 **阶段语义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 2.1

#### 2.2.1 US (User Story) - 用户故事

**语义职责**: 从用户视角描述业务需求，传达"为谁、做什么、有何价值"

**核心要素**:
- 使用As-Want-So模式表达角色-动作-价值三元组
- 100%业务语言表达，避免技术实现细节
- 传递用户场景和业务价值，支持需求评审与优先级排序
- 作为后续AC、VS、GOAL的业务源头，建立端到端追溯链

**颗粒度（交付视角）**:
- 一条US = 一个可验收成果（交付完成即可演示）
- 允许必要步骤，但不得形成第二个独立成果
- 不以人天/工期衡量，优先以验收边界划分

**快速示例**:
- ✅ 合格：导出昨日营收报表（单一成果）
- ❌ 过大：导出日报 + 设置邮件模板 + 自动发送（多成果）
- ❌ 过小：点击保存按钮（无独立成果）

#### 2.2.2 AC (Acceptance Criteria) - 验收标准

**语义职责**: 将用户故事转化为可验证的具体场景，定义"完成"的标准

**核心要素**:
- 使用Given-When-Then模式描述前提-操作-结果
- 每个AC必须可测试，Then部分可明确判定真假
- 覆盖正常场景、异常场景、边界条件
- 派生自US（source_us），为SC测试场景提供业务验收依据

#### 2.2.3 NFR (Non-Functional Requirement) - 非功能需求

**语义职责**: 定义系统的约束条件和质量属性，而非功能行为

**核心要素**:
- 覆盖性能、安全、可用性、兼容性等质量维度
- 建议量化关键指标（如响应时间、吞吐量）；定性描述也应可验证
- 说明业务理由（为什么需要此约束）和验证方法
- 关联相关US（related_us），影响VS的技术设计决策

---

### 2.3 DESIGN Artifacts 语义定义

> 🔗 **阶段语义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 2.2

#### 2.3.1 VS (Vertical Slice) - 垂直切片

**语义职责**: 定义用户价值从前端到后端的完整实现路径（value_path）

**核心要素**:
- 四维度描述：D1前端交互→D2数据流转→D3后端处理→D4结果反馈
- **UI/交互承载点**: VS在D1维度描述业务交互流程（"用户点击登录→验证成功跳转/失败提示"）；若需要独立的视觉设计文档（线框图、组件库、设计规范），可创建UID artifact（条件化创建，详见UID章节）
- **DESIGN阶段入口与收敛**: VS 在 DESIGN 阶段**最后产出**，用于把已产出的 DESIGN 输入（SD/DM/(UID)/CONTRACT）收敛为可评审入口（例如通过 Design Inputs Index/等价章节实现）
- **追溯口径（关键）**: DESIGN 阶段使用 `source_us/related_us` 锚定需求；**DESIGN 阶段不使用 `source_vs`**。VERIFICATION 阶段 GOAL/SC 默认以 `primary_us/source_us` 追溯 US；`source_vs` 仅可选用于横向校验
- 建立 US 业务需求到 GOAL/SC 的可执行验收桥梁（默认通过 `primary_us/source_us`；GOAL 通过 `sc_ref` 配对 SC）
- 包含技术决策和NFR约束的初步设计方案
- 80%业务语言+20%技术概念，支持PM与技术团队协作讨论

#### 2.3.2 SD (System Design) - 系统设计

**语义职责**: 描述系统组件间的交互时序、关键数据流与架构概览（包含架构概览信息）

**核心要素**:
- 定义参与者（组件/系统）及其职责
- 按时间顺序列出交互步骤，含数据格式说明
- 覆盖正常流程和异常处理（超时、错误、降级）
- **追溯口径**: SD 在 DESIGN 阶段通过 `source_us` 锚定主 US；覆盖多个 US 时用 `related_us` 列出；并与 VS 的“设计输入索引 / 入口章节”保持一致（由 VS 汇总引用 SD，而非 SD 反向引用 VS）

#### 2.3.3 DM (Data Model) - 数据模型

**语义职责**: 定义业务数据的结构、关系和约束

**核心要素**:
- 核心实体及其字段（含类型、长度、约束）
- 实体间关系（1:1/1:N/N:N）、外键、级联规则
- 索引设计、性能优化策略（分区、缓存）
- 审计字段与数据安全控制（按项目合规/治理需求确定）

#### 2.3.4 UID (User Interface Design) - 用户界面设计

> 🔗 **阶段语义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 2.2

**语义职责**: 定义用户界面的视觉设计、交互细节和组件规范

**核心要素**:
- **界面结构与布局**: 页面/组件层级、响应式设计、栅格系统
- **交互设计细节**: 状态转换、动效时长、手势操作、键盘导航
- **视觉设计规范**: 配色方案、字体系统、间距规范、阴影/圆角
- **组件库与设计系统**: 可复用组件清单、品牌一致性、Design Token

**职责边界**:
- **VS-D1承载**: 业务交互流程（"用户输入账号→点击登录→成功跳转主页/失败显示错误"）
- **UID承载**: 视觉执行细节（"登录按钮尺寸48x120px，主色#1890FF，圆角4px，Ant Design Button组件"）

**条件化创建**:
- **创建触发**: 优先 `Visual UI: yes`；未声明时由 LLM 基于需求/设计讨论语义判断为"存在视觉UI界面"（并在对应 VS 中写清 `Visual UI` 结论）
- **混合项目**: VS级别独立判断，部分VS创建UID，部分跳过

**Front Matter要求**:
```yaml
---
id: UID-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填（锚定需求；DESIGN阶段不使用source_vs）
related_dm: [DM-{SN}-001]  # 可选（L2+，关联数据模型）
# L3: 设计系统版本 / 无障碍等级在正文声明（不强制进Front Matter）
---
```

**Level梯度** (CONTENT_CORE只定义核心概念，详细规范见L1/L2/L3_AUTHORITY):
- **L1-STREAMLINED**: 简化界面结构 + 关键组件清单
- **L2-BALANCED**: L1 + 组件库 + 视觉规范 + 可访问性
- **L3-RIGOROUS**: L2 + 设计系统 + 审计级无障碍

---

### 2.4 VERIFICATION Artifacts 语义定义

> 🔗 **阶段语义**: 详见 `SPEC_FRAMEWORK_CORE_CONCEPTS.md` Section 2.3

#### 2.4.1 STRUCT (Project Structure) - 项目结构

**语义职责**: 定义代码仓库的目录组织和模块划分原则

**核心要素**:
- 目录结构（src/test/config/docs）及职责说明
- 模块组织原则（按功能/按层次）和命名规范
- 测试代码分层（unit/integration/e2e）
- 支持双向工程：指导新项目搭建，从现有代码提取结构

#### 2.4.2 AICTXT (AI Context) - AI上下文

**语义职责**: 为AI辅助开发提供TDD策略、测试环境管理规范、冒烟测试策略和质量门禁定义

**核心要素** (所有级别共享概念):
- **TDD策略**: Red-Green-Refactor循环、测试金字塔（70/20/10）、Mock/Stub/Fake使用场景
- **测试环境管理**: 环境隔离策略、配置管理工具、测试数据准备方法
- **冒烟测试策略**: 执行时机、验证范围、失败处理机制
- **开发工作流**: 分支策略、代码审查、CI/CD集成
- **开发规范**: 代码风格、命名约定、注释规则
- **质量门禁**: 测试覆盖率要求、静态扫描、性能基准

**测试环境管理详解**:

**环境隔离策略**:
- **开发环境** (development): 本地开发、热重载、快速迭代
- **测试环境** (test): 单元/集成测试、隔离数据库、Mock服务
- **生产环境** (production): 部署环境（AICTXT主要关注前两者）
- **隔离原则**: 环境间禁止数据共享、配置独立管理

**配置管理原则**:
- **环境变量接口优先**: 优先以环境变量作为跨技术栈（可多栈）的统一配置接口；不适用时采用等价注入机制，并保持测试可切换性
- **技术栈适配**: 变量的加载/注入方式按技术栈与运行平台选择主流做法（本地可用加载器，线上由平台注入）
- **隔离与最小化**: 测试环境与开发/生产隔离；仅声明必要变量与默认值策略
- **敏感信息治理**: 密钥/令牌等敏感值不入库，由 Secret/平台注入；变更需可审计

**测试数据准备方法**:
- **Fixtures**: 预定义静态测试数据（JSON/YAML文件）
- **Factories**: 动态生成测试数据（Faker.js/Factory Bot）
- **数据隔离**: 测试数据库独立（test.db或test schema）
- **高级策略（可选）**: 数据工厂（复杂关系）、数据快照（自动恢复）、数据脱敏（PII保护）

**冒烟测试策略详解**:

**定义与目标**:
- **冒烟测试** (Smoke Test): 在关键节点进行的快速验证测试，用于确认核心功能是否可用
- **执行时间**: 2-5分钟内完成
- **覆盖范围**: 核心业务路径（通常是SC中的P0场景）

**执行时机**:
- **开发阶段**: 提交前本地运行（可选：pre-commit hook）
- **CI/CD阶段**: PR提交时自动触发、合并前必须通过
- **部署后**: 验证部署成功、标记系统可用
- **定时健康检查**: 生产环境可按需定时运行

**验证范围**:
- **核心业务流程**: 最小可行功能（MVP场景）
- **数据库连接**: 连接池状态、基础CRUD操作
- **关键API**: 响应验证、认证/授权基础流程
- **第三方服务**: 连通性检查、缓存服务、消息队列

**失败处理机制**:
- **L1**: 提交前本地检查（可选）
- **L2**: 阻断部署、CI/CD质量门禁
- **L3**: 自动回滚 + 告警通知 + 降级策略

**与其他Artifacts的协同**:

**与SC的协同**:
- **AICTXT定义**: 冒烟测试需覆盖哪些范围、P0 场景选择标准、失败处理与质量门禁
- **SC标注**: 用 `priority: P0/P1/P2` 标记场景优先级；P0 场景需简洁快速，适合作为冒烟测试

**与GOAL的协同**:
- **AICTXT定义**: 验收与证据的组织方式（Verification Organization / Mapping 的固定章节）
- **GOAL定义**: 目标与验收准则（要验证什么）

**与STRUCT的协同**:
- **AICTXT定义**: 测试环境与配置契约（接口与口径）
- **STRUCT定义**: 仓库中这些资产的物理位置与组织原则

**与SD/CONTRACT的协同**:
- **AICTXT定义**: 验收与验证组织口径（偏策略/边界），不承担系统架构与接口细节
- **SD/CONTRACT定义**: 系统设计/接口边界的事实来源（偏结构化输入），为后续验证组织提供依据

**职责边界** (关键原则):
- **AICTXT定义 "What & Why"**: 策略、原因、原则（如何组织验证、如何管理环境与门禁）
- **SC定义 "What to test"**: 具体场景（哪些是P0/P1/P2）
- **GOAL定义 "What to accept"**: 目标与验收准则（完成判定）
- **STRUCT定义 "Where"**: 物理位置（配置放哪里、测试数据存哪里）
- **SD/CONTRACT定义 "Design Inputs"**: 设计输入事实（架构概览/关键数据流/接口边界）

**推荐结构（格式建议）**:

> 本节只给出“推荐组织形状”（提高一致性与可评审性），不定义各级别的强制要求与量化门禁；

为降低口径漂移与遗漏风险，建议在 AICTXT 中使用以下三个固定结构块标题（标题保持原样）：

- `## Scope / Coverage Boundary（覆盖边界）`：本 AICTXT 策略覆盖哪些 VS/共享哪些边界规则
- `## Project Profile（Evidence-Based）`：项目特征画像（结论 + 证据指针；证据不足时写 assumptions 并选 conservative 策略），并在其内部固化“工程纪律契约”（EDC: Engineering Discipline Contract）以降低实现期漂移
- `## Config Contract (Env Vars)`：环境变量契约（key/meaning/fail-fast；敏感值不写入文档/仓库，注入来源由运行环境/CI/平台提供）；**必须**列出全部运行期端口/主机/资源键（含 `NO_DEDICATED_PORTS` sentinel，当项目完全依赖系统分配时也要出现），并注明来源 AICTXT 宿主文件与 SN。若项目存在排他端口/资源并发需求：Dev/Test 写范围，Prod 写固定值，并注明并发选择规则（如按 agent 编号映射槽位）；端口/排他资源只允许运行期注入（env/CLI），禁止通过改源码/配置文件切换端口（避免并发冲突与合并漂移）；若项目存在本地日志文件输出（如 `logs/`），在表内声明 `LOG_DIR`/`LOG_FILE_PATTERN`（或等价键）并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略。若测试需要启动长驻服务，注明“非阻塞启动/停止策略”（仅原则，不写命令）。

- `## Verification Organization`：验证组织（如何把 GOAL/SC/证据组织成可执行与可审计的结构）
  - `### Verification Mapping`：验证映射表（列固定为 `Dimension | Primary Verification | Evidence`）

**工程纪律契约（EDC: Engineering Discipline Contract；放在 `## Project Profile（Evidence-Based）` 内部）**:
- 固定子块标题：`### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)`
- 模板句：`- DRY:`（复用入口/禁止重复的边界）
- 模板句：`- SSOT:`（单一事实来源：哪些定义只能有一份；其余只引用不复制）
- 模板句：`- SRP:`（职责边界：模块/包/组件的职责划分与依赖方向）
- 不适用允许写 `N/A + reason`（但三条必须出现，避免缺口靠猜）

**级别差异**:
- 不同约束级别对测试环境治理、配置约束与质量门禁的强度不同；具体要求以本目录对应级别的 VERIFICATION AUTHORITY 为准

#### 2.4.3 GOAL (Goal) - 目标

**语义职责**: 将VS设计拆解为可执行的开发任务，定义实现边界（规划，非编码）

**核心要素**:
- 目标定义（清晰说明要实现什么，1-2句）
- 验收标准（1-2个核心点@L1，3-5个详细点@L2，5-8个完整点@L3）
- 实现路径规划（分步说明；规划，非编码；含工作量估算@L2+）
- **US Snapshot（verbatim; non-SSOT）**: 在 GOAL 正文增加 `## Source US Snapshot`，
  对本 slice 涵盖的所有 US 逐条粘贴原文（来自 Requirements 宿主；不改写、不删减），
  仅用于评审与上下文快照；SSOT 仍在 REQUIREMENTS，变更必须回写源头。
- 默认追溯到 US（`primary_us/source_us`）；`source_vs` 仅可选横向校验；颗粒度以“可交付验收闭环”为准（通常 1 个 US）

#### 2.4.4 SC (Scenario Collection) - 场景集合（Given/When/Then）

**语义职责**: 用 Given/When/Then（BDD 格式）定义一组测试场景（Scenario Collection），可映射 Unit/Integration/E2E 测试

**核心要素**:
- 文件内包含多个子场景；每个子场景用 Given-When-Then 描述前提-操作-结果
- 覆盖主流程、替代路径、边界案例（L2/L3增加性能、安全场景）
- 默认追溯到 US（`primary_us/source_us`）；`source_vs` 仅可选横向校验；验证组织与映射由 AICTXT 固定章节承载
- 粒度控制：L1主流程1-2个，L2标准版2-3个，L3完整版5-8个

#### 2.4.5 slice_dir 归档口径（内容不变）

- 当前宿主：`spec/verification/<slice_id>/goal.md` + `sc.md`
- 归档宿主：`spec/_verification_archive_<ARCHIVE_KEY>/<slice_id>/goal.md` + `sc.md`（见 `SPEC_ARCHIVE_KEY_SSOT.md`）
- 归档仅改变宿主路径，不改变 GOAL/SC 的内容语义与结构要求

#### 2.3.7 CONTRACT (Interface Contract) - 接口契约

**语义职责**: 定义模块间或系统间的接口协议，支持契约测试和接口边界定义

**核心要素**:
- 请求Schema（字段、类型、验证规则）
- 响应Schema（字段、类型、错误码清单）
- SLA承诺（性能指标P95/P99、可用性99.9%、降级策略）
- 版本管理和兼容性说明
- 支持L1/L2/L3不同深度梯度（简化 < 标准 < 审计）

**Level梯度** (CONTENT_CORE只定义核心概念，详细规范见L1/L2/L3_AUTHORITY):
- **L1-STREAMLINED**: 简化版，基础接口定义 + 请求/响应格式
- **L2-BALANCED**: 标准版，L1 + 错误处理 + 基本SLA
- **L3-RIGOROUS**: 审计级，L2 + 版本管理 + 完整SLA + 契约测试支持

---

### 2.5 Artifact详细规范引用

> 📋 **Artifact详细规范**: 见各级别AUTHORITY文件
> - **REQUIREMENTS阶段**: L[1-3]_AUTHORITY_REQUIREMENTS.md - US/AC/NFR内容规范
> - **DESIGN阶段**: L[1-3]_AUTHORITY_DESIGN.md - VS/SD/DM/UID/CONTRACT内容规范
> - **VERIFICATION阶段**: L[1-3]_AUTHORITY_VERIFICATION.md - GOAL/SC/STRUCT/AICTXT内容规范
>
> ⚖️ **职责边界**: CORE定义artifact语义角色，AUTHORITY定义各级别如何写
## 3. 双向工程原则

### 3.1 正向工程（artifact → code）

**核心原则**: 信息完整性 + 可实现性

**信息完整性**:
- Artifact提供足够信息指导实现
- 避免过度抽象导致实现困惑
- 技术细节逐步细化（REQUIREMENTS → DESIGN → VERIFICATION）

**可实现性**:
- 业务需求可转换为技术设计
- 技术设计可转换为代码实现任务与约束（编码在 Session 4）
- 验收标准可转换为测试用例/测试任务（编码在 Session 4）

**传递链路**:
```
US (业务需求)
  → AC (验收标准)
    → VS (端到端设计)
      → GOAL（目标）
        → SC (测试场景集合)
          → Code (代码实现)
```

### 3.2 逆向工程（code → artifact）

**核心原则**: 结构化提取 + 追溯链恢复

**结构化提取**:
- 从代码结构提取artifact内容
- 使用工具辅助自动化提取
- 人工验证和补充业务语义

**追溯链恢复**:
- 重建artifact间的派生关系（source_*字段）
- 恢复业务价值链路（Code → SC → GOAL → VS → US）
- 验证追溯完整性

**提取策略**:
```
Code (代码实现)
  → 提取测试 → SC (测试场景集合)
    → 提取测试目的 → GOAL（目标）
      → 提取价值路径 → VS (端到端设计)
        → 提取业务价值 → US (用户故事)
```

---

## 4. 通用质量标准

> 📋 **具体检查点**: 见各级别CONSTRAINT文件

### 4.1 质量检查维度

**三大维度**:
1. **业务语言质量**: 业务表达比例符合artifact类型要求
2. **追溯完整性**: source_*/related_*字段有效，追溯链深度符合级别
3. **内容完整性**: 必需语义元素全部存在，符合双向工程能力

**级别差异**: L1/L2/L3对各维度有不同量化标准，详见本目录对应级别的 CHARTER 与 CONTENT_AUTHORITY 文档。

---
## 5. Artifact协作模式

### 5.1 派生协作（source_*字段）

**定义**: 下游artifact从上游artifact派生，建立纵向追溯链

**典型派生链**:
- US → AC: `AC.source_us = US.id`
- US → VS: `VS.source_us = US.id`
- US → GOAL/SC: `GOAL/SC.source_us = US.id`（默认追溯 SSOT；GOAL 还需 `primary_us` + `sc_ref`）
- GOAL → SC: `GOAL.sc_ref = SC.id`（GOAL→SC 配对 SSOT）
- （可选）GOAL/SC → VS: `GOAL/SC.source_vs = VS.id`（横向校验）

**协作要求**:
- 派生artifact必须填写source_*字段
- source_*指向的artifact必须存在
- 派生artifact的业务语义与源artifact对齐

**例外清单**:
- **AICTXT**: 不使用source_*字段，VS覆盖/共享边界在AICTXT正文中说明（详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.8.2.1）

### 5.2 组织协作（related_*字段）

**定义**: 同级artifact间建立横向关联，支持模块化组织

**典型关联**:
- US ↔ NFR: `US.related_nfr = [NFR.id]`
- VS ↔ SD/DM/UID/CONTRACT: `VS.related_sd/dm/uid/contract = [ID]`（按需）
- 验证映射：由 AICTXT 固定章节提供（不通过 GOAL 的 `related_*` 字段横向挂载）

**协作要求**:
- 关联字段为可选（根据需要建立）
- 关联不影响追溯链主路径
- 关联支持跨模块引用

---

## 6. 内容演化原则

### 6.1 正向演化（REQUIREMENTS → DESIGN → VERIFICATION）

**阶段1: REQUIREMENTS**
- 产出: US, AC, NFR
- 特征: 100%业务语言，无技术假设
- 受众: PM/BA/客户

**阶段2: DESIGN**
- 产出: VS, SD, DM, UID, CONTRACT
- 特征: 80%业务语言 + 20%技术概念
- 受众: 技术主管/架构师/PM

**阶段3: VERIFICATION**
- 产出: STRUCT, AICTXT, GOAL, SC
- 边界: Plan-only（不编码）；口径槽位：AC/DoD + Evidence + Gate（GOAL/SC/AICTXT/STRUCT 承载；Verification Mapping 固化在 AICTXT）
- 特征: 技术导向，支持后续代码生成（Session 4）
- 受众: 开发者/测试工程师

**演化规律**: 技术术语密度递增，可执行性递增，业务抽象度递减

### 6.2 逆向恢复（code → 提取 → 重建）

**步骤1: 代码分析**
- 识别: 文件结构、测试代码、业务逻辑
- 工具: AST解析、测试覆盖率分析

**步骤2: Artifact提取**
- VERIFICATION层: 从代码直接提取STRUCT/SC
- DESIGN层: 从交互与数据结构提取VS/SD/DM
- REQUIREMENTS层: 从业务逻辑和测试推断US/AC

**步骤3: 追溯重建**
- 建立source_*链路: SC → GOAL → VS → US
- 验证追溯完整性
- 补充缺失的业务语义

---

## 7. 与其他规范的协同

### 7.1 与NAMING规范的协同

**NAMING职责**: 定义artifact标识和Front Matter格式
**CONTENT职责**: 定义artifact正文的语义元素

**协同原则**: NAMING管"叫什么"，CONTENT管"写什么"，互不重复

### 7.2 与CRAFT规范的协同

**CRAFT职责**: 定义文档组织结构和生产次序
**CONTENT职责**: 定义每个artifact类型的语义要求

**协同原则**: CRAFT管"怎么组织"，CONTENT管"写什么内容"

### 7.3 与CONSTRAINT规范的协同

**CONTENT职责**: 定义artifact内容的语义标准
**CONSTRAINT职责**: 定义质量检查点和验收门禁

**协同原则**: CONTENT定义标准，CONSTRAINT执行检查

---

## 8. 文档维护说明

**修订原则**:
- ✅ 可修订: 补充示例、优化表达、修正错误
- ✅ 可扩展: 新增artifact类型（如L4/L5需要）
- ❌ 禁止: 改变已定义的核心语义职责

**版本管理**:
- 重大修订（新增artifact类型）: 主版本号+1
- 次要修订（补充示例、优化）: 次版本号+1

**反馈机制**:
- 发现内容缺失 → 提Issue → 评审 → 纳入修订
- 发现定义冲突 → 以本文档为准 → 修正下游文档
