# CRAFT_L1_DESIGN 精工设计指导文档

> 🎯 **系统执行指令**: 架构设计分析场景→DESIGN阶段关联复杂度精工设计激发，基础关联导向
> 📊 **核心聚焦**: 设计架构关联复杂度控制 - 基础组件关联→系统理解基础架构→实现质量提升
> 📁 **级别特征**: L1-STREAMLINED (3±2核心文件，平面目录，基础简洁，快速原型偏好，适用于任意规模团队)
> 🔧 **协作模式**: C1-CONFIRM模式("你看着办") - 系统主导方案设计→用户确认接受→快速推进策略
> ⚡ **体系定位**: 创意激发者，支撑脚手架生产+后期推敲，验收标准由spec_stage_constraints定义
> 🏗️ **文档架构**: MD+XML混合设计，核心指导内容全部封装在XML标记内，支持系统精确提取和Level间无缝切换
>
> 🔗 **AICodingAgent文件引用**:
> - **ACA宪法**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` - 不变量与契约定义 (I1-I4, C1-C3, PDCA)
> - **L1宪章**: `agentic_spec/SPEC_ACA_L1_CHARTER.md` - L1质量标准 (4-6检查点, 通过率≥95%, 单层追溯)
> - ⭐ **Artifact 信息查询**: `spec/spec_artifacts_registry.md`（ID→相对路径→标题；追溯字段在 artifact Front Matter）

## 🎯 XML标记体系说明

### 第一级标记 (craft-design-req[1-4]-l1)
**目的**: 包含L1级别DESIGN阶段的**完整指导内容**，作为系统提取和Level切换的**整体单位**

### 第二级标记 (完整说明)

#### 6个标准维度子标签 (所有阶段通用 - 要求1):
1. `<document-organization>` - **文档组织架构策略**: 该级别需要多少文档、如何配置文档结构、基本协作约束、目录结构展示
2. `<directory-hierarchy>` - **目录层级组织**: 文件夹结构、层级深度控制、文件布局规范、导航方式设计
3. `<categorization-granularity>` - **分类粒度策略**: 如何分类设计内容、分类细度控制、组织逻辑设计
4. `<interconnection-complexity>` - **关联复杂度管理** [DESIGN主攻]: 文档间引用关系、依赖复杂度、交叉引用策略
5. `<artifact-completeness>` - **内容深度策略**: 每个文档写多少内容、详细程度把握、充实度标准定义
6. `<formalization-level>` - **形式化程度**: 模板规范度、结构严格性、系统执行技巧、认知要点集成

#### DESIGN阶段专项子标签:
**要求2_架构表达** (3个子标签):
- `<architecture-structure>` - **架构结构组织方式**: 系统分层设计、模块划分方法、组件关系定义
- `<component-definition>` - **组件定义和边界划分**: 组件职责理念、边界清晰化、交互原则
- `<interface-design>` - **接口设计和契约规范**: API设计思路、数据契约理念、通信协议指导

**要求3_技术决策** (3个子标签):
- `<decision-framework>` - **决策框架和评估方法**: 技术选型原则、评估标准、决策流程
- `<alternative-evaluation>` - **备选方案分析对比**: 方案对比分析、优缺点评估、选择依据
- `<constraint-management>` - **约束管理和权衡取舍**: 技术约束识别、权衡决策、妥协管理

**要求4_质量与协作** (3个子标签):
- `<quality-assurance>` - **质量保证和检查机制**: 设计审查、质量门禁、验收标准、设计连贯性保障
- `<drafting-refining>` - **起草精炼指导**: 生产模式（0→1）+ 推敲模式（1→N）
- `<stage-verbatim-directive>` - **逐字传递指令**: 对下一阶段的逐字传递与接口要求

## 🤝 多角色协作约束

> 📋 **快速原型原则**: L1-STREAMLINED精工设计策略必须支持快速迭代，确保原型友好和迭代效率
> 🚫 **基础简洁约束**: 避免过度复杂的设计分类，关联控制需适度简化，支持快速理解
> 💼 **原型导向平衡**: 平衡架构清晰度与策略简洁性，确保基础关联复杂度服务快速原型开发
> 🎯 **基础化表达**: 使用简洁清晰的基础术语，确保基础关联复杂度便于理解和策略制定

## ⚠️ 重要原则澄清

> 🎯 **设计简洁原则**: L1强调快速迭代和快速交付，最小化设计制品数量和复杂度，优先可行性胜过完美
> 👥 **多角色快速协作**: 支持PM/架构师/开发者快速理解和确认设计，AI主导提案→用户快速确认→立即执行
> ⚡ **可用胜过完美**: 容忍合理妥协，聚焦核心价值交付，支持持续迭代和优化

## 🌐 行业标准对照

> **💡 核心概念**:
> - **value_path (价值路径四向度)** 是 **Value Stream Mapping（价值流图）**在敏捷开发中的快速实现，聚焦从用户交互到价值交付的端到端流程
> - 四向度设计（D1前端交互/D2数据流转/D3后端处理/D4结果反馈）基于Lean精益方法论，确保价值流动的完整性
> - L1级别简化了VSM的复杂流程分析，保留核心价值追踪能力，支持快速原型验证

<craft-design-req1-l1>

**精工设计_要求1_文档体系** L1精工设计：

**🚫 严格禁止的过度技术化内容**：
- **过程式代码**（函数调用、类方法、执行步骤） ← ⚠️ 硬性约束
- 具体技术参数（JWT配置、数据库字段类型、端口号）
- 框架API调用示例（AuthService.authenticate()、express.Router()）
- 技术命令和工具（npm命令、bash脚本、SQL语句）
- 过度技术化的架构图（UML类图、时序图）

**✅ 推荐的技术概念表达**：
- 高层架构概念（前后端分离、微服务架构、三层架构）
- 业务组件划分（用户模块、任务模块、权限系统）
- 数据流向描述（用户请求→系统处理→结果返回）
- 技术选择理由（从业务角度解释为什么选择某技术）

<document-organization>
> **⭐ 权威来源**:
> - Artifact定义、PREFIX清单及标准托管文件: `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6
> - L1级别推荐托管映射: `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` Section 3.2
>
> 以下为L1-DESIGN阶段的标准维度定义和文档组织指引

