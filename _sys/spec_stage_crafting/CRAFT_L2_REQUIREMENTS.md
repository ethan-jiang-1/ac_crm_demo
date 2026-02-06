# CRAFT_L2_REQUIREMENTS 需求精研指导文档

> 🎯 **系统执行指令**: 需求收集分析场景→REQUIREMENTS阶段分类粒度(L2)需求精研激发，功能导向分类
> 📊 **维度聚焦**: 需求信息分类粒度平衡 - 功能导向分类组织→系统理解业务逻辑→设计质量提升
> 📁 **级别特征**: L2-BALANCED (适量结构化文件，标准流程偏好，团队协作，适用于任意规模团队)
> 🔧 **协作模式**: C2-PARTICIPATE模式("我们一起商量") - 系统提供分类建议→用户参与讨论→共同确定方案
> **🤝 协作操作**: AI提供2-3个选项→用户表达偏好→共同讨论最终方案
> ⚡ **体系定位**: 创意激发者，支撑脚手架生产+后期推敲，验收标准由spec_stage_constraints定义
> 🏗️ **文档架构**: MD+XML混合设计，核心指导内容全部封装在XML标记内，实现LLM精确提取和Level间无缝切换

## 🔗 命名规范权威引用

> - 核心概念定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` (PREFIX, SN, Front Matter, 追溯链字段)
> - L2 级别执行要求见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` (必填 artifacts, 严格模式, 验收标准)

## 🔗 AICodingAgent规范权威引用

> - **ACA宪法**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` - 不变量与契约定义 (I1-I4, C1-C3, PDCA)
> - **L2宪章**: `../agentic_spec/SPEC_ACA_L2_CHARTER.md` - L2质量标准 (6-10检查点, 通过率≥95%, 双层追溯)

## 📋 L2-BALANCED 特征说明

**定位**: 平衡质量与效率，标准流程偏好

**核心特征**:
- **流程**: 模块化流程，支持并行协作和分工，标准检查点必须验证通过
- **验证**: 平衡速度与质量，关键节点必须通过，中等容错
- **组织**: 3个artifact类型支持灵活文件组织（可按功能域或内容规模分组）
- **追溯**: 双向追溯链 (US ↔ AC，双向关联 with related_ac 和 source_us)
- **协作**: C2-PARTICIPATE模式("我们一起商量")，双向讨论与共同决策

**L2质量门禁**：
- □ US/AC有明确元数据 (id, sn, status)，追溯链完整 (related_ac/source_us)
- □ 初步INVEST评价通过，团队共同评审复杂度和依赖关系
- □ US≥10个时可用Feature分组（仅组织用，非artifact）

> ✨ **指导性优先**: CRAFT是创意激发者，松耦合高内聚的指导性存在，而非行为约束者

<craft-requirements-req1-l2>

**需求精研_要求1_文档体系** L2需求精研：

<document-organization>
**📁 Artifact Host File（制品宿主文件）命名约束**: `[placeholder_file]` → `snake_case` 文件名的映射完全遵循 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8；拆分多文件仅允许追加有语义的 `_[scope_token]` 后缀保持族名一致（例如 `_auth`/`_mobile`）；禁止 `_partN`；禁止用 artifact ID 命名宿主文件（如 `US-MAIN-001.md`/`AC-MAIN-001.md`/`NFR-PERF-001.md`）

**📋 受众定位约束**（REQUIREMENTS阶段质量标准）：
- **主要读者**: PM/BA/客户（业务背景，无技术假设）
- **语言要求**: 100%业务语言，绝对避免技术术语
- **可读性标准**: 任何非技术背景人员都能理解文档内容
- **L2团队协作**: PM/BA/客户/技术主管都会阅读需求文档，需确保业务价值清晰

**🚫 严格禁止的技术术语**：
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

### 🎯 L2层级的Artifact类型支持

L2-REQUIREMENTS支持**3个核心artifact类型**（引用L2_AUTHORITY）：
- **标准类型**: User Story（US）、Acceptance Criteria（AC）、Non-Functional Requirements（NFR）
- **L2特色**: 双向追溯链 (US ↔ AC via related_ac/source_us)，团队协作导向，Feature分组指导
- **完整定义**: 见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md`
- **说明**: REQUIREMENTS阶段保持3个artifacts的核心结构，L2重点是加强团队间的信息对齐和追溯关系

