# 设计文档阶段约束原则 - L1-STREAMLINED

> **级别定位**: L1-STREAMLINED（快速迭代，VS/SD/DM/CONTRACT + UID条件化）
> **权威引用**:
> - **生产指导**: `spec_stage_crafting/CRAFT_L1_DESIGN.md`
> - **内容标准**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_DESIGN.md`
> - **命名规范**: `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` · `agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md`
> **ACA守则**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` · `agentic_spec/SPEC_ACA_L1_CHARTER.md`

---

## TL;DR · 哈将职责
- 验收哼将交付的 `spec/design/` 产物：`[vertical_slice_file]`、`[system_design_file]`、`[data_model_file]`、`[ui_design_file]`（条件化）、`[contract_file]`（核心artifact：VS/SD/DM/UID条件化/CONTRACT）
- 重点：VS 追溯 US、序列/数据与 VS 同步、KISS 原则，语言以业务为主，不得出现实现/TDD 细节
- 交付：Task-S4-4 报告，15 项检查，**三档通过**（第1组=100%、第2组=100%、第3组≥50%），未达标退回修复

---

## ✅ L1 强制验收清单（15 项）
> **宿主提醒**: 只能使用命名权威的占位符；需要拆分时沿用基础名并追加有语义的 `_[scope_token]` 后缀（例如 `_auth`/`_mobile`）；禁止 `_partN`。

### 第1组 · 结构性必须项（8项，8/8 = 100%通过，一项失败即整体失败）
1. **Artifact 组合完整**
   - `[vertical_slice_file]` 必有；SD/DM 至少各 1 份（允许与 VS 合文件但需分节）。
   - `[contract_file]` 必有（无接口边界时正文可为N/A）。
   - **UID 条件化规则（统一口径）**：以 VS 中显式 `Visual UI: yes/no` 为准；缺失或为 `unclear` 视为结构性失败。
     - `yes`: 必须存在 `[ui_design_file]`
     - `no`: 必须跳过 `[ui_design_file]`（不得产出 UID）
2. **VS Front Matter + Value Path**
   - `id: VS-<SN>-NNN`、`sn`、`source_us` 必填；正文写清 Value Path 四向度（定义见 `NAMING_CORE_CONCEPTS.md` § 1.7）。
   - `entry_points` 字段与 `spec/spec_variables.md` 的 `SPEC_PRJ_ENTRYPOINTS` 一致。
   - **SN 不跨域**：`VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN（禁止 VS 跨 SN）。
   - **SN 注册表校验**：`VS.sn` 必须已登记在 `spec/spec_artifacts_registry.md` 的 SN 注册表中（未登记即 FAIL）。
3. **UID Front Matter + 界面结构**（条件化验收）
   - **触发条件**：仅当 VS 中 `Visual UI: yes` 时验收本项；`Visual UI: no` 则本项记 N/A（跳过验收）。
   - **验收内容**:
     - Front Matter: `id: UID-{SN}-NNN`, `sn`, `source_us` 完整
     - 核心元素: 界面结构 + 关键组件 + 交互要点
     - 关联: `source_us` 指向有效US；且与对应 VS 的 `source_us` 一致
   - **失败**: `Visual UI: yes` 但缺少UID文件，或存在UID但 VS 声明 `Visual UI: no`
4. **System Design Front Matter**
   - 若存在 SD：`doc_type: system_design`、`sn`、`source_us`；泳道/消息顺序完整。
   - 若项目无交互，VS 中写明"无交互时序（无SD）"，本项记 N/A（需证据）。
5. **Data Model Front Matter**
   - `doc_type: data_model`、`sn`、`source_us`；实体与关系描述完整。
   - 无新增数据时在 VS/DM 中说明原因。
6. **CONTRACT Front Matter + 接口定义**（必需；L1深度）
   - `id: CONTRACT-{SN}-NNN`、`sn`、`source_us`；正文包含接口定义、数据格式、错误处理。
   - 无接口边界时可写 `N/A - 本模块无接口边界`。
7. **Artifact Host File 命名**
   - 仅允许 `vertical_slice*.md`、`system_design*.md`、`data_model*.md`、`ui_design*.md`、`contract*.md` 族名。
   - 🚨 禁止用 artifact ID 作为宿主文件名（如 `VS-*.md` / `SD-*.md` / `DM-*.md` / `UID-*.md` / `CONTRACT-*.md`），发现即判 ❌。
   - 禁止 `vs-auth.md`、`design_notes.md` 等自由命名。
8. **Registry 同步**
   - **验收口径**: `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` Section 5（结构/格式/Stage标题/ID格式）
   - 条目格式为 `- {ARTIFACT_ID}: {相对路径}, {标题}`（路径相对 `spec/`）；registry 仅记录 ID/相对路径/标题，不记录 `sn/source_*/related_*`
   - 同步更新 DESIGN 的 `{max}` 与“最后更新”；报告列出抽查条目
   - 同步校验：`spec/spec_variables.md` 通过 `spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` Section 5；`spec/spec_dashboard.md` 通过 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md` Section 5