**📁 Artifact Host File（制品宿主文件）命名约束**: `[placeholder_file]` → `snake_case` 文件名的映射完全遵循 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8；拆分多文件仅允许追加有语义的 `_[scope_token]` 后缀保持族名一致（例如 `_auth`/`_mobile`）；禁止 `_partN`；禁止用 artifact ID 命名宿主文件（如 `VS-*.md` / `SD-*.md` / `DM-*.md` / `UID-*.md` / `CONTRACT-*.md`）

**📋 受众定位约束**（DESIGN阶段质量标准）：
- **主要读者**: 技术主管/架构师/PM（理解业务+技术概念）
- **语言要求**: 80%业务语言 + 20%技术概念
- **可读性标准**: PM能理解"做什么"，技术主管能理解"怎么做的思路"

**⭐ L1-STREAMLINED 设计文档组织架构 - 创建design时的核心指导**：
```
design/                         # 设计文档根目录（基础分类组织）
├── [vertical_slice_file]           # Vertical Slice端到端切片（必需，DESIGN收敛入口；最后产出）
├── [ui_design_file]                # User Interface Design界面设计（条件化必需）
├── [system_design_file]         # System Design系统设计（必需，关键交互流程）
├── [data_model_file]              # Data Model数据模型（必需，核心数据结构）
└── [contract_file]                # Interface Contract接口契约（必需，接口边界与Schema）
```

- **🔴 核心artifact类型（强制）**: L1-STREAMLINED **必须** 包含以下5个核心artifact类型：
  - **VS** (Vertical Slice) - 端到端价值切片
  - **SD** (System Design) - 系统设计与关键交互流程
  - **DM** (Data Model) - 数据模型设计
  - **UID** (User Interface Design) - 用户界面设计（条件化必需：`Visual UI: yes` 时创建）
  - **CONTRACT** (Interface Contract) - 接口契约定义（模块间接口规范）
  - **说明**: 每个类型可包含一个或多个文件，文件名由AI Agent根据项目特点智能决定（如VS-AUTH-001.md、VS-MAIN-002.md等）

⚠️ **封闭性约束**: L1-STREAMLINED DESIGN **仅支持上述5个artifact类型** (VS/SD/DM/UID/CONTRACT)，
**禁止自定义新的artifact类型**（如COMPONENT/INTERFACE/SERVICE/API/MODULE等）。
未在 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` 中定义的artifact类型
无法被框架识别和追溯。

**禁止示例**:
- ❌ COMP-AUTH-001 (组件设计，应该用VS/SD描述)
- ❌ API-AUTH-001 (API设计，应该用CONTRACT)
- ❌ SVC-AUTH-001 (服务设计，应该用VS/SD描述)
- ❌ DES-AUTH-001 (设计，应该用VS/SD/DM等具体类型)

**权威来源**: 完整artifact类型清单见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` Section 3.2

- **✍️ Front Matter 先行**: 每个文档产物均以 YAML Front Matter 开头，再追加 `> 📝 文档状态` 标记和正文骨架，保证命名规范一开始就到位。

**文档组织标准**：核心artifact类型必须覆盖（VS + SD + DM + UID + CONTRACT），具体文件组织可灵活适配
- **标准模式**: Vertical Slice + System Design + Data Model + User Interface Design + Interface Contract（5个核心artifact类型，每个类型可包含多个文件）
- **可选扩展**: 如需补充架构/集成/性能/安全等内容，只能在上述宿主文件内增加章节；不得新增 artifact 类型或新的宿主文件。

**📋 文档生产次序（固定；详见下文“📋 Artifacts生产次序”）**：
`0 Visual UI 判定（unclear 必须 HITL） → SD → DM → CONTRACT → (UID, 条件化) → VS（最后，含 Design Inputs Index）`

📁 **核心文档组织维度说明** (L1-STREAMLINED特征): 以下帮助理解占位符背后的文件组织思考维度，具体文件组织可灵活适配项目需要

**Artifact类型总述**：
- **5个核心artifact类型**：VS/SD/DM/UID/CONTRACT是L1-DESIGN的标准artifact类型，必须覆盖。每个类型可包含多个文件（如VS-AUTH-001.md、VS-MAIN-002.md等）
- **灵活组织原则**：artifact类型是强制的，文件数量/组织形式/后缀命名灵活适配（单文件/多文件/目录/合并），只要覆盖5个类型即可

**文档组织原则**:
- **artifact类型优先**: 必需的是覆盖5个核心artifact类型（VS/SD/DM/UID/CONTRACT），文件组织形式灵活
- **按阶段分目录**: requirements/design/verification
- **按粒度分层**: 核心文档放根目录，细节文档可放子目录或拆分文件
- **命名规范**: snake_case，语义化文件名
- **关联管理**: 使用相对路径引用，保持文档间关联清晰
- **灵活适配**: 内容少时合并文档，内容多时按语义拆分文件（如`xxx_[scope_token].md`），复杂时建子目录

