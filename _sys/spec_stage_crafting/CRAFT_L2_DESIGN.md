# CRAFT_L2_DESIGN 精工设计指导文档

> 🎯 **系统执行指令**: 架构设计分析场景→DESIGN阶段关联复杂度精工设计激发，架构导向分类
> 📊 **核心聚焦**: 设计架构关联复杂度控制 - 架构导向分类→系统理解标准架构→实现质量提升
> 📁 **级别特征**: L2-BALANCED (7±3核心文件，架构导向分类，标准流程偏好，团队协作，适用于任意规模团队)
> 🔧 **协作模式**: C2-PARTICIPATE模式("我们一起商量") - 系统提供分类建议→用户参与讨论→共同确定方案
> **🤝 协作操作**: AI提供2-3个技术方案→用户表达技术偏好→共同评估最优方案，适度协作深度
> ⚡ **体系定位**: 创意激发者，支撑脚手架生产+后期推敲，验收标准由spec_stage_constraints定义
> 🏗️ **文档架构**: MD+XML混合设计，核心指导内容全部封装在XML标记内，实现系统精确提取和Level间无缝切换

## 🌐 行业标准对照

> **💡 核心概念**:
> - **value_path (价值路径四向度)** 是 **Value Stream Mapping（价值流图）**在软件开发中的具体实现，聚焦从用户交互到价值交付的完整流程
> - 四向度设计确保 **End-to-End Traceability（端到端追溯性）**: 需求(US)→设计(VS)→验收(GOAL/SC)完整链路
> - 天然映射 **Test Pyramid（测试金字塔）**: D3业务逻辑70%（单元测试基座），D2/D4数据流转20%（集成测试中层），D1用户交互10%（E2E测试顶端）
>
> 🔗 **详细定义**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7/1.7.1/1.7.2

## 🔗 命名规范权威引用

> - 核心概念定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` (PREFIX, SN, Front Matter, 追溯链字段)
> - L2 级别执行要求见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` (必填 artifacts, 严格模式, 验收标准)

## 🔗 AICodingAgent规范权威引用

> - **ACA宪法**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` - 不变量与契约定义 (I1-I4, C1-C3, PDCA)
> - **L2宪章**: `../agentic_spec/SPEC_ACA_L2_CHARTER.md` - L2质量标准 (6-10检查点, 通过率≥95%, 双层追溯)

## 🎯 XML标记体系说明

### 第一级标记 (craft-design-req[1-4]-l2)
**目的**: 包含L2级别DESIGN阶段的**完整指导内容**，作为系统提取和Level切换的**整体单位**

### 第二级标记 (完整说明)

#### 6个标准维度子标签 (所有阶段通用 - 要求1):
1. `<document-organization>` - **文档组织架构策略**: 该级别需要多少文档、如何配置文档结构、基本协作约束、目录结构展示
2. `<directory-hierarchy>` - **目录层级组织**: 文件夹结构、层级深度控制、文件布局规范、导航方式设计  
3. `<categorization-granularity>` - **分类粒度策略**: 如何分类设计内容、分类细度控制、组织逻辑设计
4. `<interconnection-complexity>` - **关联复杂度管理** [DESIGN主攻]: 文档间引用关系、依赖复杂度、交叉引用策略
5. `<artifact-completeness>` - **内容深度策略**: 每个文档写多少内容、详细程度把握、充实度标准定义
6. `<formalization-level>` - **形式化程度**: 模板规范度、结构严格性、AI执行技巧、认知要点集成

#### DESIGN阶段专项子标签:
**要求2_架构表达** (3个子标签):
- `<architecture-structure>` - **架构结构组织方式**: 系统分层设计、模块划分方法、组件关系定义
- `<component-definition>` - **组件定义和边界划分**: 组件职责定义、边界清晰化、接口规约
- `<interface-design>` - **接口设计和契约规范**: API设计、数据契约、通信协议定义

**要求3_技术决策** (3个子标签):
- `<decision-framework>` - **决策框架和评估方法**: 技术选型原则、评估标准、决策流程
- `<alternative-evaluation>` - **备选方案分析对比**: 方案对比分析、优缺点评估、选择依据
- `<constraint-management>` - **约束管理和权衡取舍**: 技术约束识别、权衡决策、妥协管理

**要求4_质量与协作** (3个子标签):
- `<quality-assurance>` - **质量保证和检查机制**: 设计审查、质量门禁、验收标准、设计连贯性保障
- `<drafting-refining>` - **起草精炼指导**: 生产模式（0→1）+ 推敲模式（1→N）
- `<stage-verbatim-directive>` - **逐字传递指令**: 对下一阶段的逐字传递与接口要求

## 🤝 多角色协作约束

> 📋 **团队协作原则**: L2-BALANCED精工设计策略必须平衡PM/BA/Dev/Test各角色需求，确保协作效率
> 🚫 **架构平衡约束**: 避免过度复杂的架构分类，关联控制需适度平衡，支持团队共同理解
> 💼 **业务技术平衡**: 平衡架构清晰度与实现指导，确保架构导向分类服务团队协作
> 🎯 **标准化表达**: 使用团队标准术语和模板化表达方式，确保架构导向分类关系清晰一致

## ⚠️ 重要原则澄清

> 🎯 **标准化设计原则**: L2建立标准化设计流程和模块关联，平衡架构清晰度和实现指导
> 👥 **多角色协作讨论**: 支持PM/架构师/开发者/测试各角色参与设计讨论，通过共识达成方案选择
> 💼 **标准术语统一**: 采用团队标准术语和模板化表达，确保设计文档支持协作交流和质量一致

<craft-design-req1-l2>

**精工设计_要求1_文档体系** L2精工设计：

**🚫 严格禁止的过度技术化内容**：
- **过程式代码**（函数调用、类方法、执行步骤） ← ⚠️ 硬性约束
- 具体技术参数（JWT配置细节、数据库字段类型、端口号、Redis TTL值）
- 框架API调用示例（AuthService.authenticate()、bcrypt.hash()、express.Router()）
- 技术命令和工具（npm命令、bash脚本、SQL语句、Docker命令）

**✅ 允许的技术内容**：
- 技术选型说明（用户认证方案、缓存策略、数据存储方案）
- 架构模式（前后端分离、微服务、分层架构）
- 数据流向描述（用户请求→系统验证→业务处理→结果返回）
- 技术选择理由（从业务角度解释为什么选择某技术栈）
- **声明式规范片段**（接口契约 Schema、数据结构、配置模板；推荐 JSON/YAML/OpenAPI/GraphQL/AsyncAPI 片段；不写 TypeScript/Java） ← ✅ 容许使用
- 业务友好的技术术语（登录状态、数据存储、消息通知、缓存优化）

**⚖️ 平衡原则**：
- 技术术语必须配业务解释
- 设计决策必须说明业务价值
- L2标准流程中，设计文档需支持团队讨论和共识达成
- **技术术语密度 ≤ 20%**（DESIGN阶段约束）

<document-organization>

> **⭐ 权威来源**:
> - Artifact定义、PREFIX清单及标准托管文件: `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6
> - L2级别推荐托管映射: `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` Section 3.2
>
> 以下为L2-DESIGN阶段的标准维度定义和文档组织指引

