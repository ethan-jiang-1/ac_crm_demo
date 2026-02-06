# CRAFT_L1_VERIFICATION - 验证规范指导

⚠️ **文档定位**: 这是规范指导（NOT代码实施本身）

⚠️ **Verification 阶段语义**:
> **Verification 阶段是 Plan-only：定义"可验证的交付口径"**，必须覆盖 `STRUCT/AICTXT/GOAL/SC`；
> **编码/运行/真实测试在 Session 4 执行**。

> 级别特征: L1-STREAMLINED (4 artifacts: STRUCT, AICTXT, GOAL, SC)
> 协作模式: C1-CONFIRM
> 权威依据: `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` + `CRAFT_XML_MARKS.md`
>
> 🔗 **AICodingAgent文件引用**:
> - **ACA宪法**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` - 不变量与契约定义 (I1-I4, C1-C3, PDCA)
> - **L1宪章**: `../agentic_spec/SPEC_ACA_L1_CHARTER.md` - L1质量标准 (4-6检查点, 通过率≥95%, 单层追溯)
> - ⭐ **Artifact 信息查询**: `spec/spec_artifacts_registry.md`（ID→相对路径→标题；追溯字段在 artifact Front Matter）

⚠️ **封闭性约束**: L1-STREAMLINED VERIFICATION **仅支持上述4个artifact类型** (STRUCT/AICTXT/GOAL/SC)，
**禁止自定义新的artifact类型**（如CODE/TEST/DOC/TASK等）。
未在 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` 中定义的artifact类型
无法被框架识别和追溯。

**禁止示例**:
- ❌ CODE-AUTH-001 (代码文件，应该用GOAL描述目标)
- ❌ TEST-AUTH-001 (测试文件，应该用SC描述场景)
- ❌ DOC-AUTH-001 (文档，应该用STRUCT/AICTXT描述)
- ❌ IMP-AUTH-001 (实现，应该用GOAL/SC)

**权威来源**: 完整artifact类型清单见 `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md` Section 3.2

本文档是L1级别的验证规范指导，用于指导如何规划和组织TDD验证。核心约定包括必需的artifact类型、目录结构建议、任务分解原则、质量标准。

---

<craft-verification-req1-l1>

**验证精策_要求1_文档体系** L1验证精策：

<document-organization>
> **⭐ 权威规范**:
> 以下为L1-VERIFICATION阶段的标准维度定义和文档组织指引，遵循项目artifact命名规范

**📁 Artifact Host File（制品宿主文件）命名约束**: `[placeholder_file]` → `snake_case` 文件名的映射完全遵循 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8；拆分多文件仅允许追加有语义的 `_[scope_token]` 后缀保持族名一致（例如 `_auth`/`_mobile`）；禁止 `_partN`；禁止用 artifact ID 命名宿主文件（如 `STRUCT-*.md` / `AICTXT-*.md` / `GOAL-*.md` / `SC-*.md`）
**颗粒度护栏**：每个 slice_dir 只对应一个 VS 切片（与 VS 切法一致）。
VS 必须表达**单一可交付结果**（完成边界清晰）；
若 GOAL/SC 出现多成功结果/多入口形态，判定 VS 粒度错误，必须回到 VS 拆分后再同步。

**📋 受众定位约束**（VERIFICATION阶段质量标准）：
- **主要读者**: 开发者（技术专业人员）
- **语言要求**: 可使用技术语言，但必须保留业务上下文
- **可读性标准**: 开发者能看懂技术实现，也能理解业务意图

**✅ 允许的技术内容**：
- 技术实现细节（TDD策略、测试框架、代码结构）
- 技术指标（代码覆盖率、性能标准、响应时间）
- 开发工具和命令（npm、测试命令、构建脚本）
- 技术术语和专业概念

**🔴 强制要求**：
- 每个技术决策必须说明业务理由
- 测试场景必须关联业务功能
- 技术指标必须解释业务价值

**❌ 禁止项**：
- **实现代码与可执行脚本示例**（函数/类/SQL/大段命令流水线等） ← ⚠️ 硬性约束
- 纯技术术语堆砌，无业务上下文
- 技术细节不说明"为什么这样做"
- 脱离业务价值的技术炫技

**✅ 容许项**：
- **声明式代码**（测试配置、数据模型、接口声明） ← 允许使用
- **单行命令入口**（运行测试/构建/格式化等；不得包含复杂脚本或敏感信息） ← 允许使用

**技术术语密度 ≤ 40%**（VERIFICATION阶段约束）

🎯 **核心维度特征**（应当遵循）：
L1应当体现"快速简洁，独立关联"的本质特征
- **复杂度控制**：最小化依赖，独立文档设计，基础TDD实施组织
- **协作特征**：支持C1-CONFIRM模式("你看着办")，快速原型测试优先
- **质量标准**：MVP测试价值优先，用测试指导开发，避免过度TDD管理

## 🌐 行业标准对照（可选阅读）

> **💡 专业知识补充**:
> L1-STREAMLINED虽然聚焦快速原型，但也遵循行业标准TDD实践：
> - **Test Pyramid（测试金字塔）**: 建议遵循70/20/10比例（70%单元测试 + 20%集成测试 + 10%端到端测试）
> - **Red-Green-Refactor**: 标准TDD循环，先写失败测试→最简实现→优化代码
> - **BDD (Given-When-Then)**: 行为驱动开发标准格式，确保测试场景业务可读
> - **End-to-End Traceability**: US→VS→(SC+GOAL) 简单追溯链，保证需求到测试的完整追溯

