# CRAFT_L1_REQUIREMENTS 需求精研指导文档

> 🎯 **系统执行指令**: 需求收集分析场景→REQUIREMENTS阶段需求工作充实引导(L1)，快速交付导向
> 📊 **核心聚焦**: 需求收集工作充实指导 - 业务理解深化→需求挖掘全面→设计质量提升
> 📁 **级别特征**: L1-STREAMLINED (3个核心artifact类型，平面结构，轻量快速，快速迭代偏好，适用于任意规模团队)
> 🔧 **协作模式**: C1-CONFIRM模式("你看着办") - 系统提供思考框架→用户主导需求判断→快速确认执行
> ⚡ **体系定位**: 创意激发者，支撑脚手架生产+后期推敲，验收标准由spec_stage_constraints定义
> 🏗️ **文档架构**: MD+XML混合设计，核心指导内容全部封装在XML标记内，实现LLM精确提取和Level间无缝切换
>
> 🔗 **AICodingAgent文件引用**:
> - **ACA宪法**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` - 不变量与契约定义 (I1-I4, C1-C3, PDCA)
> - **L1宪章**: `agentic_spec/SPEC_ACA_L1_CHARTER.md` - L1质量标准 (4-6检查点, 通过率≥95%, 单层追溯)
> - ⭐ **Artifact 信息查询**: `spec/spec_artifacts_registry.md`（ID→相对路径→标题；追溯字段在 artifact Front Matter）

## 📋 L1-STREAMLINED 特征说明

**定位**: 快速迭代偏好，最小化约束

**核心特征**:
- **流程**: 线性流程，非核心环节合并/简化，快速可用优于完美
- **验证**: MVP价值优先，最小化验证点，基本功能可用即可
- **组织**: 3个artifact类型支持灵活文件组织（可合并、可拆分）
- **追溯**: 简单单向追溯 (US → AC)
  - 📖 **追溯链方向约定**: 使用派生方向表述（Parent→Child），验收线 US→AC，详见 `SPEC_ACA_CORE_PRINCIPLES.md` I4-DependencyChainIntegrity
- **协作**: C1-CONFIRM模式，AI主导决策框架

> 💡 **重要澄清**: artifact类型（User Story/Acceptance Criteria/NFR）是标准的，具体如何承载这些类型的文件组织形式是灵活的。可以用1个文件、2个文件或多个文件，取决于内容规模。关键是确保这3个artifact类型的质量标准被遵循。

<craft-requirements-req1-l1>

**需求精研_要求1_文档体系** L1需求精研：

<document-organization>

> **⭐ 权威来源**:
> - Artifact类型定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6
> - L1支持的Artifact列表见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` Section 3.2
> - 📁 **Artifact Host File（制品宿主文件）命名约束**: `[placeholder_file]` → `snake_case` 文件名的映射完全遵循 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8；拆分多文件仅允许追加有语义的 `_[scope_token]` 后缀保持族名一致（例如 `_auth`/`_mobile`）；禁止 `_partN`；禁止用 artifact ID 命名宿主文件（如 `US-MAIN-001.md`/`AC-MAIN-001.md`/`NFR-PERF-001.md`）

**📋 受众定位约束**（REQUIREMENTS阶段质量标准）：
- **主要读者**: PM/BA/客户（业务背景，无技术假设）
- **语言要求**: 100%业务语言，绝对避免技术术语
- **可读性标准**: 任何非技术背景人员都能理解文档内容
- **L1快速偏好**: 最小化文档复杂度，快速迭代优先

**🚫 严格禁止的技术术语**：
- 技术实现细节（数据库、API、前后端、服务器）
- 技术指标（响应时间<1s、性能参数、吞吐量）
- 技术术语（CRUD、Token、登录态、JWT、接口、认证）
- 框架名称（React、Vue、Node.js、Express）
- 技术格式（JSON、HTTP、REST、请求/响应）
- **过程式代码**（函数调用、执行步骤、控制流程） ← ⚠️ 硬性约束

**✅ 推荐的业务语言**：
- 业务功能（用户可以登录、查看任务、添加信息）
- 业务流程（用户输入信息后看到确认消息）
- 业务概念（界面、系统、信息、状态）
- 业务价值（提高效率、方便管理、节省时间）

