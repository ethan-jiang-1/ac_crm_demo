# 设计文档阶段约束原则 - L3-RIGOROUS

> **级别定位**: L3-RIGOROUS（严格流程级，三层追溯 + 决策记录）
> **权威引用**:
> - **生产指导**: `spec_stage_crafting/CRAFT_L3_DESIGN.md`
> - **内容标准**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_DESIGN.md`
> - **命名规范**: `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` · `agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md`
> **ACA守则**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` · `agentic_spec/SPEC_ACA_L3_CHARTER.md`

---

## TL;DR · 哈将职责
- 目标：确认 VS / UID（条件化） / SD / DM / CONTRACT 五个宿主与 CRAFT_L3_DESIGN 保持一一对应；关键取舍写入 SD 并可审计
- 关注：追溯主线（US→VS）、KISS 原则、合规与性能章节、关键取舍记录（写入 SD）、接口契约准备、审计级UI设计
- 交付：Task-S4-4 验收报告（22 项检查），**三档通过**（第1组=100%、第2组≥90%、第3组=100%），未达标退回修复

> **🌐 行业标准对齐**:
> L3验收标准基于 **End-to-End Traceability（端到端追溯性）**行业实践，确保设计文档符合ISO 26262、DO-178C等审计和合规标准。端到端追溯（US→VS→GOAL/SC）建立完整的需求→设计→实现追溯链路，关键取舍在 SD 中显性记录并可审计，支持正向和反向的双向追溯查询。

---

## ✅ L3 强制验收清单（22 项）
> **宿主提醒**: `spec/design/` 只允许 `[vertical_slice_file]`、`[ui_design_file]`（条件化）、`[system_design_file]`、`[data_model_file]`、`[contract_file]` 五个族群。需要拆分时仅允许追加有语义的 `_[scope_token]` 后缀（例如 `_auth`/`_mobile`），基础名保持不变；禁止 `_partN`。

### 第1组 · 结构性必须项（9项，9/9 = 100%通过，一项失败即整体失败）
1. **Artifact 组合完整**
   - VS、SD、DM、CONTRACT 每类至少一份；可选章节（集成、性能、安全等）只能写在这些宿主内部。
   - **UID 条件化规则（统一口径）**：以 VS 中显式 `Visual UI: yes/no` 为准；缺失或为 `unclear` 视为结构性失败。
     - `yes`: 必须存在 `[ui_design_file]`
     - `no`: 必须跳过 `[ui_design_file]`（不得产出 UID）