### 🎯 文件组织（L2标准）

**基础结构**:
```
requirements/
├── [user_stories_file]
├── [acceptance_criteria_file]
└── [non_functional_requirements_file]
```

**灵活适配**:
- **按域拆分**: US≥5个时可按业务域拆分文件（如 AUTH/ORDER 域）
- **团队分工**: 多团队时US和AC都可按域分组，支持并行协作
- **NFR管理**: NFR较多时可按类型拆分（USA/PERF/REL/SEC；合规类通常在L3强调）

---

## 📋 Artifact类型质量标准（详细说明）

**User Story重点检查**:
- Front Matter必须：id（US-<SN>-NNN）+ sn（业务域标识）+ related_ac（下游AC列表）
- As-Want-So三段完整：As a + I want + So that
- **原子性**：一个US只对应一个可验收成果（允许必要步骤，但不得形成第二成果）；出现多角色/多价值/多验收边界即需拆分为多个US
- **示例参考**：`AGENTIC_SPEC_FORGE/spec_stage_skill/requirements/user-story-granularity/SKILL.md`（交付视角）
- 初步INVEST评价：Independent/Valuable/Testable至少通过

**Acceptance Criteria重点检查**:
- Front Matter必须：id（AC-<SN>-NNN）+ sn（与US一致）+ source_us（指向US）
- Given-When-Then三段必须完整且具体可判定
- 避免模糊表达，需具体可观察结果

**NFR命名与分类**:
- Front Matter必须：id（NFR-<SN>-NNN）+ sn（约束类型标识）
- **SN语义特殊**: NFR的SN表示**约束类型**（如USA/PERF/REL/SEC），而非业务域（如AUTH/PAY）
- **约束类型定义**: 详见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3.3

**NFR重点检查**:
- 分类清晰：按性能、安全、可用性、可靠性四个维度分类
- 影响范围明确：标识对哪些Feature有影响

## 🔗 内容深度参考

**权威来源**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md`

**详细要求**: 文档创建时AI会Read该AUTHORITY文件并识别REQUIREMENTS阶段需要的artifact（US (User Story)、AC (Acceptance Criteria)、NFR (Non-Functional Requirements)），获取完整的artifact内容规范。

</document-organization>

<directory-hierarchy>
**策略定位**：与上述四种文件组织形式对应，支持平面或分层结构

⚠️ **泛化说明**：以下示例中 `[...]` 表示占位符，AI Agent应根据项目特点智能填充具体名称

**完整目录结构** (标准推荐):
```
spec/
├── spec_variables.md         # SPEC动态记录：核心变量状态（框架维护）
├── spec_dashboard.md         # SPEC动态记录：进度仪表盘（框架维护）
├── spec_artifacts_registry.md # SPEC动态记录：全局Artifact ID注册（框架维护）
└── requirements/
    ├── [user_stories_file]          # 项目业务文件：US类型（团队创建）
    ├── [acceptance_criteria_file]   # 项目业务文件：AC类型（团队创建）
    └── [non_functional_requirements_file]                   # 项目业务文件：NFR类型（团队创建）
```

**SPEC动态记录说明**：
- 这四个 `spec_xxx.md` 文件是**框架自动创建和维护**的元数据文件
- 记录项目执行过程中的变量、进度、变更、ID等信息
- **支持团队协作**：团队成员可查看 spec_dashboard.md 了解项目进度，查询 spec_artifacts_registry.md 防止ID冲突
- 支持跨工作流运行上下文连续性，帮助框架"记住"项目状态

**Feature分组变体** (中等复杂项目):
```
spec/
├── spec_variables.md, spec_dashboard.md, spec_artifacts_registry.md
└── requirements/
    ├── user_stories_auth.md             # US类型（按域/模块拆分；示例）
    ├── user_stories_billing.md          # US类型（按域/模块拆分；示例）
    ├── [acceptance_criteria_file]       # AC类型（可统一或分组）
    └── [non_functional_requirements_file]                       # NFR类型