**技术术语密度 = 0%**（REQUIREMENTS阶段硬性要求）

### 🎯 L1层级的核心Artifact类型

L1-REQUIREMENTS支持**3个核心Artifact类型**（完整定义见权威来源）：
1. **User Story（US）** - 角色功能价值表达
2. **Acceptance Criteria（AC）** - 验收标准和测试场景
3. **Non-Functional Requirements（NFR）** - 非功能约束

⚠️ **封闭性约束**: L1-STREAMLINED REQUIREMENTS **仅支持上述3个artifact类型** (US/AC/NFR)，
**禁止自定义新的artifact类型**（如TASK/EPIC/FEATURE/STORY/REQ等）。
未在 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` 中定义的artifact类型
无法被框架识别和追溯，将成为信息孤岛。

**禁止示例**:
- ❌ TASK-AUTH-001 (任务管理，应该用US来表达)
- ❌ EPIC-AUTH-001 (史诗故事，应该拆分为多个US)
- ❌ FEATURE-AUTH-001 (功能需求，应该用US表达)
- ❌ REQ-AUTH-001 (需求，应该用US/AC/NFR)
- ❌ BR-AUTH-001 (业务需求，应该用US)

**权威来源**: 完整artifact类型清单见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` Section 3.2

### 🎯 L1文件组织（推荐）

```
requirements/
├── [user_stories_file]               # US维度：至少1个文件
├── [acceptance_criteria_file]        # AC维度：至少1个文件
└── [non_functional_requirements_file] # NFR维度：可选
```

**L1原则**：3个artifact类型维度，每个维度至少1个文件，US≥5个时可按域拆分

## 🔗 内容深度参考

**权威来源**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md`

**详细要求**: 文档创建时AI会Read该AUTHORITY文件并识别REQUIREMENTS阶段需要的artifact（US (User Story)、AC (Acceptance Criteria)、NFR (Non-Functional Requirements)），获取完整的artifact内容规范。

</document-organization>

<directory-hierarchy>

**L1目录结构**：
```
spec/
├── spec_variables.md                  # 框架维护
├── spec_artifacts_registry.md         # 框架维护
└── requirements/
    ├── [user_stories_file]            # US维度
    ├── [acceptance_criteria_file]     # AC维度
    └── [non_functional_requirements_file] # NFR维度（可选）