**Artifact类型1: VS (Vertical Slice)** (必需)
- **对应占位符**: `[vertical_slice_file]`
- **artifact职责**: 从User Story明确可交付结果与完成边界，定义端到端价值路径（前端交互/数据流转/后端处理/结果反馈）
- **L1特征**: 优先单文件，聚焦核心价值切片
- **追溯链关键**: VS通过source_us字段引用US-<SN>-NNN
- **SN继承**: VS的sn字段继承自source_us的SN
- **SN不跨域**: related_us（如存在）必须与source_us同SN；禁止一个VS跨多个SN
- **VS-as-index（必需）**: VS 正文必须包含 `### 设计输入索引（Design Inputs Index）`，列出SD/DM/CONTRACT
  的ID/链接；UID 若不需要则标注 `N/A (file skipped)` 并说明依据
- **VS生产时机**: VS 在本阶段最后产出；用于把“已产出的设计输入”组织成可评审、可被下游引用的入口

**Artifact类型2: SD (System Design)** (必需)
- **对应占位符**: `[system_design_file]`
- **artifact职责**: 基于US/AC/设计讨论，展示交互序列，明确系统内各组件的交互时序
- **L1特征**: 优先单文件或合并，支撑后续 VS 汇总为可视化入口
- **追溯链关键**: SD 通过 `source_us` 锚定主US；覆盖多个US时用 `related_us` 列出
- **SN继承**: SD 的 `sn` 与 `source_us` 的 SN 保持一致（同一业务域）

**Artifact类型3: DM (Data Model)** (必需)
- **对应占位符**: `[data_model_file]`
- **artifact职责**: 记录数据结构和实体关系，支撑设计输入与实现落地
- **L1特征**: 优先单文件，保持简洁直观
- **追溯链关键**: DM 通过 `source_us` 锚定主US；覆盖多个US时用 `related_us` 列出

**Artifact类型4: UID (User Interface Design)** (条件化)
- **对应占位符**: `[ui_design_file]`
- **artifact职责**: 记录视觉UI的界面结构与交互细节，支撑前端实现
- **条件化创建**: 基于需求（US/AC）与设计讨论判断是否存在“视觉UI界面”交互；需要则创建 UID
- **N/A处理**: 不需要UID时，在VS-as-index中标注 `UID: N/A (file skipped)` 并说明依据

**Artifact类型5: CONTRACT (Interface Contract)** (必需)
- **对应占位符**: `[contract_file]`
- **artifact职责**: 定义模块间接口契约，明确前后端/服务间的通信规范
- **L1特征**: 简洁的接口定义，聚焦核心契约，支持快速对齐
- **追溯链关键**: CONTRACT 通过 `source_us` 锚定主US；必要时用正文或 `related_*` 补充与DM的对应关系
- **核心内容**:
  - 接口定义：RESTful API端点、GraphQL Schema、事件契约等
  - 数据格式：请求/响应结构、字段类型、验证规则
  - 错误处理：错误码定义、错误消息格式
  - 基础约束：超时设置、重试策略、版本控制

## 🔗 内容深度参考

**权威来源**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_DESIGN.md`

**详细要求**: 文档创建时AI会Read该AUTHORITY文件并识别DESIGN阶段需要的artifact（VS (Vertical Slice)、SD (System Design)、DM (Data Model)、CONTRACT (Interface Contract)），获取完整的artifact内容规范。

</document-organization>
<directory-hierarchy>
**策略定位**：平面目录支持独立文档的简单组织

**完整目录结构** (标准推荐):

⚠️ **泛化说明**：以下示例中 `[...]` 表示占位符，AI Agent应根据项目特点智能填充具体名称

```
spec/
├── spec_variables.md         # SPEC动态记录：核心变量状态（框架维护）
├── spec_dashboard.md         # SPEC动态记录：进度仪表盘（框架维护）
├── spec_artifacts_registry.md # SPEC动态记录：全局Artifact ID注册（框架维护）
├── requirements/             # 需求阶段产物
└── design/                   # 设计阶段产物（L1平面结构）
    ├── [vertical_slice_file]         # 项目业务文件：VS类型（用户创建）
    ├── [contract_file]               # 项目业务文件：CONTRACT类型（用户创建）
    ├── [ui_design_file]              # 项目业务文件：UID类型（条件化，用户创建）
    ├── [system_design_file]       # 项目业务文件：SD类型（用户创建）
    └── [data_model_file]             # 项目业务文件：DM类型（用户创建）