2. **VS Front Matter + Value Path**
   - `id/sn/source_us` 完整；`entry_points` 与 `spec/spec_variables.md` 一致。
   - Value Path 四向度（定义见 `NAMING_CORE_CONCEPTS.md` § 1.7）+ `governance` 字段（若存在）写明风险/审批结果。
   - **SN 不跨域**：`VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN（禁止 VS 跨 SN）。
   - **SN 注册表校验**：`VS.sn` 必须已登记在 `spec/spec_artifacts_registry.md` 的 SN 注册表中（未登记即 FAIL）。
3. **UID Front Matter + 设计系统 + 审计级无障碍**（条件化验收）
   - **触发条件**：仅当 VS 中 `Visual UI: yes` 时验收本项；`Visual UI: no` 则本项记 N/A（跳过验收）。
   - **验收内容**:
     - Front Matter: `id: UID-{SN}-NNN`, `sn`, `source_us`, `related_dm`（可选）, （不使用额外追溯字段；相关取舍写入UID正文或SD的Key Decisions/Tradeoffs）完整
     - L3核心要素: 界面结构 + 关键组件(8+状态机) + 交互要点 + 组件库完整 + Design Token系统 + WCAG 2.1 AAA 审计级无障碍等级 + 设计系统版本
     - 关联: `source_us` 指向有效US且与对应 VS 的 `source_us` 一致；related_dm（若存在）指向相关数据模型，关键取舍与证据指针写入UID正文（或写入SD的Key Decisions/Tradeoffs）
   - **失败**: `Visual UI: yes` 但缺少UID文件，或存在UID但 VS 声明 `Visual UI: no`；或UID内容深度不足（缺少Design Token/8+状态机/WCAG AAA/设计系统版本/关键取舍记录）
4. **System Design Front Matter**
   - `id: SD-<SN>-NNN`、`sn`、`source_us` 必填；正文包含交互时序（同步/异步、异常通道）+ 架构概览/关键取舍。
   - 大型系统允许多文件，但必须引用 VS 编号。
5. **Data Model Front Matter**
   - `doc_type: data_model`、`sn`、`source_us` 必填；实体包含键/约束/生命周期描述。
   - 覆盖多个US时，用 `related_us: [...]` 列出。
   - 若存在跨域实体，使用 `sn: CORE` 并在正文注明协作域。
6. **System Design 架构概览与取舍（审计级）**
   - SD 正文必须包含"分层/组件依赖/集成接口/非功能映射"四节（或等价内容）；对每条 NFR 给出映射组件。
7. **System Design Key Decisions/Tradeoffs**
   - SD 正文必须包含 Key Decisions/Tradeoffs 小节：Context / Decision / Consequences / Evidence。
   - 每项决策需给出证据指针（调研、benchmark、法规等）。
8. **CONTRACT Front Matter + 接口契约定义**（必需；L3深度）
   - `id: CONTRACT-{SN}-NNN`、`sn`、`source_us`；正文包含接口定义、数据格式、错误处理、版本管理、SLA保障。
   - L3增强：需包含形式化验证支持、审计追溯能力、第三方溯源验证。
   - 无接口边界时可写 `N/A - 本模块无接口边界`，但必须详细说明边界情况和豁免理由。
9. **Artifact Host File 命名**
   - 仅允许 `vertical_slice*.md`、`ui_design*.md`、`sequence_diagram*.md`、`data_model*.md`、`architecture*.md`、`architecture_decision_records*.md`、`contract*.md` 系列。
   - 🚨 禁止用 artifact ID 作为宿主文件名（如 `VS-*.md` / `SD-*.md` / `DM-*.md` / `UID-*.md` / `CONTRACT-*.md`），发现即判 ❌。
   - 不允许 `adr_decisions.md`、`design_notes.md`、`VS-auth-001.md` 等自由命名。

### 第2组 · 核心质量项（11项，≥10/11 = ≥90%通过，未达标退回修复）
10. **US→VS 多重覆盖**
   - 所有 `US-*` 必须出现在 VS 的 `source_us` 或 `related_us` 中；`source_us` 为主锚定，覆盖多个 US 时用 `related_us` 列出其余 ID。
   - 必须给出 US→VS 显式映射（标注 source_us/related_us），确保可审计。
   - 对未覆盖 US 列清单即判 ❌。
   - **颗粒度护栏**：每个 VS 仅表达一个可交付结果（完成边界清晰）；若出现多结果/多角色/多入口形态，判 ❌ 并要求拆分 VS 与回溯 US。
   - **单一 SN 规则**：VS 不得跨 SN（`source_us/related_us` 必须同 SN）；一个 VS 仅覆盖单一 SN。
   - **同 SN 过大拆分**：同一 SN 内若 US 过多/目标过杂，导致 VS 无法用一句话描述可交付结果或 D1-D4 变成清单，必须拆分 VS。
11. **VS→SD/DM 一致性（为后续 VERIFICATION 的 GOAL/SC 准备验证焦点）**
    - 每个 VS 在 SD/DM 中明确其可验证点：SD 说明关键场景与异常路径，DM 说明关键数据/约束；并在 SD/CONTRACT 或正文注明预期验证焦点（供后续 GOAL/SC 与 AICTXT 的 Verification Mapping 使用）。
    - 若 VS 标记"数据只读"，需写明无 DM 变更的原因；若不涉及数据，需写"只读流程"。
12. **KISS + Vertical Slice**
    - VS 保持简单直观，说明"最小可行实现"，不得引入复杂分层或模块设计。
    - 发现多级图示或抽象层级>2 视为偏离。
    - **颗粒度护栏（仅看输出结果，不依赖 CRAFT 过程）**：
      - 每个 VS 必须能写清 D1-D4 的闭环，且 D4 为可核验结果；只给 UI/API/表结构清单视为“不是 VS”。
      - 一个 VS 只应对应一个可交付结果/完成边界；出现多个独立结果 → 必须拆分 VS。
      - 每个 VS 必须显式声明边界（`In Scope / Out of Scope` 或等价段落），用于第三方审计核验。
      - 若 VS 覆盖多个 US（Front Matter 出现 `related_us`），则 **US 总数（source_us + related_us）≤2**，且必须在正文写明合并理由与覆盖范围（否则视为审计不可核验）。
      - 若同一 VS 需要大量“关键取舍”才能支撑其核心路径，通常意味着切片边界过大或决策面过宽：先收窄/拆分切片边界→再收敛 SD 的取舍范围。
13. **System Design & CONTRACT 协同**
    - SD 描述组件接口位置/调用关系与架构概览，CONTRACT artifact定义完整接口规范（已在DESIGN阶段完成）；必须提及版本/协商策略。
    - 检查SD（架构概览/关键取舍）与CONTRACT是否列出外部系统、协议、故障模式。
14. **UID覆盖VS-D1 + Design Token + WCAG AAA**（条件化验收）
    - **触发条件**: UID文件存在
    - **验收内容**:
      - 每个VS-D1的UI交互点在UID中有对应设计
      - Design Token系统完整（颜色/字体/间距/阴影/动画Token化），组件8+状态机完整（默认/悬停/按下/聚焦/禁用/加载/成功/失败...）
      - 审计级无障碍：WCAG 2.1 AAA标记，所有交互组件有键盘访问、屏幕阅读器支持、高对比度模式说明
      - 关键取舍：在UID正文记录设计系统/无障碍相关取舍与证据指针（例如：采用Material Design 3.0 的理由）
      - 设计系统版本：明确标注使用的设计系统版本（如"Material Design 3.0"、"Ant Design 5.x"）
      - 职责边界清晰（UID无业务逻辑，VS-D1无视觉细节）
    - **示例检查**:
      - VS-D1: "点击登录按钮" → UID: "主按钮：8状态机定义，颜色使用Token $primary-500，高度使用Token $button-height-md，符合WCAG AAA 4.5:1对比度，键盘Enter触发，屏幕阅读器标签'登录按钮'，（不使用额外追溯字段；取舍写入正文）"
      - VS-D1: "显示错误提示" → UID: "错误提示：颜色Token $error-500，字体Token $font-size-sm，支持高对比度模式，ARIA role='alert'"
15. **CONTRACT 完整性与追溯**（L3新增）
    - CONTRACT包含完整的接口定义、Schema、错误处理（≥5种场景）、SLA承诺（P95/P99延迟、可用性）。
    - 版本管理和废弃策略明确。
    - source_us字段正确关联US。
    - 支持形式化验证、契约测试覆盖率≥90%。
16. **NFR 对应与护栏**
    - 每条关键 NFR（性能/安全/可用性/合规）在 SD 中映射到具体组件/机制（架构概览/取舍/门禁口径）；无映射即判 ❌。
17. **多入口设计与容灾**
    - GUI/API/Job 等入口在 VS `entry_points` 与 SD 中均有描述，并注明容错或降级策略。
18. **Key Decisions/Tradeoffs 覆盖面（写入SD）**
    - 对以下场景至少一条“关键取舍”条目：技术栈选型、数据一致性策略、跨系统集成、防故障或合规要求。
    - 每条取舍需写明状态（proposed/accepted/deprecated 等）与下一步。
19. **Registry 与追溯**
    - **验收口径**: `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` Section 5（结构/格式/Stage标题/ID格式）
    - 条目格式为 `- {ARTIFACT_ID}: {相对路径}, {标题}`（路径相对 `spec/`）；registry 仅记录 ID/相对路径/标题，不记录 `sn/source_*/related_*`
    - 同步更新 DESIGN 的 `{max}` 与“最后更新”；报告附抽查条目（追溯字段在宿主文件 Front Matter 核验）
    - 同步校验：`spec/spec_variables.md` 通过 `spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` Section 5；`spec/spec_dashboard.md` 通过 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md` Section 5