```

**L1特点**：专注业务内容，框架自动处理元数据，3个维度各自独立文件管理
</directory-hierarchy>

<categorization-granularity>
**分类策略**：按artifact类型（US/AC/NFR）独立管理，US≥5个时按业务域分组

**📋 生产次序**：US → AC → NFR（可选）

**执行要点**：PM/BA主导，业务语言表达，追溯链完整（AC.source_us指向US）

**SN护栏**：
- SN 是业务域分类桶，不是项目大桶
- 每个 SN 必须写清覆盖范围 + 排除范围，并登记到 SN 注册表（`spec/spec_artifacts_registry.md`）
- 允许单故事 SN；新增故事若不匹配现有 SN 必须新增 SN（禁止复用大桶）
- 禁止使用“等/全功能/相关”等模糊表述作为范围描述
- 若混杂多角色/多流程/多业务域，必须拆分 SN
- L1 可用一句话极简说明边界，但必须可被第三方理解
- 仅适用于业务域 SN；NFR 的 SN=约束类型不受此护栏约束
</categorization-granularity>

<interconnection-complexity>
**策略定位**：基础分类文档间保持独立，通过ID追溯链关联，避免复杂交叉引用

**🔗 L1追溯链关系**：
- AC必须有source_us字段，指向现存的US（格式：US-<SN>-NNN）
- AC的sn必须与source_us的SN一致（例如AC-AUTH-005对应US-AUTH-xxx）
- 所有AC都能追溯回对应的US，无孤立AC
</interconnection-complexity>

<artifact-completeness>

> 🔗 **权威定义**: 完整Artifact定义见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6

**策略定位**：每个分类保持核心内容，避免冗余
**需求精研指导**：每个文档控制篇幅，核心信息突出，重点关注需求收集工作充实度：核心用户识别是否全面、业务痛点理解是否深入、验收标准是否可测试
**质量标准**：内容扎实比格式完美更重要，宁可内容扎实文档简单，也不要格式完美内容空洞

**L1内容充实度指导**:

**User Story重点检查**:
- Front Matter必须：id（US-<SN>-NNN） + sn（业务域标识）
- As-Want-So三段完整：As a + I want + So that
- **原子性**：一个US只对应一个可验收成果（允许必要步骤，但不得形成第二成果）；出现多角色/多价值/多验收边界即需拆分为多个US
- **示例参考**：`AGENTIC_SPEC_FORGE/spec_stage_skill/requirements/user-story-granularity/SKILL.md`（交付视角）
- 业务价值清晰：能一句话说明价值
- **INVEST六维度**: 所有US必须覆盖 I/N/V/E/S/T 六个维度（见后续format-standards部分的评价标准表格）

**Acceptance Criteria重点检查**:
- Front Matter必须：id（AC-<SN>-NNN） + sn（与US一致） + source_us（指向US）
- Given-When-Then三段必须完整且具体可判定
- 避免模糊表达（如"系统工作"），需具体可观察结果

**NFR命名与分类**:
- Front Matter必须：id（NFR-<SN>-NNN）+ sn（约束类型标识）
- **SN语义特殊**: NFR的SN表示**约束类型**（L1默认聚焦USA/PERF），而非业务域（如AUTH/PAY）
- **约束类型定义**: 详见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3.3

**NFR重点检查**:
- 约束分类清晰: L1 仅关注 **USA（可用性/易用性/交互体验）** 与 **PERF（用户感知性能）**
- 描述明确: 用业务语言表达具体约束要求
- 可衡量: 如写 PERF，允许用“用户感知”的口径表达（不强制工程化指标）

**业务语言强制要求**：
- 每个需求描述推荐用业务语言表达
- 技术实现方式建议避免出现在需求文档中
- PM/BA/客户可读性是优先质量标准
</artifact-completeness>

<formalization-level>

**形式化策略**：简洁模板，标准格式，保持结构清晰但避免复杂化

**执行要点**：
- 统一模板和标题规范，Markdown自由格式
- 核心执行技巧：业务理解→验收定义→边缘考虑→质量门禁
- C1-CONFIRM模式："你看着办"，AI提供框架，用户快速确认

**质量标准**：格式简单完整，3个核心文档，平面结构，便于快速执行

**⭐ Artifact ID分配**: 保持现有artifact ID不变(确保引用完整性)，仅对新增artifact扫描宿主文件同PREFIX+SN，取max序号+1分配新ID
</formalization-level>

</craft-requirements-req1-l1>

<craft-requirements-req2-l1>
**需求精研_要求2_需求格式** L1需求精研：

<requirement-structure>**组织策略**：User Story为业务需求基础，角色功能优先

**🎯 主线组织：User Story业务需求**：
- 按业务功能分组(3-5个核心业务域)
- 每个US使用As-Want-So格式，表达角色需求和业务价值
- 保持用户故事的独立性和完整性
- 平面结构，无复杂层次嵌套

**执行要点**：
- 优先思考"什么角色需要什么功能"(User Story - 平易近人的业务需求基础层)
- 使用业务语言，避免技术术语，PM/BA主导
- 支持向后续阶段传递：User Story → AC验收 → VS设计(DESIGN) → BDD场景(VERIFICATION)

**方法论基础**：
- 角色功能模式(User Story驱动)
- 业务价值优先，避免技术化
- 支持BDD场景映射和测试驱动开发

**质量标准**：
- 核心角色识别完整(3-5个)
- 每个US的业务价值明确
- US与AC对应关系清晰
- 确保需求覆盖全面，业务链路完整</requirement-structure>

<format-standards>

**格式策略**：User Story为主格式，Acceptance Criteria作为验收标准，快速业务需求描述

## ⚠️ L1 User Story 强制要素

**每个US必须包含以下要素（1-4必填，5-6可选）：**

| # | 要素 | INVEST | 格式要求 | 示例 |
|---|------|--------|----------|------|
| 1 | **Front Matter** | - | `id: US-<SN>-NNN` + `sn: <SN>` | `id: US-STUDY-001`, `sn: STUDY` |
| 2 | **业务背景** | N | 至少2-3句，复杂需求要多描述 | "用户需要..." |
| 3 | **As-Want-So** | V | 三段完整，So that表达价值 | As a...I want...So that... |
| 4 | **初步验收要点** | T | bullet list，具体可判定 | - 能输入...；- 能看到... |
| 5 | **规模**（可选） | E+S | S/M/L 标识 | `规模: S` |
| 6 | **依赖**（可选） | I | 无 或 US-XXX | `依赖: 无` |

## ⚠️ L1 Acceptance Criteria 强制要素

| # | 要素 | 格式要求 | 示例 |
|---|------|----------|------|
| 1 | **Front Matter** | `id` + `sn` + `source_us` | `id: AC-STUDY-001`, `sn: STUDY`, `source_us: US-STUDY-001` |
| 2 | **Given-When-Then** | 三段完整，具体可判定 | Given...When...Then... |

---

**🎯 L1核心格式：User Story标准（INVEST驱动）**：

> **核心原则**: L1必须覆盖INVEST六维度，但用最轻量的形式
> **参考**: INVEST框架详见 `../_docs_authoring_guides/CRAFT_STAGE_1_REQUIREMENTS_PRINCIPLES.md` 维度6

**Front Matter必填字段**: id, sn

> 💡 **US Front Matter详细格式和字段说明**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md § 2.1`