```

**目录结构变体** (复杂项目):
```
spec/
├── spec_variables.md, spec_dashboard.md, spec_artifacts_registry.md
└── requirements/
    ├── [user_stories_dir]/            # US类型（按功能域）
    ├── [acceptance_criteria_dir]/     # AC类型（按功能域）
    └── [non_functional_requirements_file]                     # NFR类型
```

**质量标准**：
- 目录结构清晰，支持团队快速定位
- 同一artifact类型的内容集中管理
- 避免混合不同artifact类型在同一文件中
- **L2特点**：框架自动维护项目元数据，支持团队协作和标准流程
</directory-hierarchy>

<categorization-granularity>
**分类策略**：按artifact类型和业务域组织，默认推荐分域，支持团队协作理解

**核心分类维度**：
- **按Artifact类型**：User Story / Acceptance Criteria / NFR（三个类型各自独立管理）
- **按业务域**（推荐默认）：US≥5个时按域分组，帮助团队聚焦单一业务主题（仅US过少时可用MAIN单域）
- **按内容规模**：根据内容量选择按域分文件或完整分域模式

**应用集成识别**（条件触发）：
- **自动检测**：解析US/AC中的UI/API/Job关键词，判定是否存在用户入口
- **结果记录**：在需求主文档顶部记录 `入口检测结果: 有|无|待确认`
- **后续处理**：
  - 有入口 → 生成相应的导航US，描述用户如何访问功能
  - 无入口 → 明确声明无对外交互
  - 待确认 → 列出待确认问题，等待用户回复

**执行要点**：
- 遵循artifact类型的质量标准（前面已详细说明）
- 默认使用按业务域分文件模式（US≥5个时自动触发）
- 业务规则按功能域分组，建立双向引用关系
- PM/BA主导需求定义和验收标准
- 使用业务语言表达，避免技术化
- 初步INVEST评价通过

**质量标准**：分类清晰，追溯链完整，便于团队协作和AI提取

**SN护栏**：
- SN 是业务域分类桶，不是项目大桶
- 每个 SN 必须写清覆盖范围 + 排除范围，并登记到 SN 注册表（`spec/spec_artifacts_registry.md`）
- 允许单故事 SN；新增故事若不匹配现有 SN 必须新增 SN（禁止复用大桶）
- 禁止使用“等/全功能/相关”等模糊表述作为范围描述
- 若混杂多角色/多流程/多业务域，必须拆分 SN
- 仅适用于业务域 SN；NFR 的 SN=约束类型不受此护栏约束

**📋 Artifacts生产次序**

**⭐ L2标准生产次序**（建议按此顺序）：

```
1. US (User Stories) → 2. AC (Acceptance Criteria) → 3. NFR (Non-Functional Requirements)
```

**次序建议原因**：
1. **US优先生产**
   - 理由：US定义业务需求，AC依赖US上下文
   - 完成标准：US的Front Matter + As-Want-So完整，基本INVEST评价通过

2. **AC次要生产**
   - 理由：AC.source_us需要引用US.id
   - 完成标准：每个AC有source_us追溯，Given-When-Then格式清晰

3. **NFR最后生产**
   - 理由：NFR相对独立
   - 完成标准：USA/PERF/REL/SEC 关键约束覆盖（合规类通常在 L3 强制）

</categorization-granularity>

<interconnection-complexity>
**关联策略**：功能模块双向引用，用户故事↔验收标准形成清晰网络，支持团队协作讨论

**🔗 L2双向追溯链关系**：
- AC必须有source_us字段，指向现存的US（格式：US-<SN>-NNN）
- US应有related_ac字段，列出关联的AC（支持双向查询）
- AC的sn必须与source_us的SN一致（例如AC-AUTH-005对应US-AUTH-xxx）
- 所有AC都能追溯回对应的US，无孤立AC或断裂链
- 📖 **追溯链方向约定**: 使用派生方向表述（Parent→Child），验收线 US→AC，价值主线 US→VS→GOAL/SC，详见 `SPEC_ACA_CORE_PRINCIPLES.md` I4-DependencyChainIntegrity
</interconnection-complexity>

<artifact-completeness>
> 🔗 **权威定义**: 完整Artifact定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6

**内容策略**：标准化深度，支持团队系统理解业务需求，平衡各角色关注点
**执行要点**：
- 用户故事包含完整上下文，业务价值和验收条件清晰
- 业务规则覆盖核心逻辑，避免过度细节化
- 验收标准三层覆盖：正常流程、异常处理、边界条件
- 接口需求明确输入输出，数据格式和错误处理
**质量标准**：内容充实度支持开发理解，业务逻辑完整性优于文档完美

**⭐ L2 INVEST六维评价标准**（团队讨论参考）：

> **核心原则**: L2必须覆盖INVEST**全部六维度**，每个维度比L1更深入

| 维度 | 英文 | L2深化要求 | 评价标准 |
|-----|------|-----------|---------|
| **I** | Independent | 依赖清单+原因 | 依赖≤2个且有原因说明 ✅ |
| **N** | Negotiable | 上下文+协商空间 | 有协商空间标注 ✅ |
| **V** | Valuable | 价值场景化 | So that描述具体用户受益 ✅ |
| **E** | Estimable | 复杂度说明 | S/M/L + 复杂度涉及方面 ✅ |
| **S** | Small | 拆分建议 | L/XL规模有拆分建议 ✅ |
| **T** | Testable | 完整GWT | 正常+异常场景的GWT ✅ |

**L2深度特征**（对比L1）：
- L1只标注依赖 → L2要说明**依赖原因**
- L1只有业务背景 → L2要标注**协商空间**
- L1价值清晰即可 → L2要**场景化描述**
- L1只标S/M/L → L2要说明**复杂度涉及方面**

**评价规则**：六维度全部覆盖，每个维度达到L2深度要求

**业务语言强制要求**：
- 每个需求描述建议用业务语言表达
- 技术实现方式严禁出现在需求文档中
- PM/BA/客户可读性是第一质量标准
- L2标准流程中，需求质量直接影响后续设计和开发效率
</artifact-completeness>

<formalization-level>
**形式化策略**：标准化模板格式，统一结构支持团队协作，平衡规范性与灵活性
**执行要点**：
- 核心执行技巧：业务理解→验收定义→边缘考虑→质量门禁
- C2-PARTICIPATE模式："我们一起商量"，AI建议+用户参与+共同决策
  - **3步协作流程**: (1)AI提供2-3个方案建议 → (2)用户评估并提出偏好 → (3)共同讨论形成最终方案
  - **决策机制**: 意见分歧时优先考虑用户偏好，AI提供风险提醒，追求"足够好"而非完美方案
  - **协作控制**: 保持高效讨论节奏，避免过度细节影响整体效率
- 功能模块模板化：Feature-Story结构，基础场景描述格式
- 3核心文档标准格式：用户故事（US artifact）、验收标准（AC artifact）、非功能需求（NFR artifact）

**📋 文档生产次序**：
**L2标准次序**：[user_stories_file] → [acceptance_criteria_file] → [non_functional_requirements_file]（建议严格串行）

**次序说明**：
- **US优先原因**：US (User Story) 是L2核心，AC通过source_us派生，建议先生产US
- **AC次之**：验收标准对应用户故事，串行生产确保追溯链完整
- **NFR最后**：非功能需求覆盖全局质量属性，需在US/AC明确后生产
- **L2特点**：3个核心artifacts，保持REQUIREMENTS阶段简洁性（与L1相同）
- **递增说明**：REQUIREMENTS阶段在所有级别都是3个artifacts，递增体现在DESIGN(L1:5→L2:6)和VERIFICATION(L1:4→L2:5)阶段
- **严格限制**：L2 REQUIREMENTS 仅支持3个标准artifacts (US/AC/NFR)，不应使用非授权的business_requirements或compliance_requirements等扩展

**质量标准**：格式一致性支持协作，模板标准化提升开发效率

**⭐ Artifact ID分配**: 保持现有artifact ID不变(确保引用完整性)，仅对新增artifact扫描宿主文件同PREFIX+SN，取max序号+1分配新ID
</formalization-level>
</craft-requirements-req1-l2>

<craft-requirements-req2-l2>
**需求精研_要求2_需求格式** L2需求精研：

<requirement-structure>**组织策略**：用户故事为核心，采用Story-Feature混合组织模式，按业务功能域分组，建立功能-角色-价值映射，简单项目使用Story直接分组，复杂需求引入Feature层次对相关Story进行分组，集成初步INVEST评价
**执行要点**：
- 用户故事模板化表达：As a [用户角色], I want [功能需求], So that [业务价值]
- 基础场景描述：为重要用户故事添加简单的给定-当-那么场景说明
- 初步INVEST评价：每个用户故事检查Independent(独立性)、Valuable(价值性)、Estimable(可估算性)三个核心维度
- 功能模块系统化识别，建立角色-需求-价值清晰映射
**方法论基础**：用户故事映射(复杂需求可用Feature分组)、基础场景化描述、业务功能域识别、需求追溯验证(INVEST标准评价)
**质量标准**：用户故事符合初步INVEST标准，场景描述简单清晰，团队角色需求理解平衡</requirement-structure>

<format-standards>**格式策略**：用户故事模板+场景描述模板组合，统一格式标准，灵活平衡

## ⚠️ L2 User Story 强制要素

**每个US必须包含以下要素（全部必填）：**

| # | 要素 | INVEST | L2要求 | 示例 |
|---|------|--------|--------|------|
| 1 | **Front Matter** | - | `id` + `sn` + `related_ac`（必须关联AC） | `id: US-AUTH-001`, `related_ac: [AC-AUTH-001]` |
| 2 | **业务背景** | N | 背景说明 + 【协商空间】（可替代方案） | "系统需要...【协商空间】: 后期可..." |
| 3 | **As-Want-So** | V | 三段完整，价值场景化描述 | As a...I want...So that... |
| 4 | **验收标准** | T | 完整Given-When-Then，正常+异常场景 | 正常场景GWT + 异常场景GWT |
| 5 | **规模** | E | S/M/L + 复杂度说明 | `规模: M`，`复杂度说明: ...` |
| 6 | **依赖** | I | 依赖清单 + 依赖原因 | `依赖: US-AUTH-000`，`依赖原因: ...` |

**L2全部6项必填说明**：
- **前4项基础**（Front Matter/业务背景/As-Want-So/验收标准）是L2-BALANCED的基本要求，确保需求表达完整
- **后2项强制**（规模和依赖）在L2中为必填，因为团队协作需要更完整的信息
- **团队协作原因**：PM/BA/Dev/Test需要在REQUIREMENTS阶段就清晰了解规模和依赖，避免后续DESIGN阶段的返工
- **质量提升**：规模和依赖的完整记录直接提升团队对需求复杂度和实现成本的共同理解

## ⚠️ L2 Acceptance Criteria 强制要素

| # | 要素 | 格式要求 | 示例 |
|---|------|----------|------|
| 1 | **Front Matter** | `id` + `sn` + `source_us` | `id: AC-AUTH-001`, `sn: AUTH`, `source_us: US-AUTH-001` |
| 2 | **Given-When-Then** | 完整GWT，具体可判定，覆盖正常+异常 | Given...When...Then... |

---

**🎯 L2核心格式规范**：

**US必填Front Matter字段**: id, sn, related_ac

> 💡 **US Front Matter详细格式和字段说明**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md § 2.1`