```

**SPEC动态记录说明**：
- 这四个 `spec_xxx.md` 文件是**框架自动创建和维护**的元数据文件
- 记录项目执行过程中的变量、进度、变更、ID等信息
- **L1用户无需关注**这些文件的具体内容，框架会自动处理
- 支持跨工作流运行上下文连续性，帮助框架"记住"项目状态

**精工设计指导**：design/直接存放核心文件，无子目录，平面结构或单层目录支持独立文档快速组织和导航

**质量标准**：
- 目录结构简洁清晰，便于快速定位和理解，支持独立文档的基础分类
- **L1特点**：专注设计内容，框架自动处理元数据管理
</directory-hierarchy>  
<categorization-granularity>**设计架构核心定位**：独立文档少量关联 - 用独立文档少量关联的清晰组织实现设计管理→AI快速决策最简关联方案→设计质量提升（核心工作做简洁），C1-CONFIRM模式下AI快速决策最简关联方案，用户信任确认即可，"你看着办" - 用户信任AI的关联决策，重点在快速交付而非完美关联

**L1分类粒度策略**：粗分类文档间保持独立，少量交叉引用
- **追溯链引用**：VS 通过 `source_us` 锚定 US；SD/DM/UID/CONTRACT 通过 `source_us`/`related_us` 锚定需求
- **设计文档关联**：VS 在正文用 Design Inputs Index 引用 SD/DM/UID/CONTRACT；输入文档不反向引用 VS
- **智能适配**：设计阶段重点体现value_path四向度（前端交互/数据流转/后端处理/结果反馈）的映射

**需求承接策略**：基于REQUIREMENTS阶段的设计响应：先产出设计输入（SD/DM/UID/CONTRACT）并锚定 US，
再由 VS 汇总为可评审入口并承接下游 VERIFICATION；
**简化追踪格式**："US-<SN>-NNN/User Story → {SD/DM/UID/CONTRACT}(source_us/related_us) → VS-<SN>-NNN(Design Inputs Index)"；
**快速管理**：US变更→更新输入文档→最后同步更新 VS 的 value_path 与 Design Inputs Index→保持可核验一致

**🎯 L1 Vertical Slice生产机制（US驱动）**：

**⚠️ VS覆盖完整性要求（致命约束）**：
- **每个US必须有对应VS**：每个 US 必须在至少一个 VS 的 `source_us` 或 `related_us` 中出现；`source_us` 为主锚定
- **覆盖率100%**：列出 requirements 中所有 US-ID，给出 US→VS 对应表（标注 source_us/related_us）；仅统计 VS 数量不构成覆盖
- **遗漏检测**：生产VS前，先扫描spec/requirements/提取所有US-ID，确保每个都有对应VS
- **合并原则**：仅同一 SN 且交付结果一致时，多个US可合并为一个VS（source_us填写主US，在Front Matter添加`related_us: [...]`列出关联US），并遵守 L1 合并上限（≤4）
- **失败案例**："8个US，只有1个VS（未给出US→VS映射或 related_us 超上限）" → 覆盖缺口或合并越界，**致命错误，必须修复**

### ✅ 覆盖统计示例（按US→VS显式映射）

**requirements**: US-SCHED-001..US-SCHED-004  
**VS**:
- VS-SCHED-001 (source_us: US-SCHED-001; related_us: [US-SCHED-002])
- VS-SCHED-002 (source_us: US-SCHED-003)
- VS-SCHED-003 (source_us: US-SCHED-004)

**覆盖表**:
- US-SCHED-001 → VS-SCHED-001 (source_us)
- US-SCHED-002 → VS-SCHED-001 (related_us)
- US-SCHED-003 → VS-SCHED-002 (source_us)
- US-SCHED-004 → VS-SCHED-003 (source_us)

### ❌ 错误示例（把VS数量当覆盖）

- 16个US只有1个VS，并把其余US全部塞进 `related_us` → 覆盖不清晰且违反合并上限

**⚠️ VS颗粒度护栏（弱模型常见失误防护）**：
- **VS 的定义**：一个 VS = 一个可交付结果（完成边界清晰）驱动的**端到端价值路径**
  （D1-D4都要能写出来），不是模块清单/架构总览/待办列表。
- **单一 SN 规则**：一个 VS 仅覆盖单一 SN；上限是覆盖该 SN 的全部 US，但仍需遵守合并上限与边界清晰度。
- **默认映射**：`1 US → 1 VS`（最稳妥）；仅在“同一可交付结果 + 同一入口形态 + 同一结果反馈”
  时，才合并为 `1 VS 覆盖 2-4 个 US`。
- **过大（必须拆分）的信号**（任一命中即拆）：
  - 同一个 VS 里出现 **2个及以上**互不等价的“可交付结果/完成边界”
    （例如“登录成功”+“找回密码成功”）。
  - 同一个 VS 里出现 **2个及以上**主要参与者/角色
    （例如“普通用户”+“管理员”各自有不同目标）。
  - 同一个 VS 同时覆盖多个入口形态（例如 Web + CLI + 定时任务），导致 D1 描述变成“泛化入口清单”。
- **过小（需要合并/提升）的信号**：
  - 只写了某一层：只有 UI 页面/只有 API 列表/只有数据表，无法写清 D1-D4 的闭环。
  - 无“结果反馈（D4）”：写完流程但没有可核验的用户可感知结果
    （页面状态/提示/输出/通知等）。
- **最小可核验标准**：VS 必须能用 1 句业务话总结（“作为X，我要Y，以便Z”），并且 D1-D4 各自
  **≤3条要点**即可描述清楚。

**User Story→Vertical Slice转化体系**：
- **转化原则**：
  - 基于User Story的As-Want-So明确可交付结果与完成边界
  - 定义value_path（VS的价值路径四向度：Value Path Four Dimensions）：前端交互 + 数据流转 + 后端处理 + 结果反馈
  - 端到端价值切片，跨层穿透技术栈
  - 快速原型导向，聚焦MVP核心价值路径

- **Vertical Slice核心要素**：
  - **交付结果**: 用一句话说明可交付结果与完成边界
  - **value_path四维度**: D1前端交互 + D2数据流转 + D3后端处理 + D4结果反馈
  - **端到端价值切片**: 跨层穿透技术栈，聚焦MVP核心价值路径

> 🔗 **value_path 定义**: `value_path`（价值路径四向度）是结构化端到端价值流的分解框架。详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7
>
> **四维度** (D1/D2/D3/D4):
> - D1 前端交互、D2 数据流转、D3 后端处理、D4 结果反馈
>
> 💡 **VS详细格式和value_path详解**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_DESIGN.md § 2.1`