**User Story 完整结构（INVEST六维度）**：
```markdown
### US-STUDY-001: 创建学习计划

---
id: US-STUDY-001
sn: STUDY
---

**业务背景**：                                    ← N (Negotiable)
用户在开始学习新技能时，往往缺乏系统规划，导致学习零散、
目标模糊。需要帮助用户明确学习目标和时间规划。

**As a** 个人学习者
**I want** 创建新的学习计划并设置学习目标和时间周期
**So that** 能够系统化规划学习路径，提高学习效率    ← V (Valuable)

**初步验收要点**：                                ← T (Testable)
- 能输入计划名称和描述
- 能设置开始和结束日期
- 能定义至少1个学习目标
- 创建成功后在列表中可见

**规模**: S                                       ← E+S (Estimable+Small)
**依赖**: 无                                      ← I (Independent)
```

**⚠️ 丰富度原则**：宁可多写让用户删，不要太简让用户猜

> 📋 **强制要素清单**：见本文档开头"L1 User Story 强制要素"表格

**简化版（极小故事可用）**：
```markdown
### US-MAIN-001: 用户登录

---
id: US-MAIN-001
sn: MAIN
---

**业务背景**：用户需要安全访问自己的账户数据。

**As a** 注册用户
**I want** 输入用户名密码后进入系统
**So that** 安全访问我的账户和使用应用功能

**初步验收要点**：
- 正确凭证可登录
- 错误凭证提示失败
- 登录后跳转主界面

**规模**: S | **依赖**: 无
```

**📌 SN (Story Namespace) 快速分类指导**：

> **🔗 权威定义**: SN 语义维度详见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.3.1

**🎯 快速域分类**（5分钟）

**方法**：列举功能 → 自然分组 → 命名验证

**案例**：
- 个人博客 → MAIN（单主题）
- 便利店 → INV, SALE, MBR, ANLY（商品、销售、会员、分析）
- 电商 → USER, PROD, ORDER, PAY, CART, REVIEW

**判定规则**：
- **MAIN条件**: 仅1个业务主题，无法列举多个独立职能
- **分域条件**: 可列举2个以上独立职能，每个职能可独立成模块

**L1建议**：
- 快速项目优先使用分域，简单项目可用MAIN
- 便利店项目（6个职能）：建议分域，可根据项目范围调整
- 电商项目（6个职能）：建议分域，可根据项目范围调整

**检查**：每个域能一句话解释清楚吗？

---

**📋 补充格式：Acceptance Criteria（验收标准）**：

**Front Matter（必填）**：
**AC必填Front Matter字段**: id, sn, source_us

