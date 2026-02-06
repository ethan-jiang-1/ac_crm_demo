# CRAFT_L3_DESIGN L3严格控制指导文档

> 🎯 **系统执行指令**: DESIGN 阶段（L3-RIGOROUS）以“可审计的系统设计输入”为目标：先收敛关键设计输入，再由 VS 汇总入口。
> 📊 **核心聚焦**: 完整追溯 + 一致性约束 + 决策可审计（不增新 Artifact 类型；差异仅体现在内容深度）。
> 📁 **级别特征**: L3-RIGOROUS（严格控制偏好；可被第三方复核；适用于任意规模团队）。
> 🔧 **协作模式**: C3-LEAD（用户主导口径；严格执行；用户最终审批）。
> ⚡ **体系定位**: 创意激发者；验收标准由 `spec_stage_constraints/` 定义。
> 🏗️ **文档架构**: MD+XML 混合；核心指导内容封装在 XML 标记内，便于系统提取与 Level 切换。

## 🔗 命名规范权威引用
> - 核心概念定义：`../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md`
> - L3 执行要求：`../agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md`

## 🔗 AICodingAgent规范权威引用
> - **ACA宪法**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md`
> - **L3宪章**: `../agentic_spec/SPEC_ACA_L3_CHARTER.md`

---

<craft-design-req1-l3>

**设计精工_要求1_文档体系（L3）**

<document-organization>

### L3 DESIGN 的“封闭性约束”（SSOT）

- ✅ **仅支持 5 个 DESIGN Artifact 类型**：`VS / SD / DM / UID / CONTRACT`（UID 条件化）
- ❌ 禁止自定义新的 Artifact 类型（如 COMPONENT/INTERFACE/SERVICE/架构/决策类 等）

### Artifact Host File（宿主文件）族群（必须遵循）

- `spec/design/[vertical_slice_file]`
- `spec/design/[system_design_file]`
- `spec/design/[data_model_file]`
- `spec/design/[ui_design_file]`（条件化：仅 `Visual UI: yes` 创建）
- `spec/design/[contract_file]`
- 🚨 禁止用 artifact ID 命名宿主文件（如 `VS-*.md` / `SD-*.md` / `DM-*.md` / `UID-*.md` / `CONTRACT-*.md`）

> ⚠️ **Artifact Host File 提示**：任何“架构/集成/性能/安全/可观测性/运维”等专题内容，都必须写入上述宿主文件的章节/附录中（优先放入 SD），不得新增新的 `_file` 占位符或新宿主文件。

### L3 强化点（不新增 Artifact；只加深内容）

- **决策可审计**：关键决策与 Trade-offs 必须可在 `SD` 中定位（见下文建议章节）。
- **一致性可核验**：`SD/DM/CONTRACT` 三者必须互相一致（字段、约束、错误码、状态机、交互步骤）。
- **VS 入口收敛**：`VS` 必须最后产出，并作为“Design Inputs Index”的审计入口。
- **VS 颗粒度护栏**：一个 VS 仅表达一个可交付结果（完成边界清晰）；多结果/多角色/多入口形态必须拆分并回溯 US。
- **US→VS 覆盖要求**：每个 US 必须出现在 VS 的 `source_us` 或 `related_us`；覆盖表需标注 `source_us/related_us`，并遵守 L3 合并上限（≤2）。
- **单一 SN 规则**：一个 VS 仅覆盖单一 SN；上限是覆盖该 SN 的全部 US，但仍需遵守合并上限与边界清晰度。
- **SN 不跨域**：`VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN（禁止 VS 跨 SN）。

### 文档生产次序（固定）

`0 Visual UI 判定（unclear 必须 HITL） → SD → DM → CONTRACT → (UID, 条件化) → VS（最后，含 Design Inputs Index）`

**✅ 覆盖统计示例（按US→VS显式映射）**：
- requirements: US-CORE-001..US-CORE-003
- VS-CORE-001 (source_us: US-CORE-001; related_us: [US-CORE-002])
- VS-CORE-002 (source_us: US-CORE-003)
- 覆盖表需标注 source_us/related_us；L3 合并上限为 ≤2

</document-organization>

<directory-hierarchy>

### 推荐目录形状（保持简洁；便于按需加载）

```
spec/
└── design/
    ├── [system_design_file]
    ├── [data_model_file]
    ├── [contract_file]
    ├── [ui_design_file]               # 条件化
    └── [vertical_slice_file]          # 最后产出：入口收敛
```

- ✅ 拆分策略：仅允许在基础名后追加有语义的 `_[scope_token]`（族名保持一致；例如 `_auth`/`_mobile`）；禁止 `_partN`
- ❌ 禁止新增：`architecture.md` / `decision_log.md` / `integration_overview.md` 等“新宿主文件”

