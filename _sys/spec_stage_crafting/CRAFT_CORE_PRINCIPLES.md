# AGENTIC SPEC FORGE CRAFT 核心原则

> **🎯 文档定位**: Artifact创作的核心原则定义，确保信息流完整性和可追溯性
> **📋 核心价值**: 指导所有阶段的artifact创作，保障从生产到推敲的全生命周期质量
> **🔗 适用范围**: 贯穿 REQUIREMENTS/DESIGN/VERIFICATION 三阶段

## 🎯 核心理念

**信息流完整性优先**: Artifact不是孤立文档，而是信息流的节点，必须建立完整追溯链

**Registry中心化管理**: `spec/spec_artifacts_registry.md` 是信息流的注册中心，维护全局artifact视图

## 🎯 CRAFT原则

### 📋 Artifact完整性原则
- **身份唯一性**: 每个artifact必须有唯一ID (PREFIX-SN-NNN格式)
- **元数据完整**: Front Matter必须包含id、sn、status等核心字段
- **追溯字段强制**: source_*/related_*字段根据artifact类型必填
- **ID永久占用**: 一经分配永不复用，保持历史完整性

### 🌊 信息流汇聚原则
- **GOAL中心化**: GOAL是信息流的统一汇聚点和锚定枢纽
- **追溯链完整**: 每个artifact通过追溯字段与GOAL建立联系
- **反向可查**: 支持从GOAL反向追溯到任意上游artifact
- **跨阶段连贯**: REQUIREMENTS→DESIGN→VERIFICATION信息不断链

### 📦 Registry维护原则
- **生产即注册**: 创建artifact时立即登记到spec_artifacts_registry.md
- **推敲即更新**: 修改artifact时同步更新registry记录
- **废弃不删除**: registry 中保留条目不删除；如需标注废弃，在 artifact 的 H2 标题中标注（如前缀 `[DEPRECATED]`），并同步到 registry `{标题}`
- **全局视图**: Registry提供项目级artifact完整清单，支持ID冲突检测

### 🔗 跨阶段一致性原则
- **命名稳定性**: Artifact ID在推敲迭代中保持稳定
- **追溯关系持久**: 已建立的追溯链在推敲中不轻易变更
- **阶段信息传递**: 下游阶段通过source_*字段接收上游信息
- **边界清晰**: 各阶段artifact职责明确，不跨越Stage边界

### 🎯 GOAL锚定原则
- **统一汇聚点**: 所有执行类artifact最终关联到GOAL
- **价值链可见**: 通过GOAL追溯完整的需求→设计→验证价值链
- **执行导向**: GOAL是AI Agent执行的入口，承载完整上下文
- **信息编织**: GOAL将分散的artifacts编织成完整的信息网络

### 📖 工作目录读取原则
- **UPIR**: 下划线前缀默认忽略规则（Underscore-Prefixed Ignore Rule）
- **`_` 前缀规避**: 从 `spec/` 目录读取内容时，跳过以 `_` 开头的文件和目录
- **适用范围**: 仅限 `spec/` 目录（`spec/requirements/`、`spec/design/`、`spec/verification/`）
- **原因**: `_` 前缀标识原始/系统文件，信噪比低；精炼内容在非 `_` 前缀的 MD 文件中
- **扫描行为**: 遍历目录寻找 artifact 时，同样排除 `_` 前缀项
- **例外**: 显式指定读取 `_` 前缀文件时除外（如用户明确要求）

### 📁 Artifact Host File 命名规范

> **权威定义**: 详见 `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.8
>
> **核心规则摘要**:
> - 占位符 `[placeholder_file]` → `snake_case.md` 文件名
> - 多文件拆分仅使用有语义的后缀 token：`_[scope_token]`（业务域/模块/平台/主题）；禁止 `_partN`
> - 优先集中管理，超过 500 行再拆分

## 📦 Registry格式规范

> **权威声明**: Registry格式的权威定义见 `agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2

> **本Section职责**: 提供Registry的执行指导（标题提取规则、文件命名规范、示例、检查清单）

