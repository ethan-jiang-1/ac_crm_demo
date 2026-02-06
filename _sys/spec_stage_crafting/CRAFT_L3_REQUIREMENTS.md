# CRAFT_L3_REQUIREMENTS L3严格控制指导文档

> 🎯 **系统执行指令**: 需求收集分析场景→REQUIREMENTS阶段需求工作充实引导(L3)，细粒度完整追溯导向
> 📊 **核心聚焦**: 需求收集工作充实指导 - 业务理解深化→需求挖掘全面→设计质量提升
> 📁 **级别特征**: L3-RIGOROUS (适量专业文档，规范化目录体系，严格质量控制偏好，完整INVEST用户故事管理，适用于任意规模团队)
> 🔧 **协作模式**: C3-LEAD模式("我要控制") - 用户主导需求控制→系统提供专业建议→用户决策执行
> ⚡ **体系定位**: 创意激发者，支撑脚手架生产+后期推敲，验收标准由spec_stage_constraints定义
> 🏗️ **文档架构**: MD+XML混合设计，核心指导内容全部封装在XML标记内，实现LLM精确提取和Level间无缝切换

## 🔗 规范权威引用

> - 命名核心概念定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` (PREFIX, SN, Front Matter, 追溯链字段)
> - L3级别执行要求见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md` (必填 artifacts, 严格模式, 验收标准)
> - **ACA宪法**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` - 不变量与契约定义 (I1-I4, C1-C3, PDCA)
> - **L3宪章**: `../agentic_spec/SPEC_ACA_L3_CHARTER.md` - L3质量标准 (10-15检查点, 通过率≥95%, 三层追溯)

## 📋 L3-RIGOROUS 特征说明

**定位**: 严格质量控制，端到端溯源优先

**核心特征**:
- **流程**: 严格状态控制配合结构化记录，聚焦事实采集与跨工具链链接
- **验证**: 端到端溯源，关键决策记录背景/责任/证据，双重验证，低容错
- **组织**: 专业文档，规范化目录体系，完整INVEST用户故事管理
- **追溯**: 完整的三层追溯体系；关键决策的审计落点在 DESIGN 阶段 SD 的 `### Key Decisions / Trade-offs`（或等价章节）
- **协作**: C3-LEAD模式("我要控制")，用户主导需求控制，强化治理和合规

**严格质量约束**:
- 📋 **严格质量控制**: 确保专业完整性和可跟踪性，采用完整INVEST评价体系
- 💼 **标准化实践**: 集成专业需求工程实践，支持标准化项目管理流程
- 🎯 **规范化表达**: 使用团队标准术语和规范化表达，确保项目成果可维护性
- 🔍 **可解释性**: 每个需求决策都可追溯、可回放、可验证溯源

### 🎯 XML标记体系说明 (L3特有)

#### 第一级标记 (craft-requirements-req[1-4]-l3)
**目的**: 包含L3级别REQUIREMENTS阶段的**完整指导内容**，作为LLM提取和Level切换的**整体单位**

#### 第二级标记 (完整说明)

**6个标准维度子标签** (所有阶段通用 - 要求1):
1. `<document-organization>` - **文档组织架构策略**: 该级别需要多少文档、如何配置文档结构、基本协作约束、目录结构展示, 用户故事为核心，简单需求平铺组织，中等复杂可用Feature分组
2. `<directory-hierarchy>` - **目录层级组织**: 文件夹结构、层级深度控制、文件布局规范、导航方式设计
3. `<categorization-granularity>` - **分类粒度策略** [REQUIREMENTS主攻]: 如何分类需求内容、分类细度控制、组织逻辑设计, 用户故事为核心，按需求复杂度选择：平铺 → Feature分组
4. `<interconnection-complexity>` - **关联复杂度管理**: 文档间引用关系、依赖复杂度、交叉引用策略
5. `<artifact-completeness>` - **内容深度策略**: 每个文档写多少内容、详细程度把握、充实度标准定义
6. `<formalization-level>` - **形式化程度**: 模板规范度、结构严格性、AI执行技巧、认知要点集成

**REQUIREMENTS阶段专项子标签**:
- **要求2_需求格式** (3个子标签): `<requirement-structure>`、`<format-standards>`、`<expression-quality>`
- **要求3_验收标准** (3个子标签): `<validation-approach>`、`<acceptance-criteria>`、`<testing-alignment>`
- **要求4_质量与协作** (3个子标签): `<quality-assurance>`、`<drafting-refining>`、`<stage-verbatim-directive>`

### ⚠️ 重要原则澄清 (L3参考)

> 🎯 **维度本质 > 表面形式**: L3的核心是端到端溯源和严格控制，不仅是具体的文件组织形式
> 📁 **文件/目录是表现**: 文件数量、目录结构只是维度的外在表现，重点是背后的完整追溯体系和质量保证机制
> 🚫 **避免表面约束**: 不要被"专业文档"、"10个检查点"等表面描述约束，关注L3端到端溯源的维度本质
> ✨ **指导性优先**: CRAFT是创意激发者，松耦合高内聚的指导性存在，而非行为约束者

<craft-requirements-req1-l3>

**需求精研_要求1_文档体系** L3需求精研：

<document-organization>
**📁 Artifact Host File（制品宿主文件）命名约束**: `[placeholder_file]` → `snake_case` 文件名的映射完全遵循 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8；拆分多文件仅允许追加有语义的 `_[scope_token]` 后缀保持族名一致（例如 `_auth`/`_mobile`）；禁止 `_partN`；禁止用 artifact ID 命名宿主文件（如 `US-MAIN-001.md`/`AC-MAIN-001.md`/`NFR-PERF-001.md`）

**📋 受众定位约束**（REQUIREMENTS阶段质量标准）：
- **主要读者**: 治理评审/合规检查/第三方追溯专家（需要验证业务逻辑和追溯链条）
- **语言要求**: 100%业务语言，绝对避免技术术语，强调完整追溯性
- **可读性标准**: 任何非技术背景追溯评审人员都能理解业务逻辑和追溯关系
- **L3严格控制**: 合规与治理角色需要验证需求完整性和追溯链条，建议确保业务逻辑清晰可核验