**📁 Artifact Host File（制品宿主文件）命名约束**: `[placeholder_file]` → `snake_case` 文件名的映射完全遵循 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8；拆分多文件仅允许追加有语义的 `_[scope_token]` 后缀保持族名一致（例如 `_auth`/`_mobile`）；禁止 `_partN`；禁止用 artifact ID 命名宿主文件（如 `VS-*.md` / `SD-*.md` / `DM-*.md` / `UID-*.md` / `CONTRACT-*.md`）

**📋 受众定位约束**（DESIGN阶段质量标准）：
- **主要读者**: 技术主管/架构师/PM（理解业务+技术概念）
- **语言要求**: 80%业务语言 + 20%技术概念
- **可读性标准**: PM能理解"做什么"，技术主管能理解"怎么做的思路"
- **L2团队协作**: PM/架构师/开发者都会参与设计讨论，需要业务价值清晰

🎯 **核心artifact类型特征**（必须遵循）：
L2必须体现"标准协作，模块引用"的本质特征
- **复杂度控制**：标准化文档关联，模块间引用网络，版本关联管理
- **协作特征**：支持C2-PARTICIPATE模式("我们一起商量")，团队协作讨论
- **质量标准**：平衡业务价值与技术实现，标准术语统一，模块关联清晰

📋 **推荐实施方案**（可参考调整）：
**⭐ L2-BALANCED 设计文档组织架构 - 创建design时的核心指导**：

⚠️ **泛化说明**：以下示例中 `[...]` 表示占位符，AI Agent应根据项目特点智能填充具体名称

```
design/                         # 设计文档根目录
├── [system_design_file]       # 序列图设计（交互流程和时序）
├── [data_model_file]             # 数据模型设计（实体关系与约束）
├── [contract_file]               # 接口契约定义（接口边界与Schema；与 SD/DM 一致）
├── [ui_design_file]              # 用户界面设计（条件化必需，组件库+视觉规范+可访问性）
├── [system_design_file]           # 系统架构设计（分层结构与技术栈 + 决策/集成章节）
└── [vertical_slice_file]         # 端到端价值切片（DESIGN收敛入口；最后产出；含 Design Inputs Index）
```

- **🔴 核心artifact类型（强制）**: L2-BALANCED **必须** 包含以下6个核心artifact类型：
  - **VS** (Vertical Slice) - 端到端价值切片
  - **SD** (System Design) - 序列图和交互流程
  - **DM** (Data Model) - 数据模型设计
  - **UID** (User Interface Design) - 用户界面设计（条件化必需：`Visual UI: yes` 时创建）
  - **CONTRACT** (Interface Contract) - 接口契约定义（模块间接口规范）
  - **说明**: 每个类型可包含多个文件，用不同后缀区分（如VS-AUTH-001.md、VS-MAIN-002.md）

⚠️ **封闭性约束**: L2-BALANCED DESIGN **仅支持上述5个artifact类型** (VS/SD/DM/UID/CONTRACT)，
**禁止自定义新的artifact类型**（如COMPONENT/INTERFACE/SERVICE/API等）。
未在 `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` 中定义的artifact类型
无法被框架识别和追溯。

**禁止示例**:
- ❌ COMP-AUTH-001 (组件设计，应该用VS/SD描述)
- ❌ API-AUTH-001 (API设计，应该用CONTRACT)
- ❌ SVC-AUTH-001 (服务设计，应该用SD描述)
- ❌ DES-AUTH-001 (设计，应该用VS/SD/DM等具体类型)