20. **Decisions→Verification 钩子（写入SD/AICTXT）**
    - 关键取舍需指向后续执行位置（GOAL/CONTRACT/SC），可通过正文说明（不新增追溯字段）。缺失则判 ❌（无落地风险）。

### 第3组 · 增强治理项（2项，≥2/2 = 100%通过，未达标警告可放行）
21. **业务/技术语言比例**
    - 业务:技术 ≈ 60:40；技术术语必须附业务目的，禁止代码/命令。
    - 抽查 VS/UID/SD 段落，若发现代码片段立即退回。
22. **合规/风险记录**
    - SD 提供风险表或审批结论（例如 PCI、GDPR、审计要求）；如项目无需合规，需在 SD 中写明理由。

---

## ⚙️ 验收次序
> **目标**：顺序与 CRAFT 生产流程一致，阻断错误向后传递（本节仅描述验收执行顺序；固定生产次序见 CRAFT）。

1. **第一轮 · 结构性检查** → 检查第1组（1-9）：Artifact组合、VS/UID/SD/DM/CONTRACT Front Matter、Artifact Host File命名
   - ⛔ 任一失败 → 立即退回，不继续后续验收
2. **第二轮 · 核心质量检查** → 检查第2组（10-20）：US→VS多重覆盖、VS→SD/DM一致性（为后续 GOAL/SC 准备）、KISS原则、System Design协同、UID覆盖VS-D1、CONTRACT完整性、NFR护栏、多入口设计、Registry追溯、关键取舍→Verification Mapping钩子
   - ⚠️ <90%（<10/11）→ 质量不足 → 退回修复