**🚫 严格避免的技术术语**：
- 技术实现细节（数据库、API、前后端、服务器、中间件）
- 技术指标（响应时间<1s、性能参数、吞吐量、并发数）
- 技术术语（CRUD、Token、登录态、JWT、接口、认证、事务）
- 框架名称（React、Vue、Node.js、Express、PostgreSQL、Redis）
- 技术格式（JSON、HTTP、REST、GraphQL、请求/响应）
- **过程式代码**（函数调用、执行步骤、控制流程） ← ⚠️ 硬性约束

**✅ 推荐的业务语言**：
- 业务功能（用户可以登录、查看任务、添加信息、管理数据）
- 业务流程（用户输入信息后看到确认消息，系统记录操作）
- 业务概念（界面、系统、信息、状态、权限、角色）
- 业务价值（提高效率、方便管理、节省时间、保证安全）

**技术术语密度 = 0%**（REQUIREMENTS阶段硬性要求）

### 🎯 L3层级的Artifact类型支持

L3-REQUIREMENTS支持**3个核心artifact类型**（引用L3_AUTHORITY）：
- **核心类型**: User Story（US）、Acceptance Criteria（AC）、Non-Functional Requirements（NFR）
- **L3严格化**:
  - 100%完整INVEST六维度评价（I/N/V/E/S/T 各维度深化）+ 2个增强维度（风险可管理 + 完整性保证）
  - 完整Gherkin语法支持，BDD自动化测试映射
  - 企业级约束管理和影响矩阵
- **完整规格**: 专业需求工程标准，支持第三方溯源验证
- **权威定义**: 见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md`

⚠️ **封闭性约束**: L3-RIGOROUS REQUIREMENTS **仅支持上述3个artifact类型** (US/AC/NFR)，
**禁止自定义新的artifact类型**（如TASK/EPIC/FEATURE/MODULE等）。
未在 `../agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md` 中定义的artifact类型
无法被框架识别和追溯，将成为信息孤岛，无法满足企业级合规审查要求。

**禁止示例**:
- ❌ TASK-AUTH-001 (任务，应该用US表达)
- ❌ EPIC-AUTH-001 (史诗，应该拆分为多个US)
- ❌ FEATURE-AUTH-001 (功能，应该用US表达)
- ❌ REQ-AUTH-001 (需求，应该用US/AC/NFR)
- ❌ MODULE-AUTH-001 (模块，应该用US组织)

**权威来源**: 完整artifact类型清单见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md` Section 3.2

### 🎯 企业级严格控制的文件组织

⚠️ **泛化说明**：以下示例中 `[...]` 表示占位符，AI Agent应根据项目特点智能填充具体名称。各形式只是展示不同的组织方式，具体文件名由项目决定。