**策略定位**：用独立文档少量关联的清晰组织实现设计管理，C1-CONFIRM模式下AI快速决策最简关联方案
**精工设计指导**：核心组件独立说明，简单关联，避免复杂依赖？接口独立定义，关键实体识别，关系简单分类？基础模型（核心/关联/辅助）简单管理？
**质量标准**：独立文档少量关联，每个设计决策来源清晰，支持C1-CONFIRM模式的用户快速信任确认

**📋 Artifacts生产次序**（固定顺序；不得自由调整）

**⭐ L1固定次序**：
```
0. 先做 Visual UI 判定（unclear 必须 HITL）
1. SD → 2. DM → 3. CONTRACT → 4. (UID, 条件化) → 5. VS（最后，含 Design Inputs Index）
```

**次序说明**：
1. **固定次序的目的**：阻断弱模型“先写 VS 再补输入”导致的漂移与断链；所有输入先落地，最后由 VS 汇总成可评审入口。
2. **UID 条件化规则**：只允许在第4步“跳过或创建”；其他步骤不得重排。
3. **一致性收敛回合（强制）**：在产出 VS 之前，必须完成 1 次机械一致性检查：
   - SD/DM/CONTRACT/UID（如有）均具 `source_us/related_us`，且指向有效US
   - CONTRACT 的字段/错误码与 DM 一致；SD 的交互步骤与 CONTRACT 一致
   - VS 的 Design Inputs Index 列出所有实际产出的输入文档（UID 缺省时标注 N/A）
</categorization-granularity>
<interconnection-complexity>**策略定位**：采用独立文档为主的清晰关联体系，每个文档最多2-3个引用点，避免过度依赖和交叉引用，专注快速设计价值交付

**具体操作指导**（L1核心宿主：VS（汇总入口）+ SD/DM/CONTRACT 输入 + UID 条件化）：
- **[vertical_slice_file]引用规范**: VS 作为汇总入口，在 Design Inputs Index 中列出并链接 SD/DM/(UID)/CONTRACT
- **[system_design_file]引用规范**: 交互链路直接锚定 `source_us/related_us`；必要时可引用 CONTRACT/DM（不反向引用 VS）
- **[data_model_file]引用规范**: 独立定义，可被 SD/CONTRACT 引用（不反向引用 VS）
- **[contract_file]引用规范**: 独立定义，可被 SD 引用；与 DM 字段/错误码一致
- **[ui_design_file]引用规范（条件化）**: 仅在 `Visual UI: yes` 时存在；独立描述视觉与交互（不引入业务逻辑）
- **引用密度控制**: 每个文档≤2个引用点，保持L1的简洁性
- **独立性验证**: 删除引用后文档仍可理解85%内容

**🎯 端到端价值链一致性保障**：

**Vertical Slice → 架构设计映射**：
- **前端交互** → 前端组件设计(UI/UX组件)
- **数据流转** → API设计 + 数据模型设计
- **后端处理** → 业务逻辑组件/服务设计
- **结果反馈** → 状态管理 + 用户反馈机制设计

**一致性检查点**：
- [ ] 前端组件设计覆盖VS的"前端交互"需求
- [ ] API设计支持VS的"数据流转"需求
- [ ] 业务组件实现VS的"后端处理"逻辑
- [ ] 反馈机制满足VS的"结果反馈"要求

**L1策略**：减少中间转换层，VS→架构尽量直接映射；接口强类型；使用标准化数据格式。

**AI执行检查点**：
1. 引用格式是否统一简洁？
2. 文档独立性是否保持？
3. 关联逻辑是否清晰可追踪？
4. VS的价值路径四向度（Value Path Four Dimensions）到架构组件的映射是否完整？

**L1追溯链深度（TraceDepth=1）**：
- L1追溯只需单层追溯：US → VS（下游：VERIFICATION 及以后通过 `source_vs` 消费 VS）
- DESIGN 输入文档（SD/DM/UID/CONTRACT）同样保持单层锚定：`source_us`/`related_us`
- 不需要跨级别追溯（如追溯到需求来源的业务价值链）
- 关键字段：`source_us`（VS与设计输入来源）、`related_us`（多US覆盖）、SN一致性
- 📖 **追溯链方向约定**: 使用派生方向表述（Parent→Child），价值主线 US→VS，详见 `SPEC_ACA_CORE_PRINCIPLES.md` I4-DependencyChainIntegrity

**约束梯度管理（L1特定）**：
- **关联复杂度**：≤2个跨文档引用点
- **文档粒度**：VS/SD/DM各自独立，避免合并
- **引用方向**：单向（VS→SD/DM/UID/CONTRACT），输入文档不反向引用 VS
- **独立性验证**：每个文档删除引用后仍可理解85%内容

**文档间协作指引**：
- **设计输入先行**：SD/DM/UID/CONTRACT 先产出并锚定US，明确交互、数据、边界与UI设计
- **VS是评审入口（索引入口）**：最后产出 VS，写清可交付结果 + value_path 四向度，并用 Design Inputs Index 汇总输入文档
- **SD/DM是输入资产**：VS 用索引引用它们；输入文档自身不依赖 VS 的 `source_*` 字段
- **架构概览**：通过SD的"架构概览/关键取舍"承载；不引入额外artifact类型
**质量标准**：独立性检验通过，关联逻辑清晰可传递，端到端价值链一致性明确，支持C1-CONFIRM模式快速理解