3. **第三轮 · 增强治理检查** → 检查第3组（21-22）：业务/技术语言比例、合规/风险记录
   - 💡 <100%（<2/2）→ 警告 → 可放行但需记录改进项

> **放行条件（三档独立判断）**：
> - ✅ 第1组 = 100%（9/9）
> - ✅ 第2组 ≥ 90%（≥10/11）
> - ✅ 第3组 = 100%（2/2）

---

## 📋 报告模板
```markdown
## 📋 CONSTRAINT验收报告 - L3 Design - 第{N}轮

**验收对象**: spec/design/（VS/UID/SD/DM/CONTRACT 宿主共 X 份）
**执行依据**: CONSTRAINT_L3_DESIGN.md（22项，三档验收）

### 第1组 · 结构性必须项（9/9 = 100%，一项失败即整体失败）
1. [✅/❌] Artifact 组合完整
2. [✅/❌] VS Front Matter + Value Path
3. [✅/❌/N/A] UID Front Matter + 设计系统 + 审计级无障碍（条件化验收）
4. [✅/❌] System Design Front Matter
5. [✅/❌] Data Model Front Matter
6. [✅/❌] System Design 架构概览与取舍（审计级）
7. [✅/❌] SD Key Decisions/Tradeoffs
8. [✅/❌] CONTRACT Front Matter + 接口契约定义
9. [✅/❌] Artifact Host File 命名
**第1组通过**: {P1}/9 = {Z1}%

### 第2组 · 核心质量项（≥10/11 = ≥90%，未达标退回修复）
10. [✅/❌] US→VS 多重覆盖
11. [✅/❌] VS→SD/DM 一致性（为后续 GOAL/SC 准备）
12. [✅/❌] KISS + Vertical Slice
13. [✅/❌] System Design & CONTRACT 协同
14. [✅/❌/N/A] UID覆盖VS-D1 + Design Token + WCAG AAA（条件化验收）
15. [✅/❌] CONTRACT 完整性与追溯
16. [✅/❌] NFR 对应与护栏
17. [✅/❌] 多入口设计与容灾
18. [✅/❌] Key Decisions/Tradeoffs 覆盖面
19. [✅/❌] Registry 与追溯
20. [✅/❌] Decisions→Verification 钩子
**第2组通过**: {P2}/11 = {Z2}%

### 第3组 · 增强治理项（≥2/2 = 100%，未达标警告可放行）
21. [✅/❌] 业务/技术语言比例
22. [✅/❌] 合规/风险记录
**第3组通过**: {P3}/2 = {Z3}%

### 三档验收结果
- **第1组（结构性）**: {Z1}% [✅ 100% / ❌ <100%]
- **第2组（核心质量）**: {Z2}% [✅ ≥90% / ❌ <90%]
- **第3组（增强治理）**: {Z3}% [✅ 100% / ⚠️ <100%]

### 失败项详单
- 验收项X: 失败原因 + 证据（文件/行号）+ 修复建议

### 结论
[✅ / ❌] （三档全部达标 → ✅，否则 ❌ 并回传整改建议）
```

---

## 🛠️ 执行提示
- **Entry points 业务名称**: 使用业务语言（如"Dashboard entry"），不写 URL 或路由。
- **KISS 检查**: VS 保持简单直观，抽象层级不超过2层，发现多级图示立即标记。
- **只读流程标注**: VS 若不涉及数据，需在 VS 或 DM 中写"只读流程"。
- **豁免记录**: 某些 VS 无序列图或无新数据结构时，需在 VS 正文写明理由，否则验收不可标 N/A。
- **冲突检查**: SD 的关键取舍若与 VS/CONTRACT 不一致需在报告中指明冲突点，阻断后续 VERIFICATION。
- **合规证据**: 对法规/审计要求，引用外部文档可写成"参见 compliance/PCI.md 第2节"。
- **Entry Points 同步**: 与 `spec/spec_variables.md` 中的标签保持同步；GUI + API 并存时至少列出主页与核心 API。
- **Registry 抽查**: 至少抽查 1 条 SD + 1 条 CONTRACT + 1 条 VS，核对 registry 条目（ID+相对路径+标题）与宿主文件 Front Matter 一致；并核对 DESIGN 的 `{max}` 与“最后更新”已同步。
- **HITL 触发**: 缺少任一宿主、SD 的关键取舍信息不足、或无法证明 US 覆盖时立即停止并请求人工介入。

---

*L3 哈将关注“全链路追溯 + 决策存证”。哼将负责具体设计与技术细节。*