📋 **实施方案规范**（L1约定，须严格遵守）：
**⭐ L1-STREAMLINED 验证文档组织架构 - 创建verification时的核心指导**：
```
verification/                     # TDD粒度决策+项目规划根目录（独立文档少量关联）
├── [project_structure_file]         # 🆕 项目目录结构：定义代码、测试、资源的组织结构
├── [aictxt_file]              # TDD粒度决策：unit/integration/e2e分配策略（含实施顺序章节）
├── <slice_id_1>/                # GOAL/SC 默认按 VS 切片组织（与 VS 切法一致；1 dir ↔ 1 GOAL+SC）
│   ├── goal.md                     # [goal_file]（固定文件名；1 file ↔ 1 GOAL）
│   └── sc.md                       # [scenario_collection_file]（固定文件名；Scenario Collection）
└── <slice_id_2>/                # ...（与 VS_NEW 数量一致）
    ├── goal.md
    └── sc.md
```

> 🚨 **强制**: `spec/verification/[slice_id]/` 数量必须等于 `VS_NEW`（仅当前新增 slice；归档 slice 不再生产）  
> - `VS_CURRENT` = `spec/spec_artifacts_registry.md` DESIGN 区 VS 条目 ID 集合  
> - `VS_ARCHIVED` = 所有 `spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md` 的 DESIGN VS 条目 ID 集合  
> - `VS_NEW = VS_CURRENT - VS_ARCHIVED`  
> - 若存在归档目录但缺失 `registry_snapshot.md` → 先 HITL 再继续（约束层视为 FAIL）  
> 每个 slice_dir 必须含非空 `goal.md` + `sc.md`；禁止空目录占位。
> - **Fail-Closed**：若 `|slice_dir| != |VS_NEW|`，必须中止并补齐；不得进入下一任务。

- **标题要求**: 每个 `spec/verification/[slice_id]/sc.md` 的 H2 标题必须包含 `Scenario Collection`（例如：`## Scenario Collection - <name>`）
   - `slice_id` 命名与语义：见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8.3
   - `slice_id` **必须可读且不得过短**：`sn_nnn_action_object[_qualifier]`，
     `name_token` ≥ 2 个语义词；拒绝 `auth_001`/`login`/`feat1` 这类短或含义模糊命名
   - 若已有目录名为 `vs_*`，以目录名作为 `slice_id` 回填；禁止改目录名
- 归档目录 `spec/_verification_archive_<ARCHIVE_KEY>/` 只读，不参与本阶段生产（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。

**文档组织要求**：适量核心文档（参考范围3-5个），具体数量取决于维度覆盖需要
**策略定位**：每个独立文档对应核心TDD实施关注点
**验证精策指导**：4个核心文件精简为主，平面结构便于快速导航，开发指导为主，包含[project_structure_file]、[aictxt_file] 两个文档 和 位于不同slice_dir下的[scenario_collection_file]、[goal_file] 文档
**开发导向**：每个文档都是"TDD粒度决策+项目规划的指导框架"，价值分配：BDD场景(50%精力) + TDD粒度决策(30%精力) + 项目验证(20%精力)，重点是"确定unit/integration/e2e测试分配策略并转化为项目实现路径规划"而非单纯测试管理
**质量标准**：文档组织最优化，TDD组织最清晰，避免过度复杂结构
**灵活性说明**：不新增宿主文件；额外说明以章节方式嵌入上述 4 个宿主文件
**多角色协作约束**：L1-STREAMLINED验证精策策略重点确保PM/Dev/Test能够快速理解TDD意图，减少沟通成本，避免复杂TDD术语，采用直观的实施表达便于快速决策和执行，优先体现快速原型测试价值和MVP场景，TDD策略服务于快速交付目标，重点使用PM和Dev都能理解的简洁术语，确保独立文档关联复杂度控制清晰可执行

**📋 文档生产次序**：[project_structure_file] → [aictxt_file] → [scenario_collection_file] → [goal_file]
**次序原因**：目录结构先定义（TDD策略依赖测试文件位置）→ AICTXT固化TDD/Mapping → 按 VS 切片先产出SC（Scenario Collection；写 primary_us/source_us；source_vs 可选）→ 再产出GOAL（写 primary_us/source_us/sc_ref；source_vs 可选）

### 📂 文件组织方式

**基础结构** (L1推荐):
```
project_root/
├── spec/verification/
│   ├── [project_structure_file]    # 项目目录结构
│   ├── [aictxt_file]         # TDD策略（含实施顺序）
│   ├── <slice_id_1>/      # GOAL/SC 按 VS 切片组织（与 VS 切法一致；1 dir ↔ 1 GOAL+SC）
│   │   ├── goal.md           # [goal_file]
│   │   └── sc.md             # [scenario_collection_file]
│   └── <slice_id_2>/
│       ├── goal.md
│       └── sc.md
├── src/                            # 实际代码（与spec/平级）
└── [tests_dir]                     # 测试目录（占位）
```

注：`[tests_dir]` 为占位，层级按技术栈最佳实践确定（可能在 `src/` 或 `packages/` 下）。