**权威来源**: 完整artifact类型清单见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` Section 3.2

- **✍️ Front Matter 先行**: 每个 MD 文件都以 YAML Front Matter 开头，紧跟 `> 📝 文档状态` 行，再写正文骨架，确保命名规范与追溯链自生成之初就建立

- **🟡 可选扩展（非强制，根据项目需要）**: 只允许 5 个 DESIGN 宿主族群（VS/UID(条件化)/SD/DM/CONTRACT）。若需要补充系统集成、性能、安全等材料，请在对应宿主文件中追加章节（例如 `system_design.md` 中增加 “系统集成” 段），**不要**创建新的 `_file` 占位符。

📁 **核心文档组织维度说明** (L2-BALANCED特征): 以下帮助理解占位符背后的文件组织思考维度，具体文件组织可灵活适配项目需要

**文档组织原则**:
- **artifact类型优先**: 必需的是覆盖5个核心artifact类型（VS/SD/DM/UID/CONTRACT），文件组织形式灵活
- **按阶段分目录**: requirements/design/verification
- **按粒度分层**: 核心文档放根目录，细节文档可放子目录或拆分文件
- **命名规范**: snake_case，语义化文件名
- **关联管理**: 使用相对路径引用，保持文档间关联清晰
- **灵活适配**: 内容少时合并文档，内容多时按语义拆分文件（如`xxx_[scope_token].md`），复杂时建子目录

**Artifact类型1: VS (Vertical Slice)** (必需)
- **对应占位符**: `[vertical_slice_file]`
- **artifact职责**: 从User Story提炼端到端价值切片，明确跨层贯通的业务/技术路径
- **L2特征**: VS 作为 DESIGN 阶段的评审入口与下游消费锚点；在本阶段最后产出，用于收敛输入文档的一致性
- **VS-as-index（必需）**：在 VS 正文加入 `### 设计输入索引（Design Inputs Index）`，列出 SD/DM/(UID)/CONTRACT 的 ID/链接；UID 若 `Visual UI: no` 则标注 `N/A（file skipped）` 并说明依据
- **VS颗粒度护栏（弱模型常见失误防护）**：
  - **VS 的定义**：一个 VS = 一个可交付结果（完成边界清晰）驱动的端到端价值路径（D1-D4），用来对齐团队对
    “做成什么”的共识；不是架构总览、不是模块分解、不是 backlog。
  - **覆盖要求**：每个 US 必须被至少一个 VS 覆盖（VS `source_us` 指向主 US；同一 VS 覆盖多个 US 时，
    以 `related_us` 列出其余 US，并用覆盖表标注 `source_us/related_us`，避免遗漏；仅统计 VS 数量不构成覆盖）。
  - **单一 SN 规则**：一个 VS 仅覆盖单一 SN；上限是覆盖该 SN 的全部 US，但仍需遵守合并上限与边界清晰度。
  - **SN 不跨域**：`VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN（禁止 VS 跨 SN）。
  - **合并/拆分规则**：
    - 默认 `1 US → 1 VS`；当 US 共享同一可交付结果与同一入口形态时，可合并为
      `1 VS 覆盖 2-3 个 US`（更利于团队协作同步）。
    - 若出现多个角色、多个独立结果、多个入口形态（Web/CLI/Job等混在一起），或 D1-D4 变成“泛化清单”，
      则必须拆分 VS。

  **✅ 覆盖统计示例（按US→VS显式映射）**：
  - requirements: US-CORE-001..US-CORE-004
  - VS-CORE-001 (source_us: US-CORE-001; related_us: [US-CORE-002])
  - VS-CORE-002 (source_us: US-CORE-003)
  - VS-CORE-003 (source_us: US-CORE-004)
  - 覆盖表需标注 source_us/related_us，并遵守 L2 合并上限（≤3）

  **❌ 错误示例**：只列 VS 数量、不做 US→VS 映射，或把全部 US 塞进一个 VS
  - **与 SD 对齐**：一个 VS 触达的关键组件/模块应当是“少数且可命名”的；若需要跨越过多模块才能
    讲清楚，通常意味着切片边界过大（先收窄/拆分切片边界→再相应在 SD 中调整模块边界/职责映射）。

**Artifact类型2: SD (System Design)** (必需)
- **对应占位符**: `[system_design_file]`
- **artifact职责**: 记录系统交互序列和时序关系
- **L2特征**: 标准化交互建模，支持PlantUML等工具；交互链路以 `source_us/related_us` 锚定需求，并由 VS 的 Design Inputs Index 汇总引用与对齐

**Artifact类型3: DM (Data Model)** (必需)
- **对应占位符**: `[data_model_file]`
- **artifact职责**: 记录数据结构和实体关系
- **L2特征**: 结构化数据建模，支持ER图和数据字典

**Artifact类型4: UID (User Interface Design)**（条件化）
- **对应占位符**: `[ui_design_file]`
- **artifact职责**: 记录视觉 UI 的界面结构与交互细节，支撑前端实现与可访问性要求
- **条件化创建**: 读取 `Visual UI: yes/no/unclear` 判定（来自 US/AC/设计讨论；最终在 VS 中显式写出）
  - `yes`: 创建UID文件
  - `no`: 跳过UID文件，在VS-as-index中标注 `UID: N/A (file skipped)` 并说明依据
  - `unclear`: 必须 HITL 澄清后才能继续（不允许默认创建）

**架构与决策承载说明（L2）**
- L2 不创建独立的“架构/决策”类 Artifact；系统边界、模块划分、关键决策与 Trade-off 均写入 `SD (System Design)`（`[system_design_file]`）的相应章节。

**Artifact类型5: CONTRACT (Interface Contract)** (必需)
- **对应占位符**: `[contract_file]`
- **artifact职责**: 定义模块间接口契约，明确前后端/服务间的通信规范，支持团队协作和版本管理
- **L2特征**: 标准化接口契约，支持多团队协作和接口版本管理
- **追溯链关键**: CONTRACT可引用VS、DM或SD，建立接口与设计的完整对应关系
- **核心内容**:
  - 接口定义：RESTful API端点、GraphQL Schema、事件契约、RPC接口等
  - 数据格式：请求/响应结构、字段类型、验证规则、数据契约
  - 错误处理：错误码标准、错误消息格式、异常场景处理
  - 版本管理：接口版本控制、向后兼容策略、废弃策略
  - 标准约束：超时设置、重试策略、限流规则、安全要求

## 🔗 内容深度参考

**权威来源**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_DESIGN.md`

**详细要求**: 文档创建时AI会Read该AUTHORITY文件并识别DESIGN阶段需要的artifact（VS (Vertical Slice)、SD (System Design)、DM (Data Model)、UID (User Interface Design, conditional)、CONTRACT (Interface Contract)），获取完整的artifact内容规范。

</document-organization>
<directory-hierarchy>
**策略定位**：模块间引用支持平面或分层组织

⚠️ **核心理解**：L2采用**5种artifact类型维度**（VS/UID(条件化)/SD/DM/CONTRACT）组织，每种类型可包含多个文档。重点是**维度清晰**，而非文档数量固定。

**完整目录结构** (标准推荐):
```
spec/
├── spec_variables.md         # SPEC动态记录：核心变量状态（框架维护）
├── spec_dashboard.md         # SPEC动态记录：进度仪表盘（框架维护）
├── spec_artifacts_registry.md # SPEC动态记录：全局Artifact ID注册（框架维护）
├── requirements/             # 需求阶段产物
└── design/                   # 设计阶段产物（L2模块化结构）
    ├── [vertical_slice_file]     # 项目业务文件：VS类型（团队创建）
    ├── [ui_design_file]          # 项目业务文件：UID类型（条件化，团队创建）
    ├── [system_design_file]   # 项目业务文件：SD类型（团队创建）
    ├── [data_model_file]         # 项目业务文件：DM类型（团队创建）
    └── [contract_file]           # 项目业务文件：CONTRACT类型（团队创建）
```

**SPEC动态记录说明**：
- 这四个 `spec_xxx.md` 文件是**框架自动创建和维护**的元数据文件
- 记录项目执行过程中的变量、进度、变更、ID等信息
- **支持团队协作**：团队成员可查看 spec_dashboard.md 了解项目进度，查询 spec_artifacts_registry.md 防止ID冲突
- 支持跨工作流运行上下文连续性，帮助框架"记住"项目状态

**精工设计指导**：根据引用复杂度选择平面或2层结构，保持关联清晰，平面结构或2层目录体系支持模块间引用的标准化组织

**质量标准**：
- 目录层级适中，组织结构便于团队成员快速定位和协作
- 支持模块间引用的标准化管理
- **L2特点**：框架自动维护项目元数据，支持团队协作和标准流程
</directory-hierarchy>  
<categorization-granularity>**设计架构核心定位**：模块间引用（版本关联） - 用模块间引用网络的标准化组织优化设计文档关联→AI与用户共同讨论优化关联方案→实施质量提升（核心工作做系统），C2-PARTICIPATE模式下AI与用户共同讨论优化关联方案，"我们一起商量" - AI提供模块关联建议，用户积极参与认知讨论优化，双方共同打造最优关联方案