**业务引用原则**：
- 文档间引用使用业务术语，避免技术ID
- 示例："基于[用户登录功能]的设计" 而非 "基于API-AUTH-001"
- 引用说明需包含业务上下文
- 引用数量控制在≤2个，避免过度链接
</interconnection-complexity>
<artifact-completeness>**策略定位**：每个独立文档保持核心内容，避免冗余引用
**精工设计指导**：轻量级内容，概要了解（需满足端到端检查点的基础覆盖要求），每个文档控制篇幅，核心设计信息突出，重点关注技术调研工作充实度的完整记录。协同建议：每个独立文档保持核心内容，避免冗余引用
**平衡原则**：内容精简但检查点完整，用简洁表达确保VS的价值路径四向度（Value Path Four Dimensions）映射清晰
**质量标准**：技术调研的充分性比文档数量更重要，架构决策的合理性比结构完美更关键</artifact-completeness>
<formalization-level>**策略定位**：独立文档结构化但引用格式简洁
**精工设计指导**：自由格式，基础Markdown，统一模板，标准标题，引用清晰但不复杂。协同建议：独立文档结构化但引用格式简洁
**⭐ Artifact ID分配**: 保持现有artifact ID不变(确保引用完整性)，仅对新增artifact扫描宿主文件同PREFIX+SN，取max序号+1分配新ID
**质量标准**：可用性比完美更重要，格式标准化支持协作效率和快速交付

**L1精工设计执行技巧**：
1. **序列图设计（SD）** - 生成[system_design_file]，先把关键交互链路说清（锚定 `source_us/related_us`）
2. **数据模型（DM）** - 生成[data_model_file]，定义核心实体/字段/关系，支撑交互与接口一致性
3. **接口契约（CONTRACT）** - 生成[contract_file]，固化接口边界/Schema/错误码，并与 SD/DM 一致
4. **界面设计（UID，条件化）** - 仅当 `Visual UI: yes` 时生成[ui_design_file]（不得引入业务逻辑）
5. **价值切片收敛（VS，最后）** - 最后生成[vertical_slice_file]：写清 value_path 四向度 + `source_us`，并补齐 Design Inputs Index（引用 SD/DM/(UID)/CONTRACT）
6. **质量门禁机制** - 核心检查点：输入文档（SD/DM/(UID)/CONTRACT）齐备且一致→追溯链清晰→VS 作为汇总入口可评审→可快速实施，协作流程：AI按固定次序产出输入文档→用户快速确认关键点→最后产出VS并做一次机械一致性检查

**认知补强要点**：C1-CONFIRM模式协作精髓"你看着办" = AI主推最少核心文档方案（VS/SD/DM/CONTRACT + UID条件化）+ 用户快速确认 + 高效执行，L1核心特征：快速迭代，聚焦核心价值交付，信任AI判断，减少反复确认，优先速度，容忍合理妥协，适用场景：任意规模团队，偏好快速验证想法，核心文档价值：零学习成本，零管理负担，最大效率覆盖设计关键要素，L1级快速交付哲学：速度为王，可用胜过完美，行动胜过分析，少量核心文档即可支撑，选择L1的适用场景：任意规模团队，偏好快速迭代验证想法的用户的最佳选择

**结构准确性检查**：是否覆盖 L1 标准 artifacts（VS/SD/DM/CONTRACT + UID条件化）？是否遵循“输入先落地、VS最后收敛”的固定次序？是否建立完整的追溯口径（输入文档锚定 `source_us/related_us`；VS 以 Design Inputs Index 汇总）？
</formalization-level>

</craft-design-req1-l1>

<craft-design-req2-l1>
**精工设计_要求2_架构表达** L1精工设计：

<architecture-structure>**架构组织策略**：基于KISS原则的简洁直观系统架构说明，3-4个核心组件快速原型验证
**执行要点**：
- KISS原则优先：保持架构/API简单直观，避免复杂抽象和过度设计
- 核心组件识别：专注MVP最小可行产品的核心架构价值
- 简单明了：使用PM和Dev都能理解的简洁术语
- 快速验证：架构设计支持快速原型开发和迭代
- 单一职责基础：每个组件专注一个明确的业务功能
**与Vertical Slice协同**：
- KISS约束主要针对架构层次和API接口设计
- Vertical Slice的value_path（VS的价值路径四向度：Value Path Four Dimensions）是需求维度，可映射到3-4个核心架构组件
- 示例：前端交互+结果反馈需求 → UI组件层(1个架构组件)
        数据流转+后端处理需求 → 业务逻辑层(1个架构组件)
**方法论基础**：KISS原则导向设计 + 基础C4模型(Context-Container简化视图)
**质量标准**：架构遵循KISS原则，清晰简洁，满足核心需求，支持快速迭代验证</architecture-structure>

<component-definition>**L1特定说明**：L1-STREAMLINED级别重点是 VS/SD/DM/CONTRACT 四核心维度（UID条件化）。如果项目需要补充组件定义（可选），参考以下原则：

**组件定义策略**（可选）：基于KISS原则和单一职责的简洁组件划分，边界清晰，接口简单直观
**执行要点**：
- KISS原则：避免过度设计，保持结构简单
- 单一职责基础：每个组件专注一个明确的业务功能
- 边界清晰可测试：组件边界明确，便于测试
- 简化引用：使用简单的文档引用，避免复杂关联

**质量标准**：如L1需要补充组件设计，保持简洁清晰即可，无需追溯链</component-definition>