> 💡 **AC Front Matter详细格式和字段说明**: 见 `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md § 2.2`

**Acceptance Criteria 内容结构**：
```markdown
## AC-MAIN-005: 登录成功验收

**Given** 用户已注册且账号密码正确
**When** 用户输入用户名密码并点击登录
**Then** 用户成功进入系统主界面
```

**执行要点**：
- User Story优先，描述角色需求和业务价值
- AC必须派生自US（使用source_us字段）
- 支持BDD场景映射，便于后续VERIFICATION阶段转换
- 保持格式简洁，避免过度复杂化

**⭐ L1 INVEST评价标准**（6维度必须全覆盖）：

| 维度 | 英文 | L1轻量要求 | 检查项 |
|-----|------|----------|--------|
| **I** | Independent | 故事相对独立 | □ 依赖≤2个且有清晰说明 |
| **N** | Negotiable | 描述清晰但不过度规定细节 | □ 可在开发前与团队协商 |
| **V** | Valuable | So that表达清晰的业务价值 | □ 一句话能说明价值 |
| **E** | Estimable | 规模标识S/M/L | □ 团队能估算工作量 |
| **S** | Small | 规模不超过M | □ 可在1个Sprint内完成 |
| **T** | Testable | AC清晰，Given-When-Then可验证 | □ 验收标准具体可判定 |

**评价规则**: 所有6个维度100%覆盖 = 通过
**L1特点**: 轻量形式（相比L2/L3），但维度不可缺
</format-standards>

<expression-quality>**质量策略**：内容完整性优先，格式从简，专注需求本质
**执行要点**：用简单自然的语言描述需求，避免复杂格式要求，突出需求收集完整性
**质量标准**：需求表达清晰易懂，内容充实准确，格式简单实用</expression-quality>

</craft-requirements-req2-l1>

<craft-requirements-req3-l1>

**需求精研_要求3_验收标准** L1需求精研：

<validation-approach>

**验证策略**：每个US都有明确可验证的AC标准，覆盖正常和异常场景
**执行要点**：验收文档精简集中，简单目录结构，组织扁平避免层级（AC支持BDD场景映射的结构化表达）
**质量标准**：验证方法明确，便于查找和执行
</validation-approach>

<acceptance-criteria>**标准策略**：功能点简单分组，用简单描述性语言表达验收要求，可测试性优先
**执行要点**：验收条件用自然语言具体描述，易于理解和验证，覆盖主要功能和关键场景
**质量标准**：描述清晰具体，核心验收要求明确，便于理解和验证</acceptance-criteria>

<testing-alignment>

**对齐策略**：US → AC（1对多），AC.source_us指向US，支持BDD场景映射

**L1追溯链**：`US-XXX-001 → AC-XXX-001, AC-XXX-002`（source_us字段建立派生关系）
</testing-alignment>

</craft-requirements-req3-l1>

<craft-requirements-req4-l1>
**需求精研_要求4_质量与协作** L1需求精研：

<quality-assurance>
**L1质量保证机制**：

**完整性策略**：全面识别用户角色，周全考虑业务场景，清晰需求边界
**执行要点**：质量文档精简控制，检查清单简单结构，组织扁平便于检查

**🎯 L1核心检查点（4-6项）** (对齐L1_CHARTER CheckpointCount要求):
1. ✅ **US artifact完整性** - US包含FrontMatter(id+sn) + AsWantSo格式 + BusinessValue，覆盖所有核心角色和功能
2. ✅ **AC追溯完整性** - AC包含source_us字段，建立与US的派生链，覆盖关键验收场景
3. ✅ **NFR明确性** - NFR文档聚焦 **USA（交互体验）** 与（可选）**PERF（用户感知性能）**，避免引入安全/合规等重约束
4. ✅ **业务语言检查** - 所有US/AC/NFR使用业务语言表达，避免技术术语污染 (技术术语密度=0%)
5. (可选) **追溯链完整性** - 所有US都有对应AC验收，避免验收缺漏
6. (可选) **用户需求覆盖** - 核心用户角色和业务场景识别完整，无明显需求遗漏

**通过标准**: 通过率≥95% (前4项为核心，必须100%通过)