**L2分类粒度策略**：采用模块间引用网络标准化组织设计要素，支持文档间的版本关联和影响追踪，便于团队协作和系统理解，平衡复杂度与可维护性

**需求承接策略**：基于 REQUIREMENTS 阶段的设计响应：先产出 SD/DM/CONTRACT/(UID) 作为设计输入并锚定 US，
再由 VS 汇总为 Design Inputs Index，作为评审入口与下游 VERIFICATION 的消费锚点；
**双层协作追踪格式**："[REQ-ID]/User Story → {DESIGN输入}(source_us/related_us) → [VS-ID]/Vertical Slice（Design Inputs Index）"；
**协作管理**：需求变更→更新输入文档→同步收敛 SD/CONTRACT→最后更新 VS（value_path + 索引）并放行

**⭐ L2核心artifact类型**（5个核心artifact；UID条件化）:
- **[vertical_slice_file]** - VS：端到端纵向切片，value_path四向度
- **[system_design_file]** - SD：系统设计（交互时序 + 架构概览 + 关键取舍）
- **[data_model_file]** - DM：数据模型，数据结构与关系
- **[ui_design_file]** - UID：界面设计（条件化；由VS中的Visual UI: yes/no决定）
- **[contract_file]** - CONTRACT：接口契约，模块间通信规范


> 🔗 **value_path 定义**: `value_path`（价值路径四向度）是结构化端到端价值流的分解框架。详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7
>
> 🔗 **value_path 验证映射**: 详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7.2
>
> 💡 **四维度与质量保障体系的映射关系**:
> - **D1 前端交互** → E2E测试层（用户视角验证）→ 确保交互可用性
> - **D2 数据流转** → 接口测试层（契约验证）→ 确保数据一致性
> - **D3 后端处理** → 单元测试层（逻辑验证）→ 确保业务正确性（占测试70%）
> - **D4 结果反馈** → 集成测试层（端到端验证）→ 确保流程完整性
>
> 这种四维度分解天然对应**Test Pyramid（测试金字塔）**最佳实践：D3业务逻辑占70%（单元测试基座），D2/D4数据流转+结果验证占20%（集成测试中层），D1用户交互占10%（E2E测试顶端）。在L2-DESIGN阶段编写VS时，应考虑每个维度的**可测试性**，为后续VERIFICATION阶段的GOAL/SC与AICTXT Verification Mapping奠定基础。

**L2特异性检查**：是否包含5个核心设计artifacts（VS/SD/DM/CONTRACT + UID条件化）？是否建立了
“需求锚定 + 入口汇总”的追溯与关联（VS.source_us；SD/DM/UID/CONTRACT 使用 source_us/related_us；
VS 在正文索引引用输入文档）？是否体现C2-PARTICIPATE的团队协作与标准化关联？

**策略定位**：用模块间引用网络的标准化组织优化设计文档关联，C2-PARTICIPATE模式下AI与用户共同讨论优化关联方案
**精工设计指导**：模块间引用组织，版本关联管理，支持团队协作？完整影响分析，可追踪可管理？分类管理引用，影响矩阵，变更追踪？
**质量标准**：模块间引用网络清晰可传递，每个设计决策来源可追踪，支持C2-PARTICIPATE模式的用户参与讨论优化</categorization-granularity>
<interconnection-complexity>**策略定位**：采用模块间引用网络标准化组织设计要素，支持文档间的版本关联和影响追踪，便于团队协作和系统理解，平衡复杂度与可维护性

**具体操作指导**：
- **标准化引用格式**: "引用 [SOURCE-STAGE-VERSION]/[文档名] 第X节/组件Y → 影响 [TARGET-STAGE-VERSION]/[目标文档] 第Z节"
- **版本关联管理**: 建立文档版本对应表，追踪跨文档的变更影响
- **标准artifact关联**:
  * [system_design_file] ↔ [data_model_file]: 交互中的数据流转对应实体/关系设计
  * [system_design_file] ↔ [data_model_file]: 架构的存储/一致性策略支撑数据设计
  * [contract_file] ↔ [data_model_file]: 接口字段与数据模型一致（含错误码/约束）
  * [vertical_slice_file] → {Design Inputs Index}: VS 索引列出所有实际产出的输入文档（SD/DM/(UID)/CONTRACT）
- **影响分析标准**: 变更影响 ≤ 2层传播，影响范围明确可控
- **团队协作检查**: 引用关系团队成员可快速理解，协作成本可控

**AI执行检查点**：
1. 是否建立了5个标准artifact类型间的完整关联？
2. 版本关联管理是否标准化？
3. artifact间的依赖是否清晰可控？
4. 团队协作理解成本是否合理？

- 📖 **追溯链方向约定**: 使用派生方向表述（Parent→Child），验收线 US→AC，价值主线 US→VS→GOAL/SC，详见 `SPEC_ACA_CORE_PRINCIPLES.md` I4-DependencyChainIntegrity

**质量标准**：引用关系清晰可追踪，模块间依赖明确定义，支持团队协作理解和版本管理</interconnection-complexity>
<artifact-completeness>**策略定位**：每个模块关联提供标准化的系统内容
**精工设计指导**：标准化内容，系统理解，内容深度适中，支持团队成员系统理解设计关联，重点关注技术调研工作充实度的完整记录。协同建议：每个模块关联提供标准化的系统内容
**质量标准**：团队能共同理解的业务逻辑比文档结构完美更重要，系统理解比格式规范更关键</artifact-completeness>
<formalization-level>**策略定位**：模块间引用采用统一的模板格式
**精工设计指导**：模板化，结构统一，标准化引用模板确保关联内容的结构一致性。协同建议：模块间引用采用统一的模板格式
**质量标准**：模板格式统一规范，便于团队成员理解和使用，格式标准化支持协作效率和版本管理

**⭐ Artifact ID分配**: 保持现有artifact ID不变(确保引用完整性)，仅对新增artifact扫描宿主文件同PREFIX+SN，取max序号+1分配新ID

**精工设计执行技巧**：
1. **系统设计理解** - [system_design_file]整合[vertical_slice_file]的价值路径、[system_design_file]的交互时序、[data_model_file]的数据结构
2. **架构方案评估** - 完整影响分析，可追踪可管理→架构选择权衡与技术决策依据清晰，覆盖多组件影响场景
3. **版本关联考虑** - 分类管理引用，影响矩阵，变更追踪→关联分类系统管理
4. **质量门禁机制** - 核心检查点：模块间引用关联网络清晰→架构设计协作性→版本管理可维护性，协作流程：AI提供核心关联建议→用户参与讨论优化模块关联→双方共同确定最优方案→文档化生产