**关键约束**:
- ⭐ **代码/测试目录不进spec/** - 代码/测试目录不嵌套在spec/内，位置按技术栈最佳实践说明
- ⭐ **平面结构** - verification/下最多1-2层子目录
- ⭐ **测试位置明确** - 单元/集成/端到端测试位置需在project_structure.md中定义，可合并但须说明

**核心文档维度**:
1. **项目结构** (`[project_structure_file]`) - 定义代码/测试目录组织
2. **TDD策略** (`[aictxt_file]`) - 测试粒度、工作流、实施顺序
3. **SC** (`spec/verification/[slice_id]/sc.md`) - Scenario Collection（文件内包含多个Given/When/Then子场景；
   含 primary_us/source_us（覆盖本 VS slice 的 US 集合）；source_vs 可选）
4. **GOAL** (`spec/verification/[slice_id]/goal.md`) - GOAL（固定文件名；1 file ↔ 1 GOAL；
   含 primary_us/source_us/sc_ref（覆盖本 VS slice 的 US 集合）；source_vs 可选）


> 🚨 **CRITICAL（默认按 VS 切片；1 dir ↔ 1 GOAL+SC）**
> - 每个 VS 切片对应 1 个 slice_dir：`spec/verification/[slice_id]/`
> - 每个 slice_dir 内必须同时存在 `goal.md`（1 GOAL block）+ `sc.md`（1 SC block；内含多个 `### Scenario:`）
> - 🚫 禁止聚合宿主后缀：`*_core.md` / `*_main.md` / `*_all.md`
> - 若 GOAL/SC 描述多成功结果/多入口形态，判为 VS 粒度错误 → 回到 VS 拆分并同步

**L1灵活适配**:
- 内容少时可合并文档（如TDD策略+BDD场景）
- 内容多时可按语义拆分文件（如`xxx_[scope_token].md`）或建子目录

## 🔗 内容深度参考

**权威来源**: `../agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_VERIFICATION.md`

**详细要求**: 文档创建时AI会Read该AUTHORITY文件并识别VERIFICATION阶段需要的artifact（GOAL (Goal)、SC (Scenario Collection)），获取完整的artifact内容规范。

</document-organization>

<directory-hierarchy>**策略定位**：平面目录支持独立文档的简单TDD组织

⚠️ **核心理解**：L1采用**4种artifact类型维度**（项目结构/TDD策略/GOAL/BDD场景）组织，每种类型可包含多个文档。重点是**维度清晰**，而非文档数量固定。

**验证精策指导**：verification/直接存放核心文件，无子目录，平面结构或单层目录支持独立文档快速组织和导航
**质量标准**：目录结构简洁清晰，便于快速定位和理解，支持独立文档的基础分类</directory-hierarchy>

<categorization-granularity>**实施架构核心定位**：独立文档少量关联 - 用独立文档少量关联的清晰组织实现TDD管理→系统快速决策最简关联方案→实现质量提升（核心工作做简洁），C1-CONFIRM模式下系统快速决策最简关联方案，用户信任确认即可，"你看着办" - 用户信任系统的关联决策，重点在快速TDD启动而非完美关联

**设计承接策略**：基于DESIGN阶段的实施响应：VS→GOAL→SC的清晰映射策略，保持Vertical Slice→BDD测试的直接映射；
**VS→GOAL→SC转换映射**：
- **直接转化原理**：每个Vertical Slice通过GOAL中间层转化为对应的BDD场景，最大化简化效率
- **快速原型导向**：VS→GOAL→Given-When-Then场景→开发策略指导
简单目录引用格式："VS-<SN>-NNN → (SC-<SN>-NNN + GOAL-<SN>-NNN)；并由 GOAL 固定槽位引用 SC Given-When-Then"（例如：VS-MAIN-001 → SC-MAIN-001；GOAL-MAIN-001 在正文固定槽位引用 SC-MAIN-001）；快速验证TDD覆盖所有Vertical Slice，无测试盲区

**L1分类粒度策略**：粗分类TDD文档间保持独立，少量交叉引用，[aictxt_file]可引用[scenario_collection_file]，实施顺序集成在策略文档内

**验证精策要求**：
- **[aictxt_file]**: TDD策略基础指导(5%精力) - 应当提供Red-Green-Refactor循环简洁说明，为开发团队提供基础TDD规范；简化引用："基于 [scenario_collection_file] 场景执行"，重点是提供开发实现的[testing_framework]
- **[scenario_collection_file]**: 验证场景开发指令集(70%精力) - 🎯 核心文档：应当包含具体可执行的Given-When-Then场景；这些场景是层级无关的验证口径，可被映射到Unit/Integration/E2E来实现
- **[实施顺序章节]**: 代码构建顺序指导(25%精力) - 🎯 重要内容：应当指导开发者按什么顺序制定策略，基于BDD场景的实现顺序，确保按测试驱动的方式逐步构建功能

**L1特异性检查**：是否避免了复杂的文档间依赖？BDD场景是否能有效指导开发实现？代码构建顺序是否清晰可执行？是否体现"用测试策略指导开发思路"的核心理念？

**与其他维度协同**：
- **文档组织协同** (L1: 少量核心文件)：每个平面目录对应核心TDD文档，文档组织最优化，TDD组织最清晰
- **目录层级协同** (L1: 平面结构或单层目录)：粗分类TDD要素在平面目录中独立组织，策略-场景-顺序三大类，无子分类
- **内容深度协同** (L1: 轻量级内容，概要了解)：每个平面目录文档保持TDD核心内容，避免冗余，每个文档控制篇幅，核心TDD信息突出
- **形式化程度协同** (L1: 自由格式，基础Markdown)：平面验证文档体系化但组织格式简洁，统一模板，标准标题，TDD流程清晰但不复杂

**L1验证精策指导总结**：
- **BDD场景** 是核心（70%精力）：具体可执行的Given-When-Then场景，直接指导开发实现
- **实施顺序** 是重点（25%精力）：明确代码构建顺序，确保按测试驱动方式逐步构建功能
- **TDD策略** 是基础（5%精力）：提供Red-Green-Refactor循环和基础TDD规范

**质量标准**：独立文档少量关联，每个BDD场景能有效指导开发实现，支持C1-CONFIRM模式的用户快速信任确认开发方案</categorization-granularity>

<interconnection-complexity>**策略定位**：采用独立文档为主的清晰关联体系，每个文档最多2-3个引用点，专注开发指导的快速价值交付

**具体操作指导**：
- **[aictxt_file]引用规范**: "基于 [scenario_collection_file] 场景执行TDD循环"
- **[scenario_collection_file]引用规范**: "为实施顺序章节提供实现顺序基础"
- **引用密度控制**: 每个文档≤2个引用点，专注开发指导
- **开发友好性**: 每个引用都明确告诉开发团队应该做什么

**系统执行检查点**：
1. BDD场景是否具体可执行，能指导开发实现？
2. 代码构建顺序是否清晰，开发团队能理解执行？
3. TDD策略是否简洁明确，团队能应用？

- 📖 **追溯链方向约定**: 使用派生方向表述（Parent→Child），验收线 US→AC，价值主线 US→VS→GOAL/SC，详见 `SPEC_ACA_CORE_PRINCIPLES.md` I4-DependencyChainIntegrity

**质量标准**：独立性检验通过，开发指导性明确，支持C1-CONFIRM模式快速理解和执行</interconnection-complexity>

<artifact-completeness>**策略定位**：每个独立文档保持核心TDD内容，避免冗余引用
**验证精策指导**：应当保持轻量级内容，概要了解，每个文档控制篇幅，核心TDD信息突出，重点关注TDD策略制定充实度的完整记录。协同要求：每个独立文档应当保持核心TDD内容，避免冗余引用
**质量标准**：TDD策略的可执行性比文档数量更重要，测试先行原则的贯彻比结构完美更关键

**业务上下文要求**：
- 技术决策必须说明业务背景
- 测试策略必须关联业务场景
- 性能指标必须解释用户价值
</artifact-completeness>

<formalization-level>**策略定位**：独立文档结构化但引用格式简洁
**验证精策指导**：应当采用自由格式，基础Markdown，统一模板，标准标题，引用清晰但不复杂。协同要求：独立文档应当结构化但引用格式简洁
**质量标准**：可用性比完美更重要，格式标准化支持协作效率和快速交付

**⭐ Artifact ID分配**: 保持现有artifact ID不变(确保引用完整性)，仅对新增artifact扫描宿主文件同PREFIX+SN，取max序号+1分配新ID

**L1验证精策执行技巧**：
1. **TDD策略理解** - 核心TDD原则，简单测试金字塔，快速反馈循环→用红-绿-重构循环组织实施流程，重点突出TDD价值
2. **测试环境配置** - 基础[testing_framework]选型，简单配置管理，快速环境搭建→按主流[testing_framework]标准化配置，重点保证测试环境可用性
3. **任务清单组织** - 线性任务组织，测试先行步骤，简单状态跟踪→基础任务分组（准备/执行/验证）简单管理
4. **质量门禁机制** - 核心检查点：独立关联复杂度控制→TDD可执行性→快速实施性，协作流程：系统分析TDD需求→提出4文档独立关联方案→用户快速浏览确认核心TDD思路→立即执行生产，通过标准：\"项目结构清晰了吗？TDD策略清晰了吗？测试环境能快速搭建吗？任务能立即开始执行吗？\"

**TDD专业优化**：测试先行原则，快速迭代周期，持续集成就绪；每个验证文档直接支持TDD实践，平面目录便于快速导航和执行

**认知补强要点**：C1-CONFIRM模式协作精髓\"你看着办\" = 系统主推独立关联方案 + 用户快速确认 + 高效执行，L1核心特征对齐：质量控制偏好（快速迭代，聚焦核心价值交付）、协作风格（信任系统判断，减少反复确认）、交付节奏（优先速度，容忍合理妥协）、适用场景（任意规模团队，偏好快速验证想法），独立关联核心价值：零关联学习成本，零管理负担，最大效率覆盖核心TDD关联要素，L1级TDD启动哲学：速度为王，可测胜过完美，行动胜过分析，独立关联即可支撑TDD，选择L1的适用场景：任意规模团队，偏好快速迭代验证想法的用户的最佳选择

**🧪 Mock/Stub策略指导 (L1快速入门)**：
L1-STREAMLINED建议使用Mock/Stub简化外部依赖测试，加速反馈循环：
- **何时使用Mock**：模拟外部服务（API、数据库、第三方库）的交互，验证自己的业务逻辑是否正确
  * 示例：Mock一个HTTP API服务，验证本地业务逻辑能否正确处理API响应
  * L1推荐：使用简单的[testing_framework]内置mock机制（如jest.mock, unittest.mock）
- **何时使用Stub**：用简单的实现替换复杂的外部组件，使测试更快更稳定
  * 示例：用一个返回固定值的Stub函数替换复杂的数据库查询
  * L1推荐：为关键业务逻辑准备2-3个Stub，不需要过度设计
- **L1级实践建议**：
  * 优先测试自己的代码逻辑，外部依赖用Mock/Stub隔离
  * 不要过度Mock - 只Mock必要的部分，保持测试可读
  * 集成测试阶段(后续迭代)再用真实服务，现在优先单元测试速度
- **避免的做法**：递归Mock（Mock的内部又有Mock）、过度配置Mock、把所有依赖都Mock掉

**结构准确性检查**：是否采用L1标准的四文档独立关联结构？是否包含[project_structure_file]、[aictxt_file]、[goal_file]、[scenario_collection_file]四个核心文档？是否体现AI编程驱动导向？

---

### 📋 Artifacts生产次序（建议顺序，快速迭代）

> **核心原则**：L1-STREAMLINED强调快速启动和独立文档，生产次序遵循"基础→策略→场景"的自然依赖链，减少返工成本。

**⚡ L1建议生产次序**（4步快速迭代）：

**步骤1：STRUCT（项目结构） - 优先级最高**
- **产出**: [project_structure_file] - 定义项目根目录结构（⭐ 关键约束：项目根目录与spec/平级）
- **核心内容**:
  - 源代码目录位置
  - 测试代码目录位置（单元/集成/端到端三类测试位置必须明确）
  - 配置/资源目录位置
  - 本地运行入口与最小可观察信号（UI/CLI/healthcheck/测试摘要之一；不写脚本流水线）
- **为什么优先**: TDD策略依赖测试文件位置，BDD场景需要知道代码组织方式

---

**步骤2：AICTXT（测试策略与质量门禁） - 基础规范**
- **产出**: [aictxt_file] - TDD粒度决策和测试策略
- **核心内容**:
  - Red-Green-Refactor循环简洁说明
  - 测试金字塔基础比例（70/20/10）
  - 测试框架选型（[testing_framework]）
  - 基础Mock/Stub策略
  - **固定结构块（必须）**：正文必须包含以下三个固定标题（标题逐字一致；不使用 `source_vs` 字段）：
    - `## Scope / Coverage Boundary（覆盖边界）`（最小字段：`covered_vs`、`shared_boundary`）
    - `## Project Profile（Evidence-Based）`（最小字段：5个字段；证据不足允许写 `N/A + reason` 并给 `### Assumptions`）
      - **项目类型适配**（写在这块里）：DB/数据层 → `data_complexity`；界面/UI → `ui_complexity`；微服务/重集成 → `integration_complexity`；异步/Job/MQ → `async_degree`
      - **EDC 子块（必须）**：包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)`，并逐条给出 `- DRY:` / `- SSOT:` / `- SRP:`（不适用允许写 `N/A + reason`）
    - `## Config Contract (Env Vars)`（必须包含 env vars 表格；敏感值不得出现）
      - **多环境最小口径**：至少覆盖 `development/test`；若项目存在部署环境，再补充 `production` 的注入来源口径（不写敏感值）
      - **环境切换**：推荐用单一环境选择变量（变量名由项目约定），并在表格中声明允许取值
      - **注入来源/覆盖优先级**（示例口径，按技术栈等价实现）：运行时环境变量 > CI/平台变量与 Secrets > 本地 env file（如 `.env`）> 默认值
  - **Verification Organization/Mapping（必须）**：AICTXT 必须包含 `## Verification Organization`，并在其下包含 `### Verification Mapping` 表格（列固定为 `Dimension | Primary Verification | Evidence`）。
  - Runnable Demo Contract（最小启动/验证步骤 + 可观察信号；仅写可复用事实，证据进 Dashboard）
  - **测试环境** (L1可选): 简单说明测试环境（优先/尽量以环境变量作为配置接口；不适用则采用等价注入机制；加载方式按技术栈选择；敏感信息不入库）
  - **快速验证测试** (L1可选): 可选提及提交前快速验证核心功能
- **依赖**: 需要STRUCT中的测试组织/位置说明
- **详细规范**: 见 `../agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_VERIFICATION.md` Section 2.1.4 AICTXT内容规范

**AICTXT 固定结构块最小模板**（直接按此形状落笔；可在三个块之后追加其他小节）：

```markdown
## Scope / Coverage Boundary（覆盖边界）
covered_vs: VS-<SN>-NNN, ...
shared_boundary: none | <rule>

## Project Profile（Evidence-Based）
data_complexity: LOW|MEDIUM|HIGH (evidence: <artifact IDs or repo facts>)
ui_complexity: LOW|MEDIUM|HIGH (evidence: ...)
integration_complexity: LOW|MEDIUM|HIGH (evidence: ...)
async_degree: LOW|MEDIUM|HIGH (evidence: ...)
quality_profile: SPEED|BALANCED|SAFETY (reason: ...)

### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)
- DRY: <reuse entrypoints + no-duplicate boundary>
- SSOT: <declare canonical sources; others reference-only>
- SRP: <responsibility boundaries + allowed dependency direction>

### Assumptions
- N/A + reason → conservative strategy: <1 line>

## Config Contract (Env Vars)
| Key | Meaning | Sensitive | Dev | Test | Fail-fast |
|---|---|---|---|---|---|
| APP_ENV | env selector: development/test/(production) | no | development | test | yes |

## Verification Organization

### Verification Mapping
| Dimension | Primary Verification | Evidence |
|---|---|---|
| Core Path | SC-<SN>-NNN ... | <evidence slot> |
```

提示：若项目存在排他端口/资源并发需求，请在 `## Config Contract (Env Vars)` 表内注明 Dev/Test 范围、Prod 固定值，并写清并发选择规则（如按 agent 编号映射槽位）；不适用则写 `NO_DEDICATED_PORTS` 或明确声明无此需求。端口/排他资源**只允许运行期注入**（env/CLI），避免改源码/配置导致合并冲突。若项目存在本地日志文件输出（如 `logs/`），建议在表内声明 `LOG_DIR`/`LOG_FILE_PATTERN` 并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略。若测试需启动长驻服务，补充“非阻塞启动/停止策略”（仅原则，不写命令）。

---

**步骤3：SC（Scenario Collection） - 场景集合（先于 GOAL）**
- **产出**: [scenario_collection_file] - 具体可执行的验证场景集合（一个 SC 文件承载多个 Scenario；Given/When/Then；层级无关）
- **核心内容**:
  - 每个 SC 必须有 Front Matter（id: SC-<SN>-NNN + sn + slice_id + primary_us + source_us；
    source_us 覆盖本 VS slice 的 US 集合；source_vs 可选）
  - 正文必须包含 `## Scenarios`，并用多个 `### Scenario:` 子块组织 Given/When/Then（可含 And/But）
  - 禁止占位符：Scenario 内不得出现 `...` / `TBD` / `TBA` / `PLACEHOLDER` 或任何待办标记（如 `To-do` / `Fix-me`）；Given/When/Then 必须写具体前置/动作/可观察结果（可被转写为测试断言）
  - **场景充分性（以本 slice 的 US/AC 为准）**：
    - 每个验收检查点（来自 US/AC 或 GOAL 验收准则）至少被 1 个 Scenario 覆盖；禁止“写完1个Happy Path就收工”
    - 建议起步：主流程≥2 + 关键异常/边界≥1（常见为 3-5 个 Scenario）；若确实少于 3，必须新增 `## Sufficiency Rationale`（或在 Coverage 表内注明）解释为何仍覆盖全部验收检查点
    - 场景展开启发（按需选择，不是固定配额）：输入校验/权限、失败路径、边界/极值、幂等/重复提交、并发/竞态、外部依赖失败（如适用）
  - **Coverage 表（强制；用于团队对齐与验收）**：在 SC 中增加 `## Coverage (AC/DoD → Scenario)`，逐条列出“验收检查点 → 覆盖的 Scenario”
- **依赖**:
  - REQUIREMENTS阶段的US.id（用于 primary_us/source_us；追溯 SSOT）
  - DESIGN阶段的VS（`source_us + related_us` 定义本 slice 的 US 集合；SC 的 primary_us/source_us 必须覆盖）
  - （可选）DESIGN阶段的VS.id（用于 source_vs 横向校验）
  - AICTXT中的TDD策略与Verification Mapping（场景需符合策略与证据口径）

---

**步骤4：GOAL（开发目标） - 统一汇聚点（引用 SC）**
- **产出**: `spec/verification/[slice_id]/goal.md` - GOAL（固定文件名；1 file ↔ 1 GOAL）
- **核心内容**:
  - GOAL 以 US 为追溯 SSOT（primary_us/source_us；US 集合按 VS slice 定义）
  - 每个GOAL必须有Front Matter（id: GOAL-<SN>-NNN + sn + slice_id + primary_us + source_us + sc_ref；source_vs 可选）
  - GOAL Front Matter 必须包含 `sc_ref: SC-<SN>-<NNN>`（GOAL→SC 配对关系唯一 SSOT；SC 不反向引用 GOAL）
  - GOAL 正文必须包含 `## Source US Snapshot`（verbatim; non-SSOT），
    逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）
- **汇聚定位**: GOAL是本阶段开发目标的**统一汇聚点**；本阶段后续产物应以 GOAL.id 作为承接锚点
- **依赖**:
  - REQUIREMENTS阶段的US.id（用于 primary_us/source_us；追溯 SSOT）
  - DESIGN阶段的VS（`source_us + related_us` 定义本 slice 的 US 集合；GOAL 必须覆盖）
  - 已存在的SC-<SN>-<NNN>（由 sc_ref 配对；不要求SC反向引用GOAL）
  - （可选）DESIGN阶段的VS.id（用于 source_vs 横向校验）


---

**🎯 生产次序价值说明**（从L1快速迭代角度）：
- ✅ **依赖优先**: STRUCT是基础，TDD策略依赖测试位置，SC/GOAL 按 VS 切片组织（GOAL 通过 sc_ref 配对 SC；`source_vs` 仅可选横向校验）
- ✅ **减少返工**: 先定义结构，避免后续调整测试位置导致的策略和场景返工
- ✅ **快速启动**: 4步清晰，每步产出明确，支持C1-CONFIRM模式快速确认
- ✅ **独立验证**: 每步完成后可独立验证，不依赖后续步骤

---

**💡 常见错误与预防**：
- ❌ **错误1**: 跳过STRUCT直接写TDD策略 → 导致测试组织/位置不明确
- ❌ **错误2**: GOAL缺少 primary_us/source_us 或 sc_ref → 导致追溯链断裂，无法追溯到DESIGN
- ❌ **错误3**: SC缺少 primary_us/source_us → 导致追溯链断裂
- ❌ **错误4**: BDD场景过于抽象 → 导致开发团队无法直接转化为代码实现
- ❌ **错误5**: 使用 `goals.md` / `sc_*.md` 聚合宿主 → 破坏 1 dir ↔ 1 GOAL+SC

**反例（错误宿主）**：
```
verification/
├── aictxt.md
└── goals.md
```

**正例（正确宿主）**：
```
verification/
├── aictxt.md
└── activity_management/
    ├── goal.md
    └── sc.md
```
- ✅ **预防**: 严格按照1→2→3→4次序生产（先SC后GOAL），每步完成后执行验证检查

</formalization-level>

</craft-verification-req1-l1>

<craft-verification-req2-l1>

**验证精策_要求2_TDD深度** L1验证精策：

<tdd-strategy>
### 核心术语定义

**TDD核心术语**：
- **TDD** - 测试驱动开发，先写测试后写代码
- **BDD** - 行为驱动开发，基于用户行为场景的测试
- **Red-Green-Refactor** - TDD核心循环：失败测试→通过测试→优化代码
- **Given-When-Then** - BDD场景结构：前置条件→用户操作→预期结果

**开发循环**：Red(写失败测试) → Green(最简实现) → Refactor(优化代码)

**🎯 项目类型智能构建顺序**（承接DESIGN阶段组件设计）：
- **通用原则**：基础→业务→集成，独立测试→依赖测试→端到端测试
- **前端项目**：基础组件 → 业务组件 → 页面集成 → 交互逻辑
- **后端项目**：数据层 → 业务层 → API层 → 集成测试
- **全栈项目**：后端API优先 → 前端组件并行 → 前后端联调

**方法论基础**：TDD循环(Red-Green-Refactor) + BDD场景驱动(Given-When-Then) + 依赖关系优先
</tdd-strategy>

<test-coverage>
### Scenario Collection（SC）命名规范与落地（核心）

- **触发场景**: 每个 `GOAL-<SN>-NNN` 必须配对 1 个 `SC-<SN>-NNN`（Scenario Collection；文件内包含多个 `### Scenario:` 子场景）
- **Front Matter必填字段**: id, sn, slice_id, primary_us, source_us（`source_vs` 可选）
- **场景格式**: `Feature: [业务功能] → Scenario: Given-When-Then`
- **L1核心规则**:
  - ✅ SC必须有 primary_us/source_us（追溯 SSOT）
  - ✅ 每个 SC 文件内可包含多个 `### Scenario:` 子场景
  - ✅ 场景数由 US/AC 驱动：每条验收检查点至少 1 个 Scenario 覆盖（可用 Coverage 表审计）, 数量不设硬下限，但通常会落在 3-5 个 Scenario
  - ⚠️ 若填写 `source_vs`，则 `sn` 必须与 `source_vs` 的 SN 一致

> 💡 **SC详细格式和示例**: 见 `../agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_VERIFICATION.md § 2.4`

**L1快速迭代测试覆盖率 (≥60%)**：
- **核心流程优先 (40-50%)**：主路径场景、常用功能
- **关键异常处理 (10-15%)**：输入验证、业务异常
- **边界情况可选 (≤10%)**：性能优化、可选增强
- **实施原则**：优先速度覆盖核心，后续迭代补充边界
</test-coverage>

<project-structure>

**🎯 US → BDD场景转换（必要时参考 VS）**：
- **转换原理**：优先从 US/AC 提取验收口径；必要时参考 VS 的 value_path 形成 Given-When-Then 步骤
- **入口处理**：有入口时SC补写`related_ep`；无入口时省略；待确认时记录并HITL
- **追溯链**：US-<SN>-NNN → (SC-<SN>-NNN + GOAL-<SN>-NNN)；GOAL 通过 Front Matter 的 `sc_ref` 配对 SC；`source_vs` 仅可选横向校验
- **场景格式**：Given(前置) → When(操作) → Then(结果)，具体可执行便于开发实现

> 🔗 **US/VS → GOAL/SC 转换策略**:
> - **US → GOAL/SC**: US/AC 给出验收口径；SC 写成可执行场景；GOAL 汇聚验收准则并通过 `sc_ref` 配对 SC
> - **VS（可选）→ GOAL/SC**: VS 的 value_path 可用于检查覆盖是否合理，但不驱动切分粒度
> - **完整端到端链路**: 详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7.1

**项目类型场景模式**：
- **前端**：组件渲染、交互行为、状态管理
- **后端**：API功能、数据操作、业务逻辑
- **全栈**：端到端场景、前后端集成

**BDD场景粒度控制** (L1关键):
- **主流程（必须，2-3个）**：最常见成功路径、主要分支
- **替代路径（应该，1-2个）**：常见错误、特殊处理
- **边界案例（可选，0-1个）**：特殊边界情况
- **规模建议**：每Feature 3-5个Scenario，超过7个考虑拆分
- **L1取舍**：优先主流程，≥60%覆盖率，后续迭代补充边界
</project-structure>

</craft-verification-req2-l1>

<craft-verification-req3-l1>

**验证精策_要求3_任务与目标** L1验证精策：

<ai-context-management>**AI上下文管理和配置** L1 AI配置：
- **场景驱动**：基于BDD场景的AI代码生成
- **TDD集成**：测试驱动开发的AI辅助
- **L1原则**：最小配置、快速启动、实用优先
</ai-context-management>

<goal-definition>

### 🎯 GOAL Artifact 核心规范 ⭐ 强制要求

**文件命名强制规范**:
- ✅ **必须**: GOAL 位于 `spec/verification/[slice_id]/goal.md`（固定文件名；1 dir ↔ 1 GOAL+SC）。
- ❌ **禁止**: 使用旧版 GOAL 宿主文件名/旧宿主族名（已废弃）。
- 🚨 **禁止**: `goals*.md`（聚合索引宿主易误读；使用 registry/dashboard 替代）。
- 📌 **权威依据**: 遵循 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` 的宿主形态规则（Stage 3：slice_dir + `goal.md` + `sc.md`）。

**GOAL Artifact 结构规范**:

每个GOAL必须包含Front Matter（YAML格式），L1级别最小必需字段：id, sn, slice_id, primary_us, source_us, sc_ref（`source_vs` 可选）

> 💡 **GOAL Front Matter详细格式**: 见 `../agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_VERIFICATION.md § 2.3`

**GOAL→SC 配对（唯一SSOT）** 🔥:
- ✅ **必须**: 每个 GOAL Front Matter 包含 `sc_ref: SC-<SN>-<NNN>`，且仅指向 1 个 SC
- ✅ **配对键**: 同一 `SN` 下，GOAL 与 SC 共享同一套 NNN 序列（配对键 `<SN>-<NNN>`）。

**source_vs（可选横向校验）** 🔥:
- ✅ **可选**: 当需要横向校验 VS/value_path 一致性时，可填写 `source_vs: VS-<SN>-<NNN>`
- 🔗 **追溯链**: US → (SC + GOAL) 为默认主链；`source_vs` 仅作为横向校验
- ⚠️ **验证**: 若填写 `source_vs`，其指向的 VS 必须在 `spec/design/` 中实际存在
- 🎯 **价值**: VS 的 value_path 可用于检查 GOAL/SC 的覆盖是否合理（但不驱动切分粒度）

**GOAL颗粒度原则** ⭐ 核心要点:
- ✅ **正确**: 多个独立的业务功能 = 多个独立的GOAL
  - 示例：用户认证、数据管理、通知系统 → 3个GOAL
- ❌ **错误**: 一个大GOAL分为多个“阶段/步骤”
  - 反例：`## 阶段1/2/3` → 应拆分为多个GOAL
- 📏 **L1标准**: 每个GOAL应是独立的最小业务价值单元
- 🎯 **验收准则**: 每个GOAL包含明确的核心验收准则（通常1-2个）
- 🔗 **VS映射**: 每个 GOAL 默认对应一个 VS 切片；US 集合以该 VS 的
  `source_us + related_us` 为准（如包含多 US，GOAL 覆盖全部，不在本阶段额外拆分/合并）

**Artifact纯度原则**:
- ✅ 每个 `spec/verification/[slice_id]/goal.md` 文件只包含 1 个 GOAL block，且只包含 GOAL 类型 artifact
- ❌ 不能混合AICTXT、SC等其他artifact类型
- 📌 不同类型使用不同宿主文件（AICTXT → `aictxt*.md`；SC → `spec/verification/[slice_id]/sc.md`）

**目标设定策略**：
- 每个GOAL可测量、可验证、对应BDD场景
- 按功能增量分解（场景级→功能级→集成级）
- 前端：组件→页面→集成；后端：数据层→业务层→API层</goal-definition>

<test-goal-alignment>**测试目标对齐和验证**：
- **追溯对齐**：每个测试场景追溯到VS，测试覆盖与GOAL一一对应
- **构建顺序**：基础组件/业务逻辑 → 功能模块 → 集成交互层
- **TDD节奏**：BDD场景 → 测试代码 → 功能代码，按依赖关系渐进验证
</test-goal-alignment>

</craft-verification-req3-l1>

<craft-verification-req4-l1>

**验证精策_要求4_质量与协作** L1验证精策：

<quality-assurance>
**L1质量保证机制**：

**开发门禁机制**：
- **开发指导有效性检查**：BDD场景是否具体可执行？
- **构建顺序逻辑性检查**：开发顺序是否合理？
- **TDD策略适用性检查**：团队能否应用TDD策略？

**门禁标准**：C1-CONFIRM模式单检查点快速确认，4个开发指导文档无复杂关联负担，用户能快速确认开发方案可行性

**交付标准整合**：
- **开发成果验收**：是否按BDD场景成功实现功能代码？
- **测试驱动完整性**：是否为每个功能编写了对应测试？
- **代码质量基线**：生成的代码是否符合基本质量要求？

**交付准则**：体现L1-STREAMLINED快速交付特征，开发方案具体可执行，L1级开发指导便于TDD实际应用，避免复杂流程，支持C1-CONFIRM模式快速验收

**artifact_id 登记指导（registry 更新）**:
- 更新 `spec/spec_artifacts_registry.md`（格式权威：`agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 + 2.4 + 2.6）
- 条目格式：`- {ARTIFACT_ID}: {相对路径}, {标题}`（例：`- SC-AUTH-001: verification/sc_auth.md, 登录场景`）
- 同步更新 VERIFICATION 的 `{max}` 与"最后更新"
- 追溯字段（`sn` / `source_*` / `related_*`）在 artifact Front Matter 中维护
- 确保与 `spec/verification/` 目录内容一致，0遗漏
 - 排除 `spec/_verification_archive_<ARCHIVE_KEY>/`（归档只读；不登记；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
</quality-assurance>

<drafting-refining>
**L1起草-精炼协作指导**：

**模式判断**：`spec/verification/`目录为空→生产模式 | 目录有内容→推敲模式

**生产模式（0→1）- 快速搭建TDD初稿**：
1. 定义项目目录结构（project_structure）
2. 制定TDD策略（unit/integration/e2e分配）
3. 创建GOAL汇聚表（从VS转化）
4. 编写核心BDD场景（SC）

**推敲模式（1→N）- 在尊重已有基础上改进**：

> ⚠️ 核心原则：推敲≠重写，而是渐进改进

**三条原则**：
1. **DRY**：添加前先搜索`spec/spec_artifacts_registry.md`，找到类似→扩展现有
2. **SN-ID不可变**：已有artifact的ID绝不能改（GOAL-001, SC-002）
3. **渐进式**：优先小步改进，大动作需与用户确认

**推敲操作**：
- **补充**：发现场景缺口→补充遗漏的BDD场景
- **调整**：测试策略不合理→重新分配测试层级
- **删除**：识别冗余测试→合并重复场景（需确认无引用）

**C1-CONFIRM协作模式**：
- 单检查点快速验证TDD方案可行性
- 基础开发文档，快速确认机制
- 核心质量标准明确，支持快速交付
</drafting-refining>

<stage-verbatim-directive>
**【实施阶段L1 MD文件的质量控制】**

- **适用范围**: 仅对spec/目录下非_前缀的MD文件生效（排除_开头的目录和文件）
- **长度控制**: 400-500行限制，超出按模块拆分
- **补丁保护**: 修改后检查基础完整性要求，核心一致性保护
- **质量预防**: 基础信息密度监控，结构清晰保持，术语统一验证
- **阶段特异**: TDD策略完整性，测试场景开发指导有效性

**自检清单**:
  - □ 内容组织是否简洁清晰？
  - □ 文档结构是否便于快速理解？
  - □ TDD策略是否完整可执行？
  - □ BDD场景是否能有效指导开发实现？

- **修正触发**: 发现问题立即停止，然后让Human-in-the-loop，建议审查、整理和修复
- **结束前**: 更新 `spec/spec_artifacts_registry.md`（登记本阶段新增 Artifact ID + 同步 `{max}` + 更新时间）
</stage-verbatim-directive>

</craft-verification-req4-l1>