**一致性检查标准**：
- 基础分类覆盖核心质量要素，充实度优先
- 内容扎实重于格式，实用可行重于全面
- 依赖关系最小化，检查清单简洁

**质量标准**：关注核心质量要求，避免规范过多复杂
**ID规范建议**：推荐每个User Story包含Front Matter，包括id字段（格式：US-<SN>-NNN，如US-MAIN-001）和sn字段，作为全流程追溯基准
**SN说明**：Story Namespace业务域标识，单域项目可用MAIN或CORE，多域项目按业务划分（如AUTH, PAY等）

**artifact_id 登记指导（registry 更新）**:
- 更新 `spec/spec_artifacts_registry.md`（格式权威：`agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 + 2.4 + 2.6）
- 条目格式：`- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- US-AUTH-001: requirements/user_stories_auth.md, 用户邮箱登录`）
- 同步更新 REQUIREMENTS 的 `{max}`（`US={max}, AC={max}, NFR={max}`）与“最后更新”
- 追溯字段（`sn` / `source_*` / `related_*`）在 artifact Front Matter 中维护
- 确保与 `spec/requirements/` 目录内容一致，0遗漏
</quality-assurance>

<drafting-refining>
**L1起草-精炼协作指导**：

**模式判断**：`spec/requirements/`目录为空→生产模式 | 目录有内容→推敲模式

**生产模式（0→1）- 快速搭建初稿**：

> ⚠️ **丰富度原则**：宁可多写让用户删，不要太简让用户猜

1. **识别业务域**：列举功能→自然分组→命名验证
   - US≥5个：按域分组（如AUTH、ORDER、USER）
   - US<5个：可用MAIN单域
2. **撰写US清单**（角色+需求+价值）：
   - 每个US的As-Want-So完整表达
   - 业务价值清晰可感知
   - **避免过度简短**：让用户能理解你捕捉到了需求本质
3. **补充关键场景描述**：
   - 正常流程 + 异常处理（登录失败、权限不足等）
   - 边界条件识别
4. **添加AC验收条件**：
   - Given-When-Then具体可判定
   - 覆盖主要成功场景
5. **补充基本NFR约束**（如有）

**推敲模式（1→N）- 在尊重已有基础上改进**：

> ⚠️ 核心原则：推敲≠重写，而是渐进改进

**三条原则**：
1. **DRY**：添加前先搜索`spec/spec_artifacts_registry.md`，找到类似→扩展现有
2. **SN-ID不可变**：已有artifact的ID绝不能改（US-001, AC-002）
3. **渐进式**：优先小步改进，大动作需与用户确认

**推敲操作**：
- **补充**：发现遗漏场景→补充缺失US/AC
- **调整**：术语不一致→统一业务语言表达
- **删除**：识别重复需求→合并冗余内容（需确认无引用）

**C1-CONFIRM协作模式**：
- 单检查点快速确认工作充实度
- 基础Markdown格式，确认机制简单
- 核心检查点明确，重点确保需求收集充实度
</drafting-refining>

<stage-verbatim-directive>
**【需求阶段L1 MD文件的质量控制】**

- **适用范围**: 仅对spec/目录下非_前缀的MD文件生效（排除_开头的目录和文件）
- **长度控制**: 400-500行限制，超出按模块拆分
- **补丁保护**: 修改后检查基础完整性要求，核心一致性保护
- **质量预防**: 基础信息密度监控，结构清晰保持，术语统一验证
- **阶段特异**: 业务价值完整性，需求覆盖度充分

**自检清单**:
  - □ 内容组织是否简洁清晰？
  - □ 文档结构是否便于快速理解？
  - □ 业务需求理解是否充分？
  - □ 验收标准是否可测试？

- **修正触发**: 发现问题立即停止，然后让Human-in-the-loop，建议审查、整理和修复
- **结束前**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段新增 Artifact ID + 同步 `{max}` + 更新时间）

</stage-verbatim-directive>

</craft-requirements-req4-l1>

---

*CRAFT_L1_REQUIREMENTS.md - L1-STREAMLINED级别的需求分类粒度需求精研权威指导文档*