**协作特征**：C2-PARTICIPATE模式"我们一起商量" = AI提供模块关联建议 + 用户参与认知优化 + 共同决策优化。设计的核心价值：模块化设计、团队认知统一化、系统理解结构化、协作友好

**📋 Artifacts生产次序**（固定顺序；不得自由调整）

**⭐ L2固定次序**：
```
0. 先做 Visual UI 判定（unclear 必须 HITL）
1. SD → 2. DM → 3. CONTRACT → 4. (UID, 条件化) → 5. VS（最后，含 Design Inputs Index）
```

**次序说明**：
1. **固定次序的目的**：先把系统边界与关键交互（SD）落地，再落数据（DM）与接口边界（CONTRACT），最后用 UID（如需）与 VS 收敛成可评审入口。
2. **UID 条件化规则**：只允许在第5步“跳过或创建”；其他步骤不得重排。
3. **VS 必须最后**：VS 作为 DESIGN 阶段入口与下游消费锚点，必须在输入齐备后汇总（Design Inputs Index）。
4. **一致性收敛回合（强制）**：在产出 VS 之前，必须完成 1 次机械一致性检查：
   - SD/DM/CONTRACT/UID（如有）均具 `source_us/related_us`，且指向有效US
   - CONTRACT 的 Schema/错误码与 DM 一致；SD 的交互步骤与 CONTRACT 一致；SD 的系统边界与 CONTRACT 的接口边界一致
   - VS 的 Design Inputs Index 列出所有实际产出的输入文档（UID 缺省时标注 N/A）

---

**L2可选扩展**（如使用）：核心 artifacts（VS/UID(条件化)/SD/DM/CONTRACT）完成后，可在 `[system_design_file]` 或 `[vertical_slice_file]` 中新增章节（如“部署设计”“性能指南”“安全设计”“系统集成”），**不要**额外创建诸如 `deployment_design.md` 之类的新宿主文件

**可选扩展灵活性**：部署/性能/安全/集成设计等根据项目需要选择，在核心artifacts之后

**结构准确性检查**：是否采用 L2 标准的 6 个核心 artifacts（VS/UID(条件化)/SD/DM/CONTRACT）结构？核心宿主是否齐备（[vertical_slice_file]、[ui_design_file]（条件化）、[system_design_file]、[data_model_file]、[system_design_file]、[contract_file]）？
</formalization-level>

**⚡ 执行技巧集成**
**精工设计执行技巧**：
1. **Vertical Slice设计** - 从US提炼端到端价值切片，定义跨层的业务/技术路径，支持多角色理解
2. **序列图设计** - 基于US/AC与交互需求展示系统交互时序，明确数据流转和业务流程
3. **数据模型设计** - 定义核心实体、字段和关系，支撑交互与接口的数据约束，建立DM的独立完整性
4. **系统架构设计** - 整合SD/DM/CONTRACT的系统视图并与VS收敛一致，定义技术栈和组件划分
5. **质量门禁机制** - 核心检查点：6个artifact齐备→追溯链清晰→架构一致性→团队共识确认，协作流程：AI分析需求→提出6个标准设计方案→用户团队讨论优化→双方共同确认→文档化生产

**协作特征**：C2-PARTICIPATE模式"我们一起商量" = AI提供模块关联建议 + 用户参与讨论优化 + 共同决策最优方案

**C2-PARTICIPATE设计阶段协作流程**：
- **3步协作流程**: (1)AI提供2-3个架构方案建议 → (2)用户评估技术偏好和团队约束 → (3)共同讨论形成最优设计方案
- **决策机制**: 意见分歧时优先考虑用户的技术约束和团队能力，AI提供风险提醒和备选方案，追求"足够好"而非完美架构
- **协作控制**: 单个设计决策点适度深入，避免过度设计影响开发效率

**L2标准artifact类型**：
- 🔴 **5个核心artifact类型**（**强制**）: VS、SD、DM、UID、CONTRACT
- 🟡 **可选扩展**（**非强制，根据项目需要**）: 部署设计、性能设计、安全设计、系统集成

**选择依据**：
- ✅ **必须**: 核心6个artifact类型必须覆盖，确保DESIGN阶段的标准完整性
- 🔄 **选择性**: 可选扩展根据项目特点选择
  - 高安全需求 → 添加安全设计
  - 分布式系统 → 添加部署设计 + 系统集成设计
  - 性能敏感场景 → 添加性能设计

L2核心特征对齐：质量控制偏好（标准化流程，平衡质量与效率）、协作风格（"细节值得推敲"，积极参与讨论）、交付节奏（稳定推进，有意义的协作参与感）、适用场景（团队协作，偏好讨论优化的开发节奏），模块间引用核心价值：组件化和契约化设计维度，设计模块化体系，团队认知统一化，协作体验差异明显，L2级模块关联认知复杂度：版本关联和影响追踪体系，适合团队协作的标准化平衡，选择L2的适用场景：偏好团队协作和标准化开发流程的用户的最佳选择
</craft-design-req1-l2>

<craft-design-req2-l2>
🚫 **严格禁止**：任何具体代码实现、编程语言接口/函数签名/类定义、组件实现代码（CONTRACT 仅允许 Schema/表格/示例数据）
✅ **应该产出**：设计理念、组织原则、架构思路、交互模式、职责划分、概念框架
⚠️ **脚手架约束**：严格限制在概念设计层面，为后续推敲提供思路基础

**精工设计_要求2_架构表达** L2精工设计：

<architecture-structure>**架构组织策略**：按功能模块分组设计，建立设计-API-数据映射关系，集成SOLID原则(单一职责、开闭原则、接口隔离)
**执行要点**：
- 功能模块遵循单一职责原则，每个模块专注核心业务能力
- 架构设计支持扩展而无需修改核心逻辑(开闭原则)
- 接口设计遵循KISS原则，保持简单直观便于团队理解
- 模块间依赖最小化，支持独立开发和测试
**方法论基础**：DDD战术设计(聚合根设计)、C4模型(四层架构视图)、SOLID原则体系、架构决策记录（以 `[system_design_file]` 中的章节形式呈现）
**质量标准**：架构清晰符合SOLID原则，团队协作友好，模块职责边界明确</architecture-structure>
<component-definition>🚫 **禁止具体实现**：禁止任何组件代码实现、接口定义、类结构
✅ **正确方向**：提供组件概念框架、设计原则、职责思路