**User Story 完整结构（INVEST六维度+L2深度）**：

> **核心原则**: L2必须覆盖INVEST六维度，每个维度比L1更深入
> **参考**: INVEST框架详见 `../_docs_authoring_guides/CRAFT_STAGE_1_REQUIREMENTS_PRINCIPLES.md` 维度6

```markdown
### US-AUTH-001: 用户邮箱登录功能

---
id: US-AUTH-001
sn: AUTH
related_ac: [AC-AUTH-001, AC-AUTH-002]
---

**业务背景**：                                    ← N (Negotiable) - L2上下文+协商空间
系统需要用户身份识别机制来保护个人数据和提供个性化体验。
邮箱登录是最通用的方式，用户无需记忆额外的用户名。
【协商空间】: 后期可考虑手机号登录、社交账号登录等替代方案。

**As a** 系统用户
**I want** 使用邮箱和密码登录系统
**So that** 我可以安全访问个人专属功能和数据        ← V (Valuable) - L2价值场景化

**验收标准**：                                    ← T (Testable) - L2完整Given-When-Then
- **正常场景**:
  - Given 用户已注册且在登录页面
  - When 输入正确的邮箱和密码并点击登录
  - Then 跳转到用户主页并显示欢迎信息
- **异常场景**:
  - Given 用户输入错误密码
  - When 尝试登录
  - Then 显示"邮箱或密码错误"提示（不暴露具体错误原因）

**规模**: M                                       ← E+S (Estimable+Small) - L2复杂度说明
**复杂度说明**: 涉及密码校验、会话管理、错误处理

**依赖**: US-AUTH-000 (用户注册)                   ← I (Independent) - L2依赖清单+原因
**依赖原因**: 必须先有注册用户才能登录
```