<interface-design>**接口设计策略**：基于KISS原则的简洁直观API设计，支持快速原型开发和迭代
**执行要点**：
- 接口设计简洁直观，避免不必要的复杂性
- 专注MVP核心功能，优先实现关键价值
- 采用标准化设计模式和通用数据格式
- 提供基本的错误处理和状态反馈
- 保持单一职责，每个接口专注一个明确功能
- **入口设计完整性**（防止遗漏）:
  - `WEB_APP`: 主页入口（Home/Index），如有认证则登录入口（Login）
  - `API`: 核心业务端点；健康检查端点（Health Check）建议补充
  - `JOB`: 调度入口（触发方式/频率）与失败处理说明
  - `CLI`: 核心命令入口（业务语义）；`--help`/使用示例建议补充
  - `LIB`: 典型集成点/使用方式（业务语义，不写函数签名）
  - `MIXED`: 覆盖实际存在的入口组合（如 `WEB_APP` + `API`）
- **基于入口类型的入口记录**：读取 `SPEC_PRJ_ENTRYPOINTS` 标签，在 VS 的 `entry_points` 字段中记录入口信息（`name/type/category/trigger`）
  - 若确实无入口（极少数场景），在 VS 中显式写入 `entry_points: []` 并注释说明依据
- **L1特定**: 入口信息**嵌入在 VS artifact 的 `entry_points` 字段**中，不创建独立文件
- **入口分类**: `type(UI|API|JOB|CLI|LIB|SERVICE)`，`category(Page|Dialog|REST|Cron|Command|Integration)` 等
**质量标准**：接口设计简单易用，文档清晰完整，支持快速集成和测试实现</interface-design>
</craft-design-req2-l1>

<craft-design-req3-l1>
**精工设计_要求3_技术决策** L1精工设计：

<decision-framework>
**L1决策框架和评估方法**：技术选型原则、评估标准、决策流程

**核心指导**：
- **技术选型充实度**：是否基于充分调研？关键决策是否有明确依据？技术方案是否考虑了主要风险？
- **快速决策流程**：从需求分析→技术选型→方案评估→决策记录，保持轻量级流程
- **风险识别**：在技术选型中识别关键风险，制定应对措施（技术栈选择、框架版本、依赖管理等）

**执行示例**：
- 【需求】：需要前后端分离的快速Web应用
- 【调研】：评估三层架构(MVC)、前后端分离、微服务等方案
- 【决策】：选择前后端分离，理由：支持独立开发、易于扩展、学习曲线适中
- 【风险】：技术栈理解、API版本管理、跨域调试等

**格式保持简单**：核心技术选型说明、简单决策记录格式(不需复杂决策树)
</decision-framework>

<alternative-evaluation>
**L1备选方案分析对比**：方案对比分析、优缺点评估、选择依据

**核心指导**：
- **方案多样性**：至少对比3个可行方案（采用方案+2个备选方案）
- **对比维度**：从开发速度、复杂度、可维护性、学习成本等角度对比
- **决策质量优先**：技术选型的合理性比记录格式更重要，决策依据充分最关键

**对比示例**：
| 方案 | 优点 | 缺点 | 适用 |
|------|------|------|------|
| 前后端分离 | 独立开发、扩展性好、社区活跃 | 学习成本较高、部署复杂 | ✅ 中等以上团队 |
| 三层架构 | 传统成熟、易于理解 | 扩展性受限、难以分工 | 小团队快速原型 |
| 微服务 | 高可扩展、技术选型灵活 | 部署复杂、运维成本高 | 大型团队，后期演进 |

**简洁表达**：重点突出技术选型的合理性和快速可行性，避免过度分析
</alternative-evaluation>

<constraint-management>
**L1约束管理和权衡取舍**：技术约束识别、权衡决策、妥协管理

**核心指导**：
- **技术调研**：技术调研是否足够支撑架构决策？设计方案是否满足核心需求？关键技术风险已识别？
- **权衡管理**：在快速原型与设计完善之间权衡，优先核心功能，可选功能延后
- **约束记录**：明确记录设计中的约束条件（技术栈限制、时间限制、团队能力限制等）

**约束类型识别**：
1. **技术约束** - 框架版本、依赖库兼容性、跨浏览器支持等
2. **时间约束** - 开发周期、上线时间要求
3. **人员约束** - 团队技能、人力资源可用性
4. **业务约束** - 功能优先级、用户量预期、成本控制

**妥协管理**：L1-STREAMLINED原则下，聚焦MVP核心功能，非核心功能可在VERIFICATION或后续迭代中扩展

**确认机制保持简单**：C1-CONFIRM模式的单检查点验证，"你看着办"的快速确认机制，用户快速浏览确认核心设计思路
</constraint-management>
</craft-design-req3-l1>

<craft-design-req4-l1>
**精工设计_要求4_质量与协作** L1精工设计：

<quality-assurance>
**L1质量保证机制**：

**设计连贯性检查**：核心设计覆盖完整性，文档关联简单明确，架构一致性和逻辑连贯性

**具体检查要点**：
1. **value_path四向度完整性** ← DESIGN的重要检查点
   - [ ] D1-Frontend Interaction：用户交互入口、触发条件、UI组件明确
   - [ ] D2-Data Flow：数据输入→处理→输出完整路径
   - [ ] D3-Backend Processing：业务逻辑、规则引擎、分支完整
   - [ ] D4-Result Feedback：成功/失败提示、状态更新、异常处理清晰

2. **设计文档关联简单明确**
   - 核心文档（VS/SD/DM/CONTRACT/UID如有）可独立理解85%以上内容
   - 跨文档引用≤2个点，保持L1简洁性
   - 追溯链：US→VS清晰可追踪；VS 的 Design Inputs Index 能定位到 SD/DM/UID/CONTRACT

3. **架构一致性**
   - 架构组件数3-4个，职责单一
   - KISS原则应用一致
   - 组件与value_path验证映射完整