**L3控制特征**: C3-LEAD模式("我要控制"）严格治理导向

**形式1：按业务域分文件模式（推荐）**
```
requirements/
├── [user_stories_file]           # 域1（AUTH）
├── [user_stories_file]           # 域2（ORDER）
├── [acceptance_criteria_file]
└── [non_functional_requirements_file]
```
**优点**: 分域清晰，便于治理聚焦单一业务主题，推荐US≥5个的项目使用

**形式2：完整分域模式（中大型项目）**
```
requirements/
├── [user_stories_file]               # Feature A (如 user_stories_auth.md，遵循 SN 命名)
├── [user_stories_file]               # Feature B (如 user_stories_order.md)
├── [acceptance_criteria_file]        # Feature A (acceptance_criteria_auth.md)
├── [acceptance_criteria_file]        # Feature B (acceptance_criteria_order.md)
└── [non_functional_requirements_file]
```
**适用**: 中大型项目（10-50 Stories），支持Feature→Story追溯链，Feature是AI Coding的最大组织粒度

> ⚠️ **Artifact Host File 提示**：L3 REQUIREMENTS 仅允许 `[user_stories_file]`、`[acceptance_criteria_file]`、`[non_functional_requirements_file]`。按 Feature/域拆分时，可基于这些占位符复制多个文件，并通过 `sn`/目录区分语义；严禁创造新的 `_featureX_file` 或 `_domainX_file` 占位符。

### 📋 L3组织指导（严格控制）

**核心原则**：
- **端到端追溯**: Feature→Story→AC完整验证链条，零断裂
- **质量门禁**: 100%完整INVEST六维+2个增强维度评价，支持独立第三方核验
- **专业文档**: 满足合规审查和治理要求的专业标准
- **AI Coding适配**: Feature是最大组织粒度，确保AI单次处理能力范围内

**治理特有要求**：
- **定期评审**: 追溯完整性和质量标准合规性的定期检查（建议双周）
- **溯源就绪**: 所有决策点透明记录背景、责任人和支撑证据，可供第三方核验
- **变更控制**: 任何需求变更都要记录影响分析和回归范围
- **质量指标**: 跟踪INVEST完整性通过率（目标≥95%），追溯断裂数（目标=0）

**适配决策因子**：
- **内容规模**：少（<10 Stories）用形式1，多（10-50 Stories）用形式2
- **组织层级**：小团队→形式1，大团队→形式2，需明确Feature所有者和审批人
- **AI Coding考量**：Feature是AI单次处理的最大粒度，超大项目按Feature分批处理
- **可维护性**：选择能支持长期维护和定期溯源验证的形式，优先第三方可追溯性

**L3强制的元数据和注册体系**（企业级合规必需）：
- **Front Matter规范**（每个artifact必填）：
  - id: artifact唯一标识（如US-001、AC-001）
  - sn: Story Namespace，对应DDD业务域（如AUTH、PAYMENT）
  - source_us/related_ac: 追溯链字段（建立artifact间的关联）
- **_artifacts_registry.md**（L3必需）：
  - 集中登记所有artifact的ID、路径、最后更新时间
  - 支持快速查找和追溯关系验证
- **追溯校验流程**（L3必需）：
  - 通过 `source_*`/`related_*` 字段（如 US.related_ac、AC.source_us、VS.source_us）建立端到端溯源链；下游阶段在需要时声明其对本阶段产物的依赖（REQUIREMENTS 不预设下游字段口径）
  - **两条平行追溯链**：
    - **验收线**: `US → AC`（验收标准从需求派生）
    - **价值主线**: `US → VS`（下游阶段消费 VS/US 作为输入；追溯口径由下游权威定义）
  - 在 `requirements/_artifacts_registry.md` 中维护覆盖列（如 related_ac_count、vs_alignment）以呈现验收线和价值主线的完整映射
  - 校验时运行脚本/表格生成派生的 traceability view（临时报告即可），无需维护独立的 TR artifact
- **_change_log.md**（L3必需）：
  - 需求变更日志，记录所有调整、影响范围、决策理由、责任人、时间戳
  - 支持回溯变更历史和影响分析
  - 每次变更的关键取舍记录（写入_change_log或评审记录；需可审计）

**L3特征**: 专业需求工程标准，企业级合规治理就绪，支持独立第三方溯源验证，完整的决策和变更可追溯性

## 🔗 内容深度参考

**权威来源**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_REQUIREMENTS.md`

**详细要求**: 文档创建时AI会Read该AUTHORITY文件并识别REQUIREMENTS阶段需要的artifact（US (User Story)、AC (Acceptance Criteria)、NFR (Non-Functional Requirements)），获取完整的artifact内容规范。

</document-organization>

<directory-hierarchy>
**策略定位**：与上述三种文件组织形式对应，支持平面或多层分层结构，不同形式支持不同的治理和追溯复杂度

⚠️ **泛化说明**：以下示例中 `[...]` 表示占位符，AI Agent应根据项目特点智能填充具体名称

**完整目录结构** - **形式1：标准三文件模式** (小规模<10 Stories):
```
spec/
├── spec_variables.md         # SPEC动态记录：核心变量状态（框架维护）
├── spec_dashboard.md         # SPEC动态记录：进度仪表盘（框架维护）
├── spec_artifacts_registry.md # SPEC动态记录：全局Artifact ID注册（框架维护）
└── requirements/
    ├── [user_stories_file]           # 项目业务文件：所有US（含完整INVEST）
    ├── [acceptance_criteria_file]    # 项目业务文件：所有AC（完整Gherkin）
    └── [non_functional_requirements_file]                    # 项目业务文件：NFR类型
```
简洁集中，基础追溯（US-AC一对多）

**形式2：Feature分组** (中大型规模10-50 Stories):
```
spec/
├── spec_variables.md, spec_dashboard.md, spec_artifacts_registry.md
└── requirements/
    ├── [user_stories_file]                             # Feature A
    ├── acceptance_criteria_core.md, acceptance_criteria_support.md  # 基于 `[acceptance_criteria_file]` 的派生命名
    ├── non_functional_requirements.md
    └── requirements_roadmap.md       # Feature依赖导航（普通文档，可选）
```
模块化追溯（Feature内部完整，Feature间依赖可追踪）；支持团队并行维护；Feature是AI Coding最大处理粒度

> ⚠️ **Artifact Host File 提示**：L3 REQUIREMENTS 仅允许 `[user_stories_file]`、`[acceptance_criteria_file]`、`[non_functional_requirements_file]`。需要按域/Feature 拆分时，直接把文件命名为 `user_stories_auth.md`、`acceptance_criteria_mobile.md` 等（在同一宿主族名上追加后缀），严禁发明新的 `_feature1_file`、`_domainX_file` 占位符。

**SPEC动态记录说明**（框架系统层）：
- 这四个 `spec/spec_xxx.md` 文件是**框架自动创建和维护**的元数据文件
- 记录**全局项目执行**过程中的变量、进度、变更、ID等信息
- **影响范围**：跨所有Stage（REQUIREMENTS、DESIGN、VERIFICATION）
- **支持企业级协作**：团队可查看 spec_dashboard.md 了解项目整体进度，查询 spec_artifacts_registry.md 防止全局ID冲突，通过 SD 的 `### Key Decisions / Trade-offs` 追溯关键架构决策（L3企业级审计标准）
- 支持跨工作流运行上下文连续性，帮助框架"记住"项目状态

**L3治理必需的文件与追溯校验说明**（项目业务层 - enterprise-level governance requirement）：

L3强调端到端溯源和决策可追溯性，要求以下**REQUIREMENTS阶段专用**的治理工件：
1. **`requirements/_artifacts_registry.md`**：集中登记本阶段所有artifact的ID与路径，并可新增 `related_ac_count` / `vs_count` / `design_alignment` 等列，直接呈现**两条平行追溯链**的 coverage 信息（验收线: US→AC，价值主线: US→VS→GOAL/SC）（无需重复记录 owner/version/status）。
2. **`requirements/_change_log.md`**：记录需求变更背景、责任人、影响范围，实现决策可追溯。
3. **Traceability Review Checklist**：以脚本/表格形式验证 `source_*` 字段的闭环（可以是派生报告）。例如：验证脚本检查 "每个 US 必须存在 AC"、"每个 AC 需映射测试场景"等。

**重要区分**：
| 对比维度 | SPEC动态记录（`spec/spec_xxx.md`） | L3治理文件/流程（`requirements/_xxx.md` + Traceability Review） |
|---------|------------------|---------------------|
| **层级** | AGENTIC SPEC FORGE 系统层 | 项目业务层（L3治理） |
| **创建者** | 框架自动创建 | 用户主动创建（L3要求） |
| **影响范围** | 全局（跨所有Stage） | 本阶段（REQUIREMENTS） |
| **维护者** | 框架自动维护 | 团队主动维护 |
| **溯源目标** | 项目执行过程追溯 | 需求工作成果溯源验证（借助 `source_*` + registry 列） |
| **示例** | spec_artifacts_registry.md（全局ID汇总） | requirements/_artifacts_registry.md、requirements/_change_log.md、Traceability Review Checklist |

这些L3治理文件是**L3-REQUIREMENTS阶段的治理工作内容**（非框架系统文件），由项目团队创建和维护，支持企业级合规和第三方溯源验证。

**L3目录组织原则**（强制要求）：
- **同一artifact类型集中管理**：US、AC、NFR必须分文件或分目录，避免混合
- **追溯链完整**：每个Story必须有对应的AC，每个AC必须追溯到US
- **元数据注册表**：使用形式3时，必须维护 `_artifacts_registry.md` 记录所有 artifact 的ID与路径，并可追加 coverage 列（related_ac_count / test_alignment 等）用于校验
- **变更追踪**：所有需求变更必须在 `_change_log.md` 中记录背景、责任人、影响范围
- **合规就绪**：目录结构应支持第三方溯源验证和合规检查，所有决策点可追溯

**质量标准**：
- 目录结构清晰，支持企业级的组织和追溯
- 同一artifact类型的内容集中管理
- 避免混合不同artifact类型在同一文件中
- 支持第三方溯源验证和合规查验
- **L3特有**：追溯注册表和变更日志完整，所有决策背景可验证
</directory-hierarchy>

<categorization-granularity>
**分类策略**：按artifact类型、DDD业务域、Feature层次多维度组织，支持企业级严格质量控制和合规治理

**核心分类维度**：
- **按Artifact类型**：User Story / Acceptance Criteria / NFR（三个类型各自独立管理，确保追溯清晰）
- **按DDD业务域**（强制）：L3必须进行DDD战略设计，明确Bounded Context边界，识别核心域/支撑域/通用域
- **按Feature层次**：支持Story-Feature两层组织（简单项目Story平铺→中大型项目Story+Feature），Feature是AI Coding最大粒度
- **按内容规模**：根据内容量选择按域分文件或完整分域模式
- **按治理维度**：明确所有权（Feature Owner）、变更权限、审批流程、合规要求

**L3 DDD战略设计要求**（2-4小时，必需）：
- **目标**：识别核心域/支撑域/通用域，定义Bounded Context，并在 `spec/spec_artifacts_registry.md` 的 `## Story Namespace（SN）注册表` 段落登记
- **流程**：列举业务能力 → 自然聚类 → 命名验证 → 更新 `spec/spec_artifacts_registry.md` 的 SN 注册表段落
- **L3强制约束**：所有项目必须使用分域，严禁使用MAIN单域（企业级治理要求）
  - 便利店项目（6个职能）：强制按域分组（INV/SALE/MBR/ANLY/EMPL/SUPL）
  - 电商项目（18个职能）：强制按域分组，需记录关键取舍说明域的演化和依赖关系（写入_change_log或评审记录）
- **输出**：`spec/spec_artifacts_registry.md` 的 `## Story Namespace（SN）注册表` 段落（包含每个域的职责、边界、依赖、核心/支撑/通用分类）

**SN护栏**：
- SN 是业务域分类桶，不是项目大桶
- 每个 SN 必须写清覆盖范围 + 排除范围，并登记到 SN 注册表（`spec/spec_artifacts_registry.md`）
- 允许单故事 SN；新增故事若不匹配现有 SN 必须新增 SN（禁止复用大桶）
- 禁止使用“等/全功能/相关”等模糊表述作为范围描述
- 若混杂多角色/多流程/多业务域，必须拆分 SN
- 仅适用于业务域 SN；NFR 的 SN=约束类型不受此护栏约束

**应用集成识别**（条件触发）：
- **自动溯源检测**：解析US/Feature/AC中的UI/API/Job关键词和合规条款，判定是否存在用户入口
- **结果登记**：在需求主文档顶部记录 `入口检测结果: 有|无|待确认`，包含owner、compliance_reference、last_review
- **后续处理**：
  - 有入口 → 创建导航Feature/US，描述入口流程、用户身份、溯源要求
  - 无入口 → 明确声明无对外交互，提醒设计维持entry_points: []
  - 待确认 → 列出待确认问题、SLA，在阻塞待办中创建条目

**执行要点**：
- DDD战略设计优先：在细化需求前完成DDD分析，确保后续分类基于清晰的业务域边界
- 遵循artifact类型的质量标准：每个artifact都要通过对应的质量门禁检查
- 支持Story-Feature两层组织：根据复杂度灵活选择，Feature是AI处理的最大粒度，必须保持追溯链完整
- 用户故事严格遵循INVEST六维评价标准：100%通过6个核心维度 + L3增强维度（风险可管理、完整性保证）
- 完整的验收标准体系：BDD/Gherkin或Given-When-Then，覆盖正常/异常/边界
- 非功能需求完整分类和影响矩阵：性能、安全、合规、可用性四大分类，跨模块影响清晰
- 完整的追溯链和合规追踪：通过source_*字段实现需求-验收-测试三维对应，所有决策背景可验证

**质量标准**：
- 分类清晰：DDD域边界明确，Feature分工清楚，artifact类型不混淆
- INVEST完整：6维+2增强维度100%通过评价，任何维度❌即拒绝
- 追溯完整：纵向无断裂、横向无遗漏、source_*字段全映射，支持企业级溯源验证
- 治理就绪：所有artifact都有owner和version标记，变更历史完整记录

**📋 Artifacts生产次序**

**⭐ L3标准生产次序**（严格串行，必须按此顺序）：

```
1. US (User Stories) → 2. AC (Acceptance Criteria) → 3. NFR (Non-Functional Requirements)
```

**次序强制原因**：
1. **US必须优先生产**
   - 理由：US是需求核心，AC和NFR都依赖US的业务上下文
   - 完成标准：所有US的Front Matter + As-Want-So + INVEST六维评价完整
   - 追溯准备：US.id字段将被AC.source_us引用，必须先存在

2. **AC次要生产**（依赖US）
   - 理由：AC.source_us字段必须引用已存在的US.id
   - 依赖检查：确认所有US已生产完毕，id字段正确
   - 完成标准：每个AC都有正确的source_us追溯，Gherkin语法完整

3. **NFR最后生产**
   - 理由：NFR相对独立，但也关联US的业务场景
   - 完成标准：USA/PERF/REL/SEC/COMP 五类约束覆盖完整（企业级治理口径）

</categorization-granularity>
<interconnection-complexity>
**关联策略**：**三维立体追溯体系**（L3核心特征），支持端到端追溯和变更影响分析，企业级合规就绪

**🔗 L3三维立体追溯体系**：

**第一维度：纵向追溯链** - 业务目标→Feature→Story(US)→验收标准(AC)→测试用例(TC)→验收记录
- 每个Story对应1-N个AC，每个AC对应1-N个TC，纵向链条0断裂

**第二维度：横向关联网络** - Story间/Feature间依赖关系明确记录，依赖图无循环
- NFR跨越：非功能需求对多个Story的影响范围清晰（如US-AUTH-001→US-PROFILE-002）

**第三维度：追溯视图** - 两条平行追溯链(通过source_*字段)
- **验收线**: `US → AC`（AC.source_us 指向 US）
- **价值主线**: `US → VS`（VS.source_us 指向 US；下游阶段消费 VS/US 作为输入）
- 实现方式：通过各 artifact 的 `source_*` 字段建立追溯链（例如 `source_us`）；REQUIREMENTS 不预设下游字段

**执行要点**：
- AC必须有source_us字段指向现存US，AC的sn与source_us的SN一致
- 所有artifact都有owner和version标记，支持第三方溯源验证
- 📖 **追溯链方向约定**: 使用派生方向表述（Parent→Child），验收线 US→AC，价值主线 US→VS（下游阶段在需要时声明其依赖与追溯口径），详见 `SPEC_ACA_CORE_PRINCIPLES.md` I4-DependencyChainIntegrity
</interconnection-complexity>
<artifact-completeness>
> 🔗 **权威定义**: 完整Artifact定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6

**User Story重点检查**:
- Front Matter必须：id（US-<SN>-NNN）+ sn（业务域标识）+ owner + version
- As-Want-So三段完整：As a + I want + So that
- **原子性**：一个US只对应一个可验收成果（允许必要步骤，但不得形成第二成果）；出现多角色/多价值/多验收边界即需拆分为多个US
- **示例参考**：`AGENTIC_SPEC_FORGE/spec_stage_skill/requirements/user-story-granularity/SKILL.md`（交付视角）
- 完整INVEST六维评价：全部维度100%通过，任何维度❌即拒绝

**Acceptance Criteria重点检查**:
- Front Matter必须：id（AC-<SN>-NNN）+ sn（与US一致）+ source_us（指向US）+ owner + version
- Given-When-Then三段必须完整、具体、可判定
- 覆盖正常/异常/边界三种场景

**NFR命名与分类**:
- Front Matter必须：id（NFR-<SN>-NNN）+ sn（约束类型标识）+ owner + version
- **SN语义特殊**: NFR的SN表示**约束类型**（如PERF/SEC/USA），而非业务域（如AUTH/PAY）
- **约束类型定义**: 详见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3.3

**NFR重点检查**:
- 分类完整：性能、安全、可用性、可靠性、合规性五个完整维度
- 量化明确：给出具体的指标或标准
- 影响矩阵：标识对哪些Story有影响

**⭐ L3严格INVEST六维+2增强维度评价标准**（强制100%通过）：

**核心6个维度（MUST PASS 100%）**：

1. **Independent（独立性）** ✅✅ 严格要求
   - Story完全独立，≤1个依赖关系（强依赖2+个必拆分）
   - 可单独开发、测试、交付，不阻塞其他Story
   - 依赖关系图中无循环依赖

2. **Negotiable（可协商性）** ✅✅ 严格要求
   - As-Want-So清晰但不过度规定细节
   - 细节可在开发前与团队协商调整
   - 不包含技术实现方式强制约束

3. **Valuable（有价值）** ✅✅ 必检
   - "So that"明确表达直接的业务价值或用户价值
   - 能用一句话清晰说明，价值可被度量或验证
   - 不接受技术价值或间接价值

4. **Estimable（可估算）** ✅✅ 严格要求
   - 团队能准确估算工作量（相对估算）
   - 无重大技术不确定性（risk≤低风险）
   - 复杂度评分明确（S/M/L规模标识）

5. **Small（足够小）** ✅✅ 严格要求
   - 可在1个Sprint（1-2周）内完成
   - As-Want-So简洁，避免需求堆砌
   - 规模不超过L（L规模需考虑拆分）

6. **Testable（可测试）** ✅✅ 必检
   - AC清晰、完整、可验证该Story的全部功能和价值
   - 每个AC使用Given-When-Then格式
   - 覆盖正常流程、异常处理、边界条件

**L3增强维度（ENHANCED）**：

7. **Risk Manageable（风险可管理）** ✅ L3增强
   - 已识别该Story的技术风险和业务风险
   - 风险等级评估：低✅ | 中⚠️需Spike | 高❌需重设计

8. **Completeness Assured（完整性保证）** ✅ L3增强
   - Story业务完整性验证：覆盖该功能的完整价值链
   - 边界条件检查：考虑所有关键路径和异常情况
   - 与其他Story协调：形成完整业务闭环

**L3评价规则**（强制执行）：
- **MUST PASS**: 所有6个维度100%通过 = 批准进行
- **ENHANCED**: Risk Manageable + Completeness Assured至少✅
- **总体判断**: 任何维度❌ = 拒绝返回修改

**业务语言推荐要求 + INVEST严格评价**：
- 每个需求描述建议用业务语言表达，并附带追溯ID
- 每个Story建议通过严格INVEST六维评价（100%通过标准）
- 技术实现方式严禁出现在需求文档中
- 追溯评审/合规人员可读性和追溯性是第一质量标准
- L3严格控制中，需求质量和追溯完整性直接影响治理就绪性
</artifact-completeness>
<formalization-level>
**形式化策略**：专业规范化格式，集成INVEST评价流程，支持严格质量控制的项目管理，确保企业级合规就绪

**L3需求精研规范化流程**（4步强制执行）：
1. **业务需求理解** - 愿景对齐、KPI体系、战略目标明确，建立业务-功能-技术三层对齐
2. **INVEST用户故事评价** - 100%通过6维+2增强维度评价，任何维度❌即拒绝返回修改
3. **验收标准完整定义** - 每个Story对应1-N个AC，每个AC使用Given-When-Then格式，覆盖正常/异常/边界
4. **质量门禁验证** - 需求追溯完整性检查、INVEST评价完整性核验、专业实践规范化确认

**执行要点**：
- C3-LEAD模式协作具体机制："我要控制" = 用户主导设定标准 + AI精确执行 + 用户审批验证
  - 用户定义：项目的INVEST评价标准、追溯关系标准、质量控制标准
  - AI执行：严格按标准生产需求文档、追溯注册表、变更日志
  - 用户验证：多维度审批（功能完整性、追溯完整性、规范化程度）
- 元数据规范（强制）：所有artifact必须包含Front Matter（id, sn, source_us/related_ac）
- 溯源就绪：所有决策背景、依赖关系、变更影响都有文档记录，支持第三方验证

**质量门禁检查清单**（强制执行）：
- □ INVEST评价完整性：100%的Story通过6个核心维度评价 ≥95%通过率（允许最多5%待改进项）
- □ 需求追溯完整性：所有Story都有对应AC（无孤立Story），所有AC都有对应TestCase（无孤立AC）
- □ 追溯链无断裂：纵向完整（业务目标→Feature→Story→AC→TC），横向完整（依赖关系清晰）
- □ 矩阵验收：需求-验收-测试三维对应明确，覆盖完整性可验证
- □ 元数据完整：所有artifact的追溯ID都有标记，_artifacts_registry.md覆盖率100%
- □ 变更记录：所有需求变更在_change_log.md中有背景、影响范围记录

**规范化模板与标准格式**：
- 业务需求文档：项目愿景、SMART目标、KPI体系、成功标准、非功能需求
- 用户故事模板：Front Matter + As-Want-So + INVEST六维评价 + 依赖关系 + 相关AC清单
- 验收标准模板：Front Matter + Given-When-Then场景 + 正常/异常/边界覆盖 + 源Story追溯
- 非功能需求：分类（性能、安全、合规、可用性）+ 量化标准 + 跨模块影响矩阵 + 验收方式

**与DESIGN阶段的交付规范**：
- 完整交付清单：user_stories.md + acceptance_criteria.md + nfr.md + _artifacts_registry.md + _change_log.md + Traceability Review Checklist（脚本/临时报表）
- 交付质量验收：DESIGN阶段应验证INVEST通过率≥95%、追溯链完整性=100%、元数据完整性=100%
- 交付格式说明：在需求根目录添加README.md，说明需求结构、artifact分类、追溯关系、变更历史

**⭐ Artifact ID分配**: 保持现有artifact ID不变(确保引用完整性)，仅对新增artifact扫描宿主文件同PREFIX+SN，取max序号+1分配新ID

**结构准确性检查**：是否采用L3标准的专业需求分类体系？是否包含业务需求、用户故事、用例文档、验收标准、非功能需求五个核心类别？是否集成完整INVEST评价体系？是否所有决策都有追溯记录？是否所有需求变更都有影响分析？
</formalization-level>
</craft-requirements-req1-l3>

<craft-requirements-req2-l3>
**需求精研_要求2_需求格式** L3需求精研：

<requirement-structure>
**组织策略**：用户故事为核心的传统需求结构体系，Story始终是工作基本单位，Feature作为复杂度管理的组织工具（AI Coding最大粒度），集成完整INVEST评价，按项目复杂度选择层次：简单项目Story平铺组织，中大型项目Story+Feature组织，支持传统项目管理和需求追溯
**执行要点**：
- 用户故事模板：As a [用户角色], I want [功能需求], So that [业务价值]
- 完整Gherkin格式选项：可选择Feature-Scenario-Given-When-Then完整结构，或根据需求复杂度降级使用
- 完整INVEST评价：每个用户故事建议通过Independent(独立性)、Negotiable(可协商)、Valuable(价值性)、Estimable(可估算)、Small(小颗粒)、Testable(可测试)六维评价
- 业务需求→功能需求对齐，项目目标可追溯，支持决策跟踪
**方法论基础**：用户故事映射(Story-Feature两层组织)、场景化需求描述(完整场景覆盖+异常流程)、业务领域边界界定、需求追溯验证(完整INVEST评价)、完整项目追溯链管理
**质量标准**：用户故事100%通过INVEST评价，结构清晰完整，支持专业项目实践
</requirement-structure>
<format-standards>
**格式策略**：完整Gherkin语法规范+用户故事模板，支持灵活选择，集成元数据和版本控制

## ⚠️ L3 User Story 强制要素

**每个US必须包含以下要素（全部必填，L/XL规模拆分建议必填）：**

| # | 要素 | INVEST | L3完整要求（比L2更深） | 示例 |
|---|------|--------|----------------------|------|
| 1 | **Front Matter** | - | `id` + `sn` + `related_ac` | `id: US-AUTH-001`, `sn: AUTH` |
| 2 | **业务背景** | N | 背景 + 【替代方案分析】 + 【决策记录】 | "系统需要...【替代方案】: 1.手机号 2.社交【决策】: 选择邮箱..." |
| 3 | **As-Want-So** | V | 价值链路描述 + 【成功指标】 | As a...So that...【成功指标】: 登录成功率≥95% |
| 4 | **验收标准** | T | 完整GWT：正常+异常+**边界**场景 | 正常GWT + 异常GWT + 边界GWT |
| 5 | **规模** | E | S/M/L + **复杂度分解** + **风险识别** | `规模: M`，`复杂度分解: 前端/后端/安全`，`风险: ...` |
| 6 | **依赖** | I | **依赖矩阵**（表格） + **影响分析** | 依赖项+类型+影响的表格 |
| 7 | **拆分建议** | S | L/XL规模**必填**：拆分依据 + 子任务清单 | "若需拆分: 1.基础登录 2.登录安全 3.会话管理" |

## ⚠️ L3 Acceptance Criteria 强制要素

| # | 要素 | 格式要求 | 示例 |
|---|------|----------|------|
| 1 | **Front Matter** | `id` + `sn` + `source_us` | `id: AC-AUTH-001`, `sn: AUTH`, `source_us: US-AUTH-001` |
| 2 | **Given-When-Then** | 完整GWT，正常+异常+边界，具体可判定 | Given...When...Then...And... |

---

**执行要点**：
- 提供传统BDD/Gherkin完整语法模板：Feature-Background-Scenario-ScenarioOutline-Examples全语法支持
- Story中心的Gherkin集成：Story作为工作基本单位，每个Story对应具体Scenario，Feature作为相关Story的分组容器
- 传统Gherkin层次结构：
  • Feature: 功能域描述（可选，仅在复杂项目中使用）
  • Background: 公共前置条件（可选）
  • Scenario: 对应User Story的具体场景（必需）
  • Scenario Outline + Examples: 参数化测试（高级特性）
- 灵活选择机制：根据项目复杂度可选简化Given-When-Then格式或完整Gherkin语法

**📌 SN (Story Namespace) DDD战略设计**：

> **🔗 权威定义**: SN 语义维度详见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3.1

**🎯 DDD战略设计**（2-4小时）

**方法**：识别核心域/支撑域/通用域 → 定义Bounded Context → 更新 `spec/spec_artifacts_registry.md` 的 SN 注册表段落

**案例**：
- 便利店（6域）：INV, SALE, MBR, ANLY, EMPL, SUPL（商品、销售、会员、分析、员工、供应商）
- 电商（18域 - 大型）：
  - **Core**: RECOMMEND, SEARCH, PRICE, FRAUD
  - **Supporting**: USER, PROD, ORDER, PAY, CART, SHIP, REVIEW, SERVICE
  - **Generic**: NOTIFY, AUDIT, FILE, CACHE

**判定规则**：
- **MAIN条件**: 仅1个业务主题，无法列举多个独立职能
- **分域条件**: 可列举2个以上独立职能，每个职能可独立成模块

**L3强制要求**：
- 所有项目必须使用分域，严禁使用MAIN（企业级治理要求）
- 便利店项目（6个职能）：严格按DDD分域，核心/支撑/通用分类
- 电商项目（18个职能）：严格按DDD分域，核心/支撑/通用分类，需记录关键取舍（写入_change_log或评审记录）

**输出**：`spec/spec_artifacts_registry.md` 的 `## Story Namespace（SN）注册表` 段落
- 每个域的职责/边界/依赖
- Bounded Context 定义
- 核心域/支撑域/通用域分类（L3 DDD）
- 域演化需在 SD 的 `### Key Decisions / Trade-offs` 记录关键决策与取舍

**原则**：DDD方法 + 严格域治理 | 每个域能一句话解释清楚

---

**Front Matter（必填）**：
**US必填Front Matter字段**: id, sn

> 💡 **US Front Matter详细格式和字段说明**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_REQUIREMENTS.md § 2.1`

**User Story 完整结构（INVEST六维度+L3完整深度）**：

> **核心原则**: L3必须覆盖INVEST六维度+2增强维度，每个维度达到完整深度
> **参考**: INVEST框架详见 `../_docs_authoring_guides/CRAFT_STAGE_1_REQUIREMENTS_PRINCIPLES.md` 维度6

```markdown
### US-AUTH-001: 用户邮箱登录功能

---
id: US-AUTH-001
sn: AUTH
related_ac: [AC-AUTH-001, AC-AUTH-002, AC-AUTH-003]
---

**业务背景**：                                    ← N (Negotiable) - L3完整背景+替代方案+决策记录
系统需要用户身份识别机制来保护个人数据和提供个性化体验。
邮箱登录是最通用的方式，用户无需记忆额外的用户名。
【替代方案分析】：
- 手机号登录：适合国内用户，需SMS服务成本
- 社交账号登录：降低注册门槛，但依赖第三方
- 生物识别：安全性高，但设备兼容性受限
【决策记录】：选择邮箱登录作为MVP，因为成本低、用户熟悉度高

**As a** 系统用户
**I want** 使用邮箱和密码登录系统
**So that** 我可以安全访问个人专属功能，            ← V (Valuable) - L3价值链路+成功指标
         保护我的账户数据不被未授权访问，
         并获得个性化的使用体验
【成功指标】：登录成功率≥95%，平均登录时间<3秒

**验收标准**：                                    ← T (Testable) - L3 GWT+边界+异常场景
- **正常场景**:
  - Given 用户已注册且在登录页面
  - When 输入正确的邮箱和密码并点击登录
  - Then 跳转到用户主页并显示欢迎信息和最后登录时间
- **异常场景**:
  - Given 用户输入错误密码
  - When 尝试登录
  - Then 显示"邮箱或密码错误"提示（不暴露具体错误原因）
  - And 记录失败尝试次数
- **边界场景**:
  - Given 用户连续输入错误密码5次
  - When 再次尝试登录
  - Then 账户锁定15分钟并发送安全提醒邮件

**规模**: M                                       ← E (Estimable) - L3复杂度分解+风险识别
**复杂度分解**:
- 前端：登录表单、错误提示、跳转逻辑
- 后端：密码校验、会话管理、安全审计
- 安全：防暴力破解、敏感信息脱敏
**风险识别**: 会话劫持风险(低)，需实现HTTPS和安全Cookie

**依赖**: US-AUTH-000 (用户注册)                   ← I (Independent) - L3依赖矩阵+影响分析
**依赖矩阵**:
| 依赖项 | 类型 | 影响 |
|-------|------|------|
| US-AUTH-000 | 强依赖 | 必须先有注册用户 |
| NFR-SEC-001 | 约束 | 密码存储规范 |
**影响分析**: 若注册功能延迟，登录功能可用Mock数据先行开发

**拆分建议**:                                     ← S (Small) - L3拆分依据+子任务清单
当前规模M可接受。若需拆分，建议：
1. US-AUTH-001-A: 基础登录（邮箱+密码验证）
2. US-AUTH-001-B: 登录安全（失败锁定+审计）
3. US-AUTH-001-C: 会话管理（记住我+多设备）
```

**⚠️ L3完整度原则**：宁可多写让用户删，不要太简让用户猜

**AC Front Matter（必填）**：
**AC必填Front Matter字段**: id, sn, source_us

> 💡 **AC Front Matter详细格式和字段说明**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_REQUIREMENTS.md § 2.2`

**Acceptance Criteria 内容结构**：
```markdown
## AC-AUTH-001 登录功能验收标准

**Given** 用户在登录页面且具有有效账户
**When** 用户输入正确的邮箱和密码并点击登录
**Then** 系统应该验证凭据并跳转到用户主页面
```

---

**⭐ L3严格INVEST评估体系** (全六维度+2增强维度，100%强制通过):

> **核心原则**: L3必须覆盖INVEST**全部六维度+2增强维度**，每个维度达到完整深度
> **参考**: INVEST框架详见 `../_docs_authoring_guides/CRAFT_STAGE_1_REQUIREMENTS_PRINCIPLES.md` 维度6

| INVEST | 维度 | L3完整要求 | 检查项 |
|--------|------|-----------|--------|
| **I** | Independent | 依赖矩阵+影响分析 | □ 有依赖矩阵表格，含类型和影响分析 |
| **N** | Negotiable | 完整背景+替代方案+决策记录 | □ 业务背景包含替代方案和决策理由 |
| **V** | Valuable | 价值链路+成功指标 | □ So that描述价值链路，有量化指标 |
| **E** | Estimable | 复杂度分解+风险识别 | □ S/M/L + 复杂度分解 + 风险识别 |
| **S** | Small | 拆分依据+子任务清单 | □ L/XL规模有拆分建议和子任务清单 |
| **T** | Testable | GWT+边界+异常场景 | □ 正常+异常+边界三类场景的完整GWT |

**L3增强维度**：

| 增强 | 维度 | L3要求 | 检查项 |
|------|------|--------|--------|
| **R** | Risk Manageable | 风险识别+缓解措施 | □ 技术/业务风险已识别并有缓解计划 |
| **C** | Completeness | 价值链完整性 | □ 业务闭环验证，边界条件覆盖 |

**L3深度特征**（对比L2）：
- **I**: L2只有依赖清单+原因 → L3要有**依赖矩阵表格+影响分析**
- **N**: L2有协商空间 → L3要有**替代方案分析+决策记录**
- **V**: L2价值场景化 → L3要有**价值链路+量化成功指标**
- **E**: L2复杂度说明 → L3要有**复杂度分解+风险识别**
- **S**: L2拆分建议 → L3要有**拆分依据+子任务清单**
- **T**: L2正常+异常GWT → L3要有**正常+异常+边界三类场景**

**⚠️ L3不可降级为L2**：
- ❌ 错误：L3只写依赖清单，不做依赖矩阵和影响分析
- ✅ 正确：L3八维度（6+2）全部完整深度覆盖

**L3评价规则** (强制执行)：
- **MUST PASS**: 6个核心维度100%完整覆盖
- **ENHANCED**: 2个增强维度(R+C)至少✅通过
- **总体判断**: 任何维度不达标 = 拒绝返回修改

---

**质量标准**：格式选择灵活，Gherkin规范严格，支持专业项目管理和可追溯性，**100%完整INVEST评价通过是L3的强制要求**
</format-standards>
<expression-quality>
**质量策略**：采用传统BDD严格规范，通过source_*字段实现追溯链，格式服务于传统质量控制需求
**执行要点**：根据需求复杂度选择Gherkin完整语法或Given-When-Then简化格式，但始终保持Story中心地位和source_*追溯关系
**质量标准**：表达方式遵循传统软件工程规范，source_*追溯链完整，支持传统项目管理和质量控制
</expression-quality>
</craft-requirements-req2-l3>

<craft-requirements-req3-l3>
**需求精研_要求3_验收标准** L3需求精研：

<validation-approach>
**验证策略**：完整项目追溯验收标准，验证矩阵全覆盖，Gherkin直转自动化测试
**执行要点**：验收标准专业化管理，按验收类型组织，支持专业导航和完整追溯验证
</validation-approach>
<acceptance-criteria>
**标准策略**：完整Gherkin验收场景（Feature-Scenario-GWT）或简化GWT，按需求复杂度灵活选择
**执行要点**：覆盖正常/异常/边界三种场景，直接指导自动化测试脚本生成
</acceptance-criteria>
<testing-alignment>
**对齐策略**：Gherkin格式直转自动化测试，需求-验收-测试三维追溯(通过source_*字段)完整映射
</testing-alignment>
</craft-requirements-req3-l3>

<craft-requirements-req4-l3>
**需求精研_要求4_质量与协作** L3需求精研：

<quality-assurance>
**L3质量保证机制**：

**完整性策略**：业务战略对齐+功能体系完整+血缘追溯支持第三方验证
**执行要点**：
- 业务层完整性：战略目标对齐、功能需求体系完整、KPI监控全覆盖
- 非功能评估：USA/PERF/REL/SEC/COMP 达到严格标准，支持合规审查
- 血缘追溯体系：全链路可验证，决策来龙去脉可核验，支持第三方验证

**应用集成需求识别**（⭐ 有用户交互界面的项目）：
- **适用判断**：项目有用户交互界面（Web/移动/桌面/CLI）
- **建议**：创建导航/可用性User Story（如US-NAV-001），建立完整的需求追溯链

**一致性检查标准**：
- 专业术语统一：业务概念、流程标准在项目文档中保持一致
- 逻辑一致性：业务目标→用户故事→验收标准逻辑链条清晰
- 追溯一致性：US-XXX→AC-XXX完整追溯链(通过source_*字段)，格式规范统一

**artifact_id 登记指导（registry 更新）**:
- 更新 `spec/spec_artifacts_registry.md`（格式权威：`agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 + 2.4 + 2.6）
- 条目格式：`- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- US-AUTH-001: requirements/user_stories_auth.md, 用户邮箱登录`）
- 同步更新 REQUIREMENTS 的 `{max}`（`US={max}, AC={max}, NFR={max}`）与“最后更新”
- 追溯字段（`sn` / `source_*` / `related_*`）在 artifact Front Matter 中维护
- 确保与 `spec/requirements/` 目录内容一致，0遗漏
</quality-assurance>

<drafting-refining>
**L3起草-精炼协作指导**：

**模式判断**：`spec/requirements/`目录为空→生产模式 | 目录有内容→推敲模式

**生产模式（0→1）**：
> ⚠️ **丰富度原则**：宁可多写让用户删，不要太简让用户猜

1. **DDD战略设计**：识别业务域→明确边界→更新 `spec/spec_artifacts_registry.md` 的 `## Story Namespace（SN）注册表`（L3强制分域，严禁MAIN单域）
2. 搭建完整功能需求体系（含溯源元数据）+ 定义质量管理体系 + 建立血缘追溯验证机制

**推敲模式（1→N）**：
> ⚠️ 核心原则：推敲≠重写，而是渐进改进

- **DRY原则**：添加前先搜索spec/spec_artifacts_registry.md，找到类似→扩展现有，确认无→才新建
- **SN-ID不可变**：已有artifact的ID绝不能改，可修改内容/补充字段/调整格式
- **渐进式迭代**：优先小步改进，大动作需用户确认，企业级变更需记录决策原因

**C3-LEAD协作模式**：用户设定追溯标准→严格执行→用户验证成果
</drafting-refining>
<stage-verbatim-directive>
**【需求阶段L3 MD文件的质量控制】**

- **适用范围**: 仅对spec/目录下非_前缀的MD文件生效（排除_开头的目录和文件）
- **长度控制**: 600-800行限制，严格分层次控制
- **补丁保护**: 修改后验证严格完整性要求，专业一致性保护
- **质量预防**: 严格信息密度控制，规范化结构管理，术语专业化
- **阶段特异**: 业务价值完整性，需求覆盖度充分

**自检清单**:
  - □ 内容组织是否专业完整？
  - □ 文档结构是否支持第三方追溯？
  - □ 业务需求理解是否充分？
  - □ 验收标准是否可测试？

- **修正触发**: 发现问题立即停止，然后让Human-in-the-loop，建议审查、整理和修复
- **结束前**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段新增 Artifact ID + 同步 `{max}` + 更新时间）
</stage-verbatim-directive>

</craft-requirements-req4-l3>