**组件概念框架策略**：遵循SOLID原则的组件职责划分思路，边界清晰化理念，交互原则标准化
**执行要点**：
- 单一职责：每个组件专注一个核心功能领域
- 依赖倒置理念：组件依赖抽象概念而非具体实现
- 交互隔离原则：避免臃肿交互，按客户需求分离交互模式
- KISS原则：组件接口保持简单，避免过度设计

**L2项目类型智能适配**：
- **前端GUI组件概念**：分层化[frontend_component]架构思路 + 状态管理理念
  - **⭐ 逻辑+视觉混合规格**：组件功能逻辑与视觉设计的统一artifact定义，确保重构时完整追溯性（L2标准协作）
  - **逻辑维度**：组件功能、状态管理、事件处理、数据流转的标准化描述，支持团队协作
  - **视觉维度**：布局结构、样式设计、交互效果、视觉状态变化的技术栈无关标准描述
- **前端信息传递**：交互场景指导→VERIFICATION阶段BDD场景支持
- **后端项目组件概念**：分层化[backend_component]架构思路 + 集成设计理念
- **后端信息传递**：测试场景指导→VERIFICATION阶段BDD场景支持

**L2 架构驱动的组件设计**：
- **架构→组件映射**：每个架构层对应1-多个关键组件，支持团队分工协作
- **组件依赖管理**：基于架构设计建立组件关系和依赖，支持团队并行开发
- **接口契约管理**：VS的value_path维度直接指导接口设计
- **版本管理支持**：组件独立演进和影响分析机制
- **团队协作边界**：基于架构划分组件归属和维护责任

**内容要求**：
- 组件描述在SD正文的“架构概览/组件职责/依赖关系”等章节中组织
- 每个组件章节包含: 名称、责任定义、接口概念、依赖关系

**组织方式**：组件作为SD的内容章节，不是独立artifact类型

**质量标准**：组件概念边界清晰、交互原则简洁，在SD中清晰记录，支持团队协作开发和项目类型智能适配</component-definition>
<interface-design>🚫 **禁止具体实现**：禁止任何 API 实现代码与编程语言接口/函数签名（允许以 Schema/表格/示例数据描述契约）
✅ **正确方向**：提供交互原则、概念框架、设计思路

**交互原则策略**：基于SOLID+KISS原则的交互设计和契约理念，支持团队协作和系统演进
**执行要点**：
- 交互设计支持可替换性和扩展性理念
- 保持交互原则简单直观，避免不必要复杂性
- 建立标准化契约格式，便于团队理解和协作
- **入口设计完整性**（防止遗漏）:
  - `WEB_APP`: 主页入口 + 导航入口；如有认证则登录入口
  - `API`: 核心业务端点；健康检查/版本端点建议补充
  - `JOB`: 调度入口；监控/告警入口建议补充
  - `CLI`: 核心命令入口（业务语义）
  - `LIB`: 典型集成点/使用方式（业务语义，不写函数签名）
  - `MIXED`: 覆盖实际存在的入口组合（如 `WEB_APP` + `API`）

- **L2特定 - 入口权威来源**: 入口信息**直接在VS artifact的`entry_points`字段中维护**（唯一权威来源，避免重复）
  - **结构格式**: 使用结构化格式包含 `name/type/category/trigger` 等关键信息
  - **目的**: VS作为设计驱动，entry_points是其核心内容，保持关联清晰

- **基于入口类型的入口记录**：读取 `SPEC_PRJ_ENTRYPOINTS` 标签，在对应 VS 的 `entry_points` 字段中记录入口信息
  - 若确实无入口（极少数场景），在 VS 中显式写入 `entry_points: []` 并注释说明依据
- **入口追溯**: VS的`entry_points`字段直接承载入口信息，与API/CMP保持同步，VS的value_path维度指导入口设计
**质量标准**：[api_interface]交互原则符合设计原则，交互模式简洁易用，支持版本兼容性理念</interface-design>
</craft-design-req2-l2>

<craft-design-req3-l2>
**精工设计_要求3_技术决策** L2精工设计：

<decision-framework>
**L2决策框架策略**：集成SOLID+KISS原则的技术决策框架，支持团队协作评估和标准化流程

**L2-BALANCED的决策特点**：
- **SOLID原则应用**：Single Responsibility、Open/Closed、Liskov Substitution、Interface Segregation、Dependency Inversion
- **标准化流程**：问题陈述 → 方案设计 → 方案评估 → 决策记录 → 影响分析
- **团队协作**：C2-PARTICIPATE模式，需要团队讨论和共识

**执行要点**：
1. **问题陈述**：设计中面临的关键技术选择是什么？为什么需要做决策？
2. **方案设计**：至少列出3个可行方案，每个方案应说明其设计思路
3. **方案评估**：
   - SOLID支持度：各方案对5项SOLID原则的支持程度评分
   - 复杂度评估：理论复杂度、实现难度、维护复杂度
   - 成本效益：开发成本、维护成本、学习成本、扩展性成本
   - 风险识别：技术风险、团队能力风险、时间风险
4. **决策记录**：选定的方案、选择理由、预期效果、可能的折衷
5. **影响分析**：对架构、性能、安全、可维护性的影响

**决策记录章节**：在 `[system_design_file]` 中记录决策背景、备选方案、影响分析，支持后续审查和变更追溯

**质量标准**：技术决策平衡SOLID原则与实用性，团队理解一致，变更影响可控
</decision-framework>
<alternative-evaluation>
**L2方案评估策略**：基于SOLID+KISS原则的备选方案对比分析，平衡技术优势与实施成本

**SOLID原则对比框架**：
```
方案评估维度:
1. Single Responsibility (单一职责) - 各方案是否明确分工？
2. Open/Closed (开闭原则) - 是否便于扩展而不修改现有代码？
3. Liskov Substitution (里氏替换) - 是否支持类型替换？
4. Interface Segregation (接口隔离) - 接口设计是否清晰？
5. Dependency Inversion (依赖倒置) - 是否依赖抽象而非具体实现？
```

**执行要点**：
- **方案空间**：至少对比3-4个可行方案（当前方案+2-3个备选）
- **SOLID对比**：使用SOLID框架对各方案评分（1-5分）
- **复杂度评估**：
  - 理论复杂度：系统组件数、依赖关系数
  - 实现难度：开发工作量、技术调研成本
  - 维护复杂度：代码可读性、变更影响范围
- **成本效益分析**：
  - 短期成本：初始开发投入
  - 长期成本：运维、升级、扩展成本
  - 学习成本：团队学习曲线
  - 协作效率：不同团队成员的协作难度