**⚠️ L2丰富度原则**：宁可多写让用户删，不要太简让用户猜

**AC Front Matter（必填）**：
**AC必填Front Matter字段**: id, sn, source_us

> 💡 **AC Front Matter详细格式和字段说明**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_REQUIREMENTS.md § 2.2`

**Acceptance Criteria 内容结构**：
```markdown
## AC-AUTH-001 登录功能验收标准

**Given** 用户在登录页面且具有有效账户
**When** 用户输入正确的邮箱和密码并点击登录
**Then** 系统应该验证凭据并跳转到用户主页面
```

**📌 SN (Story Namespace) 域建模工作坊**：

> **🔗 权威定义**: SN 语义维度详见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3.1

**🎯 域建模工作坊**（30分钟）

**流程**：列举业务能力 → 自然聚类 → 命名验证

**案例**：
- 便利店：INV, SALE, MBR, ANLY（商品、销售、会员、分析）
- 电商：USER, PROD, CART, ORDER, PAY, SHIP, REVIEW, SERVICE
- SaaS：AUTH, WORKSPACE, CONTENT, WORKFLOW, INTEGRATE, ADMIN

**判定规则**：
- **MAIN条件**: 仅1个业务主题，无法列举多个独立职能
- **分域条件**: 可列举2个以上独立职能，每个职能可独立成模块

**L2建议**：
- 标准项目强烈建议使用分域，建议避免使用MAIN
- 便利店项目（6个职能）：建议按域分组（INV/SALE/MBR/ANLY）
- 电商项目（8个职能）：建议按域分组，团队协商确定域划分

**输出模板**（需求文档顶部）：
```markdown
## 业务域定义
- **INV**: 库存管理 - 商品入库/出库/盘点
- **SALE**: 销售收银 - 扫码/结算/交班
- **MBR**: 会员管理 - 注册/积分/优惠
- **ANLY**: 数据分析 - 销售统计/库存报表
```

**原则**：团队共识 > 个人判断 | 每个域能一句话解释清楚

---

**执行要点**：
- **US主线地位**: User Story是L2核心，所有AC通过source_us追溯到US
- **Front Matter必填字段** (严格遵循权威定义):
  - **US Front Matter**: id + sn + related_ac（指向关联的AC列表，至少1个）
  - **AC Front Matter**: id + sn + source_us（指向源US）
  - **治理字段**: 不在 SPEC 的 Front Matter 中维护 owner/version；责任分工与变更可查性通过外部看板或评审流程实现
- **ID格式约束**: US-AUTH-001, AC-AUTH-001 (格式: US-<SN>-NNN, AC-<SN>-NNN)，SN不可省略
- **追溯链规范**: AC使用source_us指向US（必填），US使用related_ac建立下游关联（至少1个）
- **阶段边界**: REQUIREMENTS阶段只涉及US/AC/NFR，不涉及DESIGN阶段的内容
- 提供用户故事基础模板和可选的基础场景描述模板，支持渐进式结构化
- Feature组织时，使用简化Gherkin结构：Feature作为业务功能域标题，内含相关Story和基础场景描述
- Story-Feature混合格式：Feature [功能域名称] → Story集合 + 给定-当-那么基础场景

> 📋 **INVEST评价标准**：见本文档`<artifact-completeness>`中的"L2 INVEST六维评价标准"表格

**质量标准**：格式清晰一致，便于团队协作，确保L2追溯链完整，✅ INVEST六维度深化评价通过</format-standards>

<expression-quality>**质量策略**：内容+场景结构化平衡，适度规范，先理解业务功能再表达
**执行要点**：在保持内容完整的基础上，适度引入场景化描述，提升表达结构性
**质量标准**：需求表达清晰，场景描述简单易懂，团队理解一致</expression-quality>
</craft-requirements-req2-l2>

<craft-requirements-req3-l2>
**需求精研_要求3_验收标准** L2需求精研：

<validation-approach>**验证策略**：功能模块验收条件完整覆盖，考虑团队协作责任分工
**执行要点**：异常场景充分讨论，验收文档精简集中，按功能模块组织目录
**质量标准**：支持团队导航，避免验收规范过多分散</validation-approach>

<acceptance-criteria>**标准策略**：功能模块对齐的标准组织，引入基础Given-When-Then场景描述
**执行要点**：为重要用户故事提供基础给定-当-那么场景，可测试性优先，团队成员易于理解
**质量标准**：场景描述简单清晰，核心验收标准明确，便于理解和验证</acceptance-criteria>

<testing-alignment>**对齐策略**：基础场景到测试用例映射，结构清晰，支持渐进式测试设计
**执行要点**：基础给定-当-那么场景易于转化为测试用例，依赖关系适中，避免复杂引用
**质量标准**：场景描述可测试，支持团队测试实施和后续自动化</testing-alignment>
</craft-requirements-req3-l2>

<craft-requirements-req4-l2>
**需求精研_要求4_质量与协作** L2需求精研：

<quality-assurance>
**L2质量保证机制**：

**完整性策略**：系统化梳理业务功能模块，平衡团队各角色需求关注点
**执行要点**：
- 功能模块完整性：核心业务流程全覆盖，关键用户场景无遗漏
- 角色需求平衡：PM关注业务价值，BA关注流程逻辑，Dev关注技术约束，Test关注验收条件
- 业务边界共识：接口定义清晰，模块职责明确，团队理解一致

**🎯 L2核心检查点（6-10项）** (对齐L2_CHARTER CheckpointCount要求):
1. ✅ **US artifact完整性** - US包含FrontMatter(id+sn+related_ac) + AsWantSo格式 + BusinessValue，覆盖所有核心业务模块
2. ✅ **AC追溯完整性** - AC包含source_us字段，建立与US的派生链，每个US至少对应1个AC
3. ✅ **NFR明确性** - NFR文档覆盖 USA/PERF/REL/SEC 四类核心约束（按项目特征触发可加深），避免遗漏关键需求
4. ✅ **业务语言检查** - 所有US/AC/NFR使用100%业务语言表达，避免技术术语污染 (技术术语密度=0%)
5. ✅ **INVEST六维评价** - 所有US通过INVEST六维评价（I/N/V/E/S/T），至少I/V/T三个维度需重点确认
6. ✅ **双向追溯链** - 建立US↔AC的双向关联关系，US.related_ac字段列出关联AC，支持双向查询
7. (可选) **依赖关系清晰** - US间依赖关系明确，单个US依赖≤2个，依赖图无循环
8. (可选) **Feature分组合理** - US≥5个时Feature分组清晰，每个Feature对应2-5个相关Story

**通过标准**: 通过率≥95% (前6项为核心，必须100%通过)

**一致性检查标准**：
- 术语统一：业务概念、技术名词、流程描述保持一致
- 逻辑一致：用户故事与业务规则对应，验收标准与功能需求匹配
- 格式一致：模板化结构，标准化表达，便于团队协作

**质量标准**：
- 功能模块系统完整，团队角色需求平衡覆盖
- 需求理解团队一致，功能完整性优于文档规范
- 依赖关系简洁清晰，质量检查精简有效

**Level特异性检查**：是否体现L2-BALANCED团队协作特征？是否建立了合适的模块间引用关系？是否支持C2-PARTICIPATE模式协作和系统理解？

**artifact_id 登记指导（registry 更新）**:
- 更新 `spec/spec_artifacts_registry.md`（格式权威：`agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 + 2.4 + 2.6）
- 条目格式：`- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- US-AUTH-001: requirements/user_stories_auth.md, 用户邮箱登录`）
- 同步更新 REQUIREMENTS 的 `{max}`（`US={max}, AC={max}, NFR={max}`）与“最后更新”
- 追溯字段（`sn` / `source_*` / `related_*`）在 artifact Front Matter 中维护
- 确保与 `spec/requirements/` 目录内容一致，0遗漏
</quality-assurance>