</directory-hierarchy>

<categorization-granularity>

### L3 分类粒度策略

- **优先“章节化”而非“文件化”**：专题内容按章节收敛到 SD（可审计、可检索、减少文件爆炸）。
- **必要拆分**：当单文件 >500 行或多域混杂，可按语义拆为 `system_design_auth.md` / `system_design_mobile.md` 等；禁止 `_partN`。

</categorization-granularity>

<interconnection-complexity>

### L3 关联复杂度约束

- 引用以“最少必要”为原则：`VS` 只索引输入；输入之间只保留必要的一致性引用。
- 引用粒度：优先引用 **Artifact ID**，其次引用相对路径；不引入跨目录的复杂引用拓扑。

</interconnection-complexity>

<artifact-completeness>

### L3 内容深度（只加深，不加种类）

- `SD`：必须包含架构总览 + 关键交互 + 关键决策（可审计）
- `DM`：必须包含关键实体/关系/约束 + 数据一致性策略（声明式）
- `CONTRACT`：必须包含接口边界 + Schema/错误码/版本策略（声明式）
- `VS`：必须汇总索引与范围边界（In Scope / Out of Scope）

</artifact-completeness>

<formalization-level>

### L3 形式化程度

- 允许使用 Mermaid/PlantUML/表格等声明式结构；禁止落入实现代码。
- 重点是“可复核口径”，不是“写得像代码”。

</formalization-level>

</craft-design-req1-l3>

---

<craft-design-req2-l3>

**设计精工_要求2_架构表达（L3）**

<architecture-structure>

### SD 承载“架构/系统视图”的建议章节（必须可审计）

在 `SD` 中建议包含（标题可等价，但必须能被检索定位）：
- `### Architecture Overview`（系统边界、模块划分、职责边界、依赖方向）
- `### Key Decisions / Trade-offs`（关键决策、备选方案、选择理由、影响范围）
- `### Interaction Flows`（关键交互时序；与 CONTRACT/DM 一致）

</architecture-structure>

<component-definition>

### 组件与边界（声明式）

- 用“职责 + 输入/输出 + 依赖方向”定义模块边界。
- 任何跨模块协作都应能在 SD 的交互步骤中找到对应位置。

</component-definition>

<interface-design>

### 接口与契约（CONTRACT）

- CONTRACT 是接口边界的权威宿主；SD 负责说明“在什么交互步骤消费哪些契约”。
- CONTRACT 必须与 DM 的字段/约束一致；SD 的交互步骤必须与 CONTRACT 的状态/错误码一致。

</interface-design>

</craft-design-req2-l3>

---

<craft-design-req3-l3>

**设计精工_要求3_技术决策（L3）**

<decision-framework>

### 决策框架（最小必需）

- 每个关键决策至少包含：背景/备选/选择/影响。
- 决策承载位置：写入 SD 的 `### Key Decisions / Trade-offs`（不新增“决策制品类型”）。

</decision-framework>

<alternative-evaluation>

### 备选方案对比（可选但推荐）

- 当存在重大风险（性能/安全/一致性/成本）时，必须写明至少 2 个备选并给出选择理由。

</alternative-evaluation>

<constraint-management>

### 约束与权衡

- 把约束与权衡“绑定到具体交互步骤/接口/数据约束”，避免空泛口号。

</constraint-management>

</craft-design-req3-l3>

---

<craft-design-req4-l3>

**设计精工_要求4_质量与协作（L3）**

<quality-assurance>

### L3 质量自检（设计阶段）

- [ ] `SD/DM/CONTRACT` 一致性可核验（字段/状态/错误码/约束）
- [ ] `VS` 含 `### 设计输入索引（Design Inputs Index）`，列出 `SD/DM/(UID)/CONTRACT` 的 ID/链接
- [ ] `VS` 含范围边界（In Scope / Out of Scope），避免“一份 VS 讲全系统”
- [ ] 不新增宿主文件；专题内容以章节方式写入 SD/DM/CONTRACT

</quality-assurance>

<drafting-refining>

### 起草/推敲建议

- 先出骨架（Front Matter + 标题结构），再补内容；优先补“可审计的最小信息”。
- 任何不确定（入口/UI/关键约束）都应 HITL，而不是模型自作主张扩写。

</drafting-refining>

<stage-verbatim-directive>

### 对 Stage 3（VERIFICATION）的逐字接口要求（Plan-only）

- Stage 3 的 GOAL/SC 默认以 US 为追溯 SSOT（`primary_us/source_us`；`source_vs` 仅可选横向校验），并在 AICTXT 固化验证组织与映射。
- Stage 3 不产出实现代码；仅固化“怎么验收/如何收集证据”。

</stage-verbatim-directive>

</craft-design-req4-l3>