- **风险评估**：
  - 技术风险：是否有已验证的成熟方案？有无性能隐患？
  - 团队能力风险：团队是否有该技术的专业知识？
  - 项目时间风险：是否有充足时间验证和学习？
  - 社区支持风险：是否有活跃的社区和文档支持？

**对比示例** (e.g., 微服务vs单体):
| 评估项 | 微服务架构 | 单体+模块化 | 单体+中间件 |
|--------|----------|----------|----------|
| SRP支持 | ★★★★★ | ★★★★ | ★★★ |
| OCP支持 | ★★★★★ | ★★★★ | ★★★ |
| 实现难度 | 高 | 中 | 低 |
| 学习成本 | 高 | 中 | 低 |
| 扩展性 | 优 | 良 | 可 |
| 部署复杂度 | 高 | 低 | 低 |

**质量标准**：方案对比全面客观，符合SOLID原则，团队共识性好，可追溯性强
</alternative-evaluation>
<constraint-management>
**L2约束管理策略**：集成SOLID+KISS原则的技术约束管理，平衡设计原则与项目实际约束

**约束类型识别** (L2层次)：
1. **技术约束**
   - 平台约束：选定技术栈是否与现有系统兼容？
   - 性能约束：方案是否满足性能要求（响应时间、吞吐量等）？
   - 安全约束：是否满足安全合规要求？
   - 扩展性约束：是否支持预期的业务增长？

2. **团队约束**
   - 人力资源：是否有充足的团队成员学习新技术？
   - 技能水平：团队现有技能是否覆盖方案所需技术？
   - 组织约束：技术选型是否符合组织的技术政策？

3. **项目约束**
   - 时间约束：方案的学习和实现周期是否符合项目时间表？
   - 成本约束：总体成本是否在预算范围内？
   - 业务约束：是否满足业务方对功能性、可用性的要求？

4. **维护约束**
   - 可维护性：是否能支持长期维护和升级？
   - 可扩展性：是否能支持未来的功能扩展？
   - 运维支持：运维成本是否可控？

**权衡决策策略**：
- **SOLID vs 实用性**：在满足核心SOLID原则的前提下，优先选择实用性强的方案
- **完美性 vs 时间**：在设计完善度与项目进度间找到平衡
- **创新 vs 稳定**：倾向于选择经过验证的、社区支持好的技术方案
- **标准化 vs 定制**：优先使用行业标准方案，避免过度定制

**妥协管理**：
- 明确记录任何对SOLID原则的妥协及其理由
- 建立后续改进的路线图（如"第二期重构计划"）
- 定期评审决策效果，及时调整

**质量标准**：约束管理合理，权衡决策透明，团队理解一致，支持项目持续交付
</constraint-management>
</craft-design-req3-l2>

<craft-design-req4-l2>
**精工设计_要求4_质量与协作** L2精工设计：

<quality-assurance>
**L2质量保证机制**：

**设计连贯性检查**：架构一致性、设计原则统一、逻辑连贯

**具体检查要点**：
1. **核心文档完整性** - L2的标准文档是否齐全？
   - VS (Vertical Slice) + SD (System Design) + DM (Data Model)：基础必需
   - SD (System Design)：L2必需，定义系统边界、模块划分、关键交互与关键决策
   - API Design / Component Design 等按需补充

2. **value_path四维完整性** ← 继续继承自L1
   - [ ] D1-Frontend Interaction: 与SD中的UI边界/入口描述映射是否清晰
   - [ ] D2-Data Flow: 与SD/CONTRACT中的接口边界/数据流映射是否清晰
   - [ ] D3-Backend Processing: 与SD中的模块职责/服务边界映射是否清晰
   - [ ] D4-Result Feedback: 与SD中的结果反馈/异常处理策略映射是否清晰

3. **SD与组件映射**
   - [ ] SD中定义的组件是否都有清晰的职责说明？
   - [ ] 组件间的依赖关系是否符合SOLID原则？
   - [ ] 模块间通信是否有明确的接口契约？

4. **模块关联清晰度**
   - [ ] 文档间关联是否遵循设计原则（SOLID、DDD等）？
   - [ ] 跨模块引用是否有明确的依赖方向？
   - [ ] 循环依赖是否已消除？

5. **设计原则一致性**
   - [ ] 所有技术决策是否遵循SOLID原则？
   - [ ] 架构风格是否一致（分层、微服务等）？
   - [ ] 命名规范和术语是否统一？

**追溯强制要求**：
- DESIGN 阶段禁止 `source_vs`（该字段仅在 VERIFICATION 阶段出现）
- SD/DM/UID/CONTRACT 必须通过 `source_us`（主US）或 `related_us`（多US）锚定需求，保持可核验
- VS 通过 `source_us` 锚定需求，并在正文用 Design Inputs Index 汇总引用输入文档

**质量检查清单** (6-10检查点，对应L2-BALANCED):
1. **Artifacts完整性** - 是否覆盖 VS/SD/DM/CONTRACT；UID 基于需求与设计讨论条件化（无UI则跳过但需可核验）？
2. **追溯链完整** - `source_us`/`related_us` 是否正确？SN一致性是否满足？
3. **D1-D4覆盖** - value_path四向度是否全覆盖？
4. **SOLID原则应用** - 架构是否遵循5项SOLID原则？
5. **模块独立性** - 各模块是否独立可理解（删除引用后仍可理解90%）？
6. **接口清晰性** - 模块间通信接口是否有清晰的CONTRACT契约定义？

**验收标准**：
- ✅ Pass：所有检查点都通过
- ⚠️ Warning：部分检查点有轻微问题但不影响交付
- ❌ Fail：任何检查点失败需返回修复
- 通过率≥95%（与L2-BALANCED的0.95 PassThreshold对齐）

**质量演进支持**：
- 关联复杂度管理策略是否清晰可执行？
- 模块间引用（版本关联）策略是否实用可操作？
- 是否提供了扩展性设计、维护友好性、演进策略的具体方案？
- 是否体现了L2-BALANCED团队协作特征？
- 模块间引用组织方案是否具体可执行？