### 第2组 · 核心质量项（5项，≥5/5 = 100%通过，未达标退回修复）
9. **US→VS 覆盖**
   - `spec/requirements/` 中每个 `US-*` 至少出现在一个 VS 的 `source_us` 或 `related_us` 中。
   - 必须给出 US→VS 显式映射（标注 source_us/related_us）；仅统计 VS 数量不构成覆盖。
   - 遗漏即为致命错误。
   - **颗粒度护栏**：每个 VS 仅表达一个可交付结果（完成边界清晰）；若出现多结果/多角色/多入口形态，判 ❌ 并要求拆分 VS 与回溯 US。
   - **单一 SN 规则**：VS 不得跨 SN（`source_us/related_us` 必须同 SN）；一个 VS 仅覆盖单一 SN。
   - **同 SN 过大拆分**：同一 SN 内若 US 过多/目标过杂，导致 VS 无法用一句话描述可交付结果或 D1-D4 变成清单，必须拆分 VS。
10. **VS→SD 联动**
   - SD（若存在）描述 VS 对应的交互与关键取舍；没有 SD 的 VS 需在正文写"无交互时序"（或等价说明）。
11. **VS→DM 联动**
    - VS 中涉及的数据实体必须在 DM 中出现；若不涉及数据，需写"只读流程"。
12. **UID覆盖VS-D1 + 可实现性**（条件化验收）
    - **触发条件**: UID文件存在
    - **验收内容**:
      - 每个VS-D1的UI交互点在UID中有对应设计
      - 设计规范可转换为代码（组件库明确、尺寸数值化）
      - 职责边界清晰（UID无业务逻辑，VS-D1无视觉细节）
    - **示例检查**:
      - VS-D1: "点击登录按钮" → UID: "登录按钮组件：主按钮×1"
      - VS-D1: "显示错误提示" → UID: "错误提示：红色文本"
13. **KISS + Vertical Slice**
    - VS 中需保持简单直观，说明"最小可行实现"，不得引入复杂分层或模块设计。
    - 发现多级图示或抽象层级>2 视为偏离。
    - **颗粒度硬护栏（仅看输出结果，不依赖 CRAFT 过程）**：
      - 每个 VS 必须能写清 D1-D4 的闭环，且 D4 为可核验的用户可感知结果；缺任何一维视为“切片不可落地”。
      - 一个 VS 只应对应一个可交付结果/完成边界；若同一 VS 同时包含两个独立结果（例如"登录成功"+"找回密码成功"）必须拆分。
      - 一个 VS 不应混入多个主要角色（例如用户/管理员各自目标）；混入则拆分或分别建 VS。
      - 若 VS 试图覆盖多个入口形态（Web/CLI/Job 混写）导致 D1 变成“入口清单”，视为过大，必须拆分。
      - 若 VS 覆盖多个 US（Front Matter 出现 `related_us`），则 **US 总数（source_us + related_us）≤4**，且必须在 VS 正文明示覆盖范围（或等价字段），否则视为追溯不完整。

### 第3组 · 增强治理项（2项，≥1/2 = ≥50%通过，未达标警告可放行）
14. **业务语言 ≥80%**
    - VS/SD/DM/UID 主要使用业务词；出现 `API/JSON/SQL` 等需附业务解释。
    - 有代码/命令行即判 ❌。