4. **逻辑连贯性**
   - 设计决策有明确依据
   - 技术选型与需求对应
   - 前后内容逻辑递进

**追溯强制要求**：
- DESIGN 阶段禁止 `source_vs`（该字段仅在 VERIFICATION 阶段出现）
- SD/DM/UID/CONTRACT 必须通过 `source_us`（主US）或 `related_us`（多US）锚定需求，保持可核验

**质量检查清单**：
1. **Artifacts完整性** - VS/SD/DM/CONTRACT 存在；UID 按需求与设计讨论条件化（无UI则跳过但需可核验）
2. **追溯链完整** - VS/SD/DM/UID/CONTRACT 的 `source_us`/`related_us` 正确，SN一致
3. **D1-D4覆盖** - value_path四向度全覆盖
4. **可实施性** - 设计是否支持立即启动TDD？
5. **独立理解** - 是否可独立理解各文档？

**验收标准简单明确**：
- ✅ Pass：所有检查点都通过
- ❌ Fail：任何检查点失败需返回修复
- 通过率≥95%（与L1-STREAMLINED的0.95 PassThreshold对齐）

**质量演进支持**：
- 关联复杂度管理的清晰策略（≤2个跨文档引用点）
- 独立文件组织的实用方案（VS/SD/DM；UID条件化；CONTRACT按需拆分）
- 支持扩展性和维护友好性（便于后续演进和维护）
- 体现L1快速交付特征（速度优先，可用胜过完美）

**artifact_id 登记指导（registry 更新）**:
- 更新 `spec/spec_artifacts_registry.md`（格式权威：`agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 + 2.4 + 2.6）
- 条目格式：`- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- VS-AUTH-001: design/vertical_slice_auth.md, 登录价值切片`）
- 同步更新 DESIGN 的 `{max}` 与“最后更新”
- 追溯字段（`sn` / `source_*` / `related_*`）在 artifact Front Matter 中维护
- 确保与 `spec/design/` 目录内容一致，0遗漏
</quality-assurance>

<drafting-refining>
**L1起草-精炼协作指导**：

**模式判断**：`spec/design/`目录为空→生产模式 | 目录有内容→推敲模式

**生产模式（0→1）- 快速搭建初稿**：
0. 先做 Visual UI 判定（unclear 必须 HITL）
1. 先产出设计输入：SD（交互）→ DM（数据）→ CONTRACT（接口边界）
2. （条件化）产出 UID（仅当 `Visual UI: yes`）
3. 最后产出 VS：写清可交付结果 + value_path 四向度，并补齐 Design Inputs Index（引用输入文档）

**UID生产指导**（条件化必需；内容深度分级L1）:

> 💡 **生产时机**: SD/DM/CONTRACT 之后、VS 之前（用于让 VS 的 Visual UI 字段与索引可核验）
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
  # 可选: related_dm: [DM-{SN}-NNN]
  ---
  ```

Step 2: 提取 SD 与需求交互描述中的 UI 交互点（后续将写入 VS 的 D1 段落）
- 以 SD 的“用户侧动作”为主：点击、输入、显示、跳转
- 用 US/AC 补齐 SD 未显式表达的边界/异常与 UI 约束
- 识别状态变化（成功态、失败态、加载态）
- 识别NFR约束（响应时间、移动端、无障碍）

Step 3: 填充UID核心内容（L1简化版）
- **界面结构**: 布局简述（可用简图或文字描述）
- **关键组件**: 主要UI组件清单
- **交互要点**: 核心交互流程

**质量检查**:
- [ ] UID 的 UI 交互点覆盖 SD 中所有用户侧交互动作（后续会写入 VS 的 D1）
- [ ] UID的视觉细节足够详细，前端工程师可直接实现
- [ ] 职责边界清晰（SD/DM/CONTRACT 负责业务与接口语义；UID 仅负责视觉与交互，不引入业务逻辑）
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

**三条原则**：
1. **DRY**：添加前先搜索`spec/spec_artifacts_registry.md`，找到类似→扩展现有
2. **SN-ID不可变**：已有artifact的ID绝不能改（VS-001, SD-002）
3. **渐进式**：优先小步改进，大动作需与用户确认

**推敲操作**：
- **补充**：value_path缺口→补充遗漏的D1-D4向度
- **调整**：设计不连贯→重构组件边界（KISS原则）
- **删除**：过度设计→简化不必要抽象（需确认无引用）

**C1-CONFIRM协作模式**：
- 单检查点快速验证架构可行性
- 基础设计文档，快速确认机制
- 核心质量标准明确，支持快速交付
</drafting-refining>

<stage-verbatim-directive>
**【设计阶段L1 MD文件的质量控制】**

- **适用范围**: 仅对spec/目录下非_前缀的MD文件生效（排除_开头的目录和文件）
- **长度控制**: 400-500行限制，超出按模块拆分
- **补丁保护**: 修改后检查基础完整性要求，核心一致性保护
- **质量预防**: 基础信息密度监控，结构清晰保持，术语统一验证
- **阶段特异**: 架构连贯性，技术决策合理性

**自检清单**:
  - □ 内容组织是否简洁清晰？
  - □ 文档结构是否便于快速理解？
  - □ 架构设计是否连贯清晰？
  - □ 技术决策是否合理可行？

- **修正触发**: 发现问题立即停止，然后让Human-in-the-loop，建议审查、整理和修复
- **结束前**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段新增 Artifact ID + 同步 `{max}` + 更新时间）
</stage-verbatim-directive>
</craft-design-req4-l1>