**artifact_id 登记指导（registry 更新）**:
- 更新 `spec/spec_artifacts_registry.md`（格式权威：`agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 + 2.4 + 2.6）
- 条目格式：`- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- VS-AUTH-001: design/vertical_slice_auth.md, 登录价值切片`）
- 同步更新 DESIGN 的 `{max}` 与“最后更新”
- 追溯字段（`sn` / `source_*` / `related_*`）在 artifact Front Matter 中维护
- 确保与 `spec/design/` 目录内容一致，0遗漏
</quality-assurance>

<drafting-refining>
**L2起草-精炼协作指导**：

**模式判断**：`spec/design/`目录为空→生产模式 | 目录有内容→推敲模式

**生产模式（0→1）- 系统化搭建初稿**：
0. 先做 Visual UI 判定（unclear 必须 HITL；最终回填 VS 的 `Visual UI: yes/no`）
1. 产出 SD（系统边界 + 模块划分 + 关键交互；先建好“关键决策/Trade-off”小节标题）
2. 产出 SD（交互）
3. 产出 DM（数据）
4. 产出 CONTRACT（接口边界；与 SD/DM 一致）
5. **条件化判断并生产UID**（基于US/AC与设计讨论判断是否有视觉UI界面；仅当 `Visual UI: yes` 才创建）
6. ✅ 最后产出 VS：D1-D4四向度 + 模块映射 + `source_us`，并补齐 Design Inputs Index（引用输入文档）
7. 回填 SD 的“关键决策/Trade-off”小节（基于上述输入收敛结论；不改变 artifacts 固定次序）

**UID生产指导**（条件化必需；内容深度分级L2）:

> 💡 **生产时机**: SD/DM/CONTRACT 之后、VS 之前
> 💡 **输入依赖**: SD（交互）+ US/AC 的交互描述 + 设计讨论（必要时补齐“是否有视觉UI界面”的显式声明）

**条件判断** (三级判断策略):

**首选判断** (显式声明 - 100%可靠):
1. 需求/设计讨论中存在明确声明：`Visual UI: yes/no/unclear`
2. 若声明为 `yes` → 执行UID生产；若为 `no` → 跳过UID
3. 若为 `unclear` 或未声明 → 必须 HITL 澄清并补齐为 `yes/no`（在补齐前不得继续）

**输出产物**: `spec/design/[ui_design_file]` (条件化)

**生产步骤** (仅在条件满足时):

Step 1: 创建UID文件
- 文件命名: `ui_design.md` 或 `ui_design_{sn}.md`（多VS/多域时带sn；文件名使用小写snake_case）
- Front Matter:
  ```yaml
  ---
  id: UID-{SN}-NNN
  sn: {SN}
  source_us: US-{SN}-NNN
  related_dm: [DM-{SN}-001]  # L2新增：推荐关联数据模型
  ---
  ```

Step 2: 提取 SD 与需求交互描述中的 UI 交互点（后续将写入 VS 的 D1 段落）
- 以 SD 的“用户侧动作”为主：点击、输入、显示、跳转
- 用 US/AC 补齐 SD 未显式表达的边界/异常与 UI 约束
- 识别状态变化（成功态、失败态、加载态）
- 识别NFR约束（响应时间、移动端、无障碍）

Step 3: 填充UID核心内容（L2标准版）
- **界面结构**: 布局方式、响应式断点、栅格系统
- **组件规范**: UI组件库（含3种状态：normal/hover/active）
- **交互设计**: 状态机、动效时长（如300ms淡入）
- **视觉规范**: 配色（主色/辅色/中性色）、字体（字号/行高）、间距规范
- **可访问性**: WCAG 2.1 AA基础（aria-label、键盘导航、对比度4.5:1）

**质量检查**:
- [ ] UID 的 UI 交互点覆盖 SD 中所有用户侧交互动作（后续会写入 VS 的 D1）
- [ ] UID的视觉细节足够详细，前端工程师可直接实现
- [ ] 组件库完整（含3种状态）
- [ ] 视觉规范明确（配色/字体/间距）
- [ ] 可访问性基础（WCAG 2.1 AA）
- [ ] Front Matter追溯链完整（source_us/related_us正确）

**跳过场景示例**:
- 纯 RESTful API 工具，无视觉UI界面 → 跳过UID（在 VS 中写 `Visual UI: no`，索引标注 `UID: N/A`）
- 命令行工具，通过终端参数输入 → 跳过UID（在 VS 中写 `Visual UI: no`）
- 定时任务（Job），无用户交互 → 跳过UID（在 VS 中写 `Visual UI: no`）

**混合项目示例**:
- 项目包含3个切片/场景：WEB / API / ADMIN
  - WEB：用户在 Web 界面完成关键任务 → 创建 UID-WEB-001
  - API：纯后端接口，无视觉UI界面 → 跳过UID
  - ADMIN：管理员在后台界面操作 → 创建 UID-ADMIN-001
- 结果：生成2个UID文件，1个切片/场景跳过UID

**推敲模式（1→N）- 在尊重已有基础上改进**：

> ⚠️ 核心原则：推敲≠重写，而是渐进改进

**原则1：DRY - 添加前先搜索**
```
想添加新artifact？
├─ 先搜索 spec/spec_artifacts_registry.md 是否有类似
├─ 再grep标题/描述是否重叠
└─ 找到类似→扩展现有 | 确认无→才新建
```

**原则2：SN-ID不可变**
```
🔒 已有artifact的ID绝不能改（VS-001, SD-002, DM-003）
├─ 可以：修改内容、补充字段、调整格式
└─ 不可：改变ID、删除后重建同ID
```

**原则3：渐进式迭代**
- 优先小步改进（修正错误、补充遗漏）
- 大动作（重构、删除）必须与用户确认

**推敲操作**：
- **补充**：架构缺口→补充缺失组件/接口
- **调整**：设计不连贯→重构组件边界（SOLID原则）
- **删除**：过度设计→简化不必要抽象（需确认无引用）

**C2-PARTICIPATE协作模式**：
- 团队充分理解设计决策（通过设计评审确保）
- 鼓励异议和改进建议（支持团队反馈）
- 支持设计微调和优化（协作调整）
</drafting-refining>
<stage-verbatim-directive>
**【设计阶段L2 MD文件的质量控制】**

- **适用范围**: 仅对spec/目录下非_前缀的MD文件生效（排除_开头的目录和文件）
- **长度控制**: 500-600行限制，按模块分段检查
- **补丁保护**: 修改后验证系统性完整性要求，标准一致性保护
- **质量预防**: 标准信息密度控制，层次结构管理，术语标准化
- **阶段特异**: 架构连贯性，技术决策合理性

**自检清单**:
  - □ 内容组织是否标准规范？
  - □ 文档结构是否逻辑连贯？
  - □ 架构设计是否连贯清晰？
  - □ 技术决策是否合理可行？

- **修正触发**: 发现问题立即停止，然后让Human-in-the-loop，建议审查、整理和修复
- **结束前**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段新增 Artifact ID + 同步 `{max}` + 更新时间）
</stage-verbatim-directive>
</craft-design-req4-l2>