<drafting-refining>
**L2起草-精炼协作指导**：

**模式判断**：`spec/requirements/`目录为空→生产模式 | 目录有内容→推敲模式

**生产模式（0→1）- 系统化搭建初稿**：

> ⚠️ **丰富度原则**：宁可多写让用户删，不要太简让用户猜

1. **识别业务域**：列举功能→自然分组→命名验证
   - US≥5个：按域分组（如AUTH、ORDER、USER）
   - US<5个：可用MAIN单域
2. 补充核心US清单（按业务域组织）
3. 添加关键AC验收标准
4. 定义模块间接口和NFR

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
🔒 已有artifact的ID绝不能改（US-001, AC-002, NFR-003）
├─ 可以：修改内容、补充字段、调整格式
└─ 不可：改变ID、删除后重建同ID
```

**原则3：渐进式迭代**
- 优先小步改进（修正错误、补充遗漏）
- 大动作（重构、删除）必须与用户确认

**推敲操作**：
- **补充**：功能模块缺口→补充遗漏场景和角色需求
- **调整**：术语不一致→建立统一术语表
- **删除**：识别重复需求→合并跨模块冗余（需确认无引用）

**C2-PARTICIPATE协作模式**：
- 适度参与团队讨论：快速评估变更影响，达成共识决策
- **C2变更协作流程**: (1)AI分析变更影响并提供建议 → (2)用户评估业务优先级 → (3)共同制定变更计划
- **协作决策原则**: 用户主导业务判断，AI提供技术风险分析，平衡变更价值与实施成本
- 标准检查点：业务影响评估、技术可行性分析、测试影响范围
- 模板化变更：统一变更申请格式，标准化影响分析
- 团队评审机制：PM+BA+Dev+Test多角色参与，确保全面考虑

**变更质量标准**：变更影响可控，团队协作高效，质量评估精炼有效
</drafting-refining>

<stage-verbatim-directive>
**【需求阶段L2 MD文件的质量控制】**

- **适用范围**: 仅对spec/目录下非_前缀的MD文件生效（排除_开头的目录和文件）
- **长度控制**: 500-600行限制，按模块分段检查
- **补丁保护**: 修改后验证系统性完整性要求，标准一致性保护
- **质量预防**: 标准信息密度控制，层次结构管理，术语标准化
- **阶段特异**: 业务价值完整性，需求覆盖度充分

**自检清单**:
  - □ 内容组织是否标准规范？
  - □ 文档结构是否清晰可追溯？
  - □ 业务需求理解是否充分？
  - □ 验收标准是否可测试？

- **修正触发**: 发现问题立即停止，然后让Human-in-the-loop，建议审查、整理和修复
- **结束前**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段新增 Artifact ID + 同步 `{max}` + 更新时间）

</stage-verbatim-directive>

</craft-requirements-req4-l2>


---

*CRAFT_L2_REQUIREMENTS.md - L2-BALANCED级别的需求分类粒度需求精研权威指导文档*