**标准格式**: 详见 `agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3-2.4
- 条目格式: `- {ARTIFACT_ID}: {相对路径}, {标题}`
- 文件结构: 4个元信息块 + 最大序号区 + Stage 1/2/3 + 时间戳
- 详细要求: 见 METADATA Section 2.2 "要求" 和 Section 2.5 "禁止行为"

### 标题提取规则

Registry 中的 `{标题}` 字段从 artifact 源文件的 H2 标题中提取：

| Artifact类型 | 标题提取规则 | 示例 |
|------------|------------|------|
| **US** | 从 `## US-XXX-NNN: {标题}` 提取冒号后内容 | `智能学习路径规划` |
| **AC** | 从 `## AC-XXX-NNN: {标题}` 提取冒号后内容 | `学习路径创建验收` |
| **NFR** | 从 `## NFR-XXX-NNN: {标题}` 提取冒号后内容 | `响应时间要求` |
| **VS** | 从 `## VS-XXX-NNN: {标题}` 提取冒号后内容 | `用户登录垂直切片` |
| **UID** | 从首个 `## {标题}` 提取（不含ID前缀） | `登录界面设计` |
| **其他** | 从 `## {ARTIFACT_ID}: {标题}` 提取冒号后内容 | 遵循统一格式 |

**提取机制**：
- AI Agent 在生产/修改 artifact 时，自动提取标题并同步更新 Registry
- 标题为 Markdown H2 标题（`##`）行中冒号后的内容
- 标题长度建议: 5-15 个汉字，简洁明确

**质量保证**：
- WORKFLOW Task-S*-1 验证项增加标题一致性检查
- 对比 artifact 源文件标题与 Registry 记录，不一致时提示 Human-in-the-loop

### 文件命名规范

**Artifact宿主文件命名约定**：所有包含 artifact 的宿主文件（host file）必须遵循 **snake_case** 命名规范（全小写 + 下划线分隔）。

**格式原则**：
- ✅ snake_case：全小写 + 下划线分隔（如 `user_stories.md`、`vertical_slices.md`）
- ✅ 与框架维护文件命名风格一致（`spec_variables.md`、`spec_artifacts_registry.md`）
- ✅ 与占位符定义一致（`[user_stories_file]`、`[vertical_slice_file]`）

**Artifact ID vs 文件名**：
- **Artifact ID**: `US-AUTH-001` (大写+连字符) - 唯一标识符
- **文件名**: `user_stories.md` (小写+下划线) - 物理存储容器

> **权威引用**: 占位符定义详见 `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.6

### Registry创建指导

> **权威定义**: `agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md` Section 2.3 定义完整的Registry标准格式（SSOT）

**创建步骤**：
1. **Read METADATA Section 2.3** - 获取标准模板code block
2. **Read NAMING_L{LEVEL}_AUTHORITY** - 获取PREFIX清单（用于"当前最大序号"区块）
3. **按模板逐字复制** - 不允许自由发挥

**禁止行为**：
- ❌ 凭记忆或理解创建格式
- ❌ 使用表格格式
- ❌ 自创PREFIX或ID格式
- ❌ 添加"## 信息链路"section（SSOT没有）
- ❌ 添加"### User Stories (X)"分组（SSOT没有）
- ❌ 使用emoji标题（如"## 📊 当前最大序号"）

**质量检查**：
- [ ] 文件结构符合METADATA Section 2.3标准格式
- [ ] 条目格式正确（定义见METADATA Section 2.4）
- [ ] Stage 3命名为"VERIFICATION"

## 🔧 实施检查清单

### Artifact创作检查
- [ ] 是否分配了唯一的artifact ID？
- [ ] Front Matter是否包含必需字段？
- [ ] 追溯字段是否正确填写？
- [ ] 是否已注册到 `spec/spec_artifacts_registry.md` ？

### 信息流检查
- [ ] 是否与GOAL建立了追溯关系？
- [ ] 追溯链是否完整（可反向查询）？
- [ ] 跨阶段信息传递是否清晰？
- [ ] Registry是否反映最新状态？

### 推敲维护检查
- [ ] 修改artifact时是否更新了registry？
- [ ] 追溯关系是否保持稳定？
- [ ] 废弃artifact是否仍保留条目且（artifact H2 / registry 标题）已标注（如 `[DEPRECATED]`）？
- [ ] ID分配是否避免了复用？

---

*AGENTIC SPEC FORGE CRAFT 核心原则 - Artifact完整性，信息流汇聚，Registry中心化，全生命周期质量保障*