15. **Entry Point 可读性**
    - VS `entry_points` 列表使用业务语言（示例：`name: Dashboard entry`），并与 `spec/spec_variables.md` 标签匹配。

---

## ⚙️ 验收次序
> **目标**：顺序与 CRAFT 生产流程一致，阻断错误向后传递（本节仅描述验收执行顺序；固定生产次序见 CRAFT）。

1. **第一轮 · 结构性检查** → 检查第1组（1-8）：Artifact组合、VS/UID/SD/DM/CONTRACT Front Matter、Artifact Host File命名、Registry
   - ⛔ 任一失败 → 立即退回，不继续后续验收
2. **第二轮 · 核心质量检查** → 检查第2组（9-13）：US→VS覆盖、VS→SD/DM联动、UID覆盖VS-D1、KISS原则
   - ⚠️ <100%（<5/5）→ 质量不足 → 退回修复
3. **第三轮 · 增强治理检查** → 检查第3组（14-15）：业务语言、Entry Point可读性
   - 💡 <50%（<1/2）→ 警告 → 可放行但需记录改进项

> **放行条件（三档独立判断）**：
> - ✅ 第1组 = 100%（8/8）
> - ✅ 第2组 = 100%（5/5）
> - ✅ 第3组 ≥ 50%（≥1/2）

---

## 📋 报告模板
```markdown
## 📋 CONSTRAINT验收报告 - L1 Design - 第{N}轮

**验收对象**: spec/design/（VS/UID/SD/DM/CONTRACT 宿主共 X 份）
**执行依据**: CONSTRAINT_L1_DESIGN.md（15项，三档验收）

### 第1组 · 结构性必须项（8/8 = 100%，一项失败即整体失败）
1. [✅/❌] Artifact 组合完整
2. [✅/❌] VS Front Matter + Value Path
3. [✅/❌/N/A] UID Front Matter + 界面结构（条件化验收）
4. [✅/❌] System Design Front Matter
5. [✅/❌] Data Model Front Matter
6. [✅/❌] CONTRACT Front Matter + 接口定义
7. [✅/❌] Artifact Host File 命名
8. [✅/❌] Registry 同步
**第1组通过**: {P1}/8 = {Z1}%

### 第2组 · 核心质量项（≥5/5 = 100%，未达标退回修复）
9. [✅/❌] US→VS 覆盖
10. [✅/❌] VS→SD 联动
11. [✅/❌] VS→DM 联动
12. [✅/❌/N/A] UID覆盖VS-D1 + 可实现性（条件化验收）
13. [✅/❌] KISS + Vertical Slice
**第2组通过**: {P2}/5 = {Z2}%

### 第3组 · 增强治理项（≥1/2 = ≥50%，未达标警告可放行）
14. [✅/❌] 业务语言 ≥80%
15. [✅/❌] Entry Point 可读性
**第3组通过**: {P3}/2 = {Z3}%

### 三档验收结果
- **第1组（结构性）**: {Z1}% [✅ 100% / ❌ <100%]
- **第2组（核心质量）**: {Z2}% [✅ 100% / ❌ <100%]
- **第3组（增强治理）**: {Z3}% [✅ ≥50% / ⚠️ <50%]

### 失败项详单
- 验收项X: 失败原因 + 证据（文件/行号）+ 修复建议

### 结论
[✅ / ❌] （三档全部达标 → ✅，否则 ❌ 并回传整改建议）
```

---

## 🛠️ 执行提示
- Entry points 以业务名称描述，不写 URL 或路由。  
- 缺少 SD/DM 时必须在 VS/DM 文件中标注原因，否则不可标 N/A。  
- Registry 抽查建议：VS×2 + SD×1 + DM×1 + CONTRACT×1，核对条目（ID+相对路径+标题）与 DESIGN 的 `{max}` 同步。  
- 出现测试/实现/命令行内容立即 HITL。

---

*L1 哈将确保“最小设计 = 可落地 VS + 基础交互/数据”。哼将负责填充具体设计细节。*
