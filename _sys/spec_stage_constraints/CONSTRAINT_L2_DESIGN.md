# 设计文档阶段约束原则 - L2-BALANCED

> **级别定位**: L2-BALANCED（标准流程级，平衡质量与效率）
> **权威引用**:
> - **生产指导**: `spec_stage_crafting/CRAFT_L2_DESIGN.md`
> - **内容标准**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_DESIGN.md`
> - **命名规范**: `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` · `agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md`
> **ACA守则**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` · `agentic_spec/SPEC_ACA_L2_CHARTER.md`

---

## TL;DR · 哈将职责
- 只验收哼将交付的六个 DESIGN 宿主：`[vertical_slice_file]`、`[ui_design_file]`（条件化）、`[system_design_file]`、`[data_model_file]`、`[contract_file]`（核心宿主：VS/UID条件化/SD/DM/CONTRACT）
- 目标：端到端 Vertical Slice → UI设计 → 序列 → 数据 → 架构全部对齐，KISS 原则，语言 8:2（业务:技术），无实现细节
- 交付：Task-S4-4 验收报告（19 项检查），**三档通过**（第1组=100%、第2组≥88%、第3组=100%），未达标退回修复

> **🌐 行业标准对齐**:
> L2验收标准基于 **Value Stream Mapping（价值流图）**方法论，通过value_path四向度和VS→SD/DM链路确保从需求到设计的完整价值流追溯，支持团队协作和标准化流程。

---

## ✅ L2 强制验收清单（19 项）
> **宿主提醒**: 所有文件必须位于 `spec/design/`，并沿用命名权威占位符。需要拆分时只允许追加有语义的 `_[scope_token]` 后缀（例如 `vertical_slice_auth.md`）；禁止 `_partN`。

### 第1组 · 结构性必须项（9项，9/9 = 100%通过，一项失败即整体失败）
1. **Artifact 组合完整**
   - `[vertical_slice_file]`、`[system_design_file]`、`[data_model_file]`、`[contract_file]` 均存在。
   - **UID 条件化规则（统一口径）**：以 VS 中显式 `Visual UI: yes/no` 为准；缺失或为 `unclear` 视为结构性失败。
     - `yes`: 必须存在 `[ui_design_file]`
     - `no`: 必须跳过 `[ui_design_file]`（不得产出 UID）
   - 可选内容必须写在这六个宿主内部（例如接口、性能、安全章节），严禁额外创建 `system_integration.md`。
2. **VS Front Matter + Source**
   - `id: VS-<SN>-NNN`、`sn`、`source_us` 全量存在。
   - Value Path 四向度（交互/数据/后端/反馈，定义见 `NAMING_CORE_CONCEPTS.md` § 1.7）写在正文，`entry_points` 字段同步 `spec/spec_variables.md` 中的 `SPEC_PRJ_ENTRYPOINTS`。
   - **SN 不跨域**：`VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN（禁止 VS 跨 SN）。
   - **SN 注册表校验**：`VS.sn` 必须已登记在 `spec/spec_artifacts_registry.md` 的 SN 注册表中（未登记即 FAIL）。
3. **UID Front Matter + 组件规范 + 可访问性**（条件化验收）
   - **触发条件**：仅当 VS 中 `Visual UI: yes` 时验收本项；`Visual UI: no` 则本项记 N/A（跳过验收）。
   - **验收内容**:
     - Front Matter: `id: UID-{SN}-NNN`, `sn`, `source_us`, `related_dm`（可选）完整
     - L2核心要素: 界面结构 + 关键组件(3状态) + 交互要点 + 组件库说明 + 视觉规范（字体/颜色/间距）+ WCAG 2.1 AA 无障碍等级
     - 关联: `source_us` 指向有效US且与对应 VS 的 `source_us` 一致；related_dm（若存在）指向相关数据模型
   - **失败**: `Visual UI: yes` 但缺少UID文件，或存在UID但 VS 声明 `Visual UI: no`；或UID内容深度不足（缺少组件库/视觉规范/无障碍等级）
4. **System Design Front Matter**
   - `id: SD-<SN>-NNN`、`sn`、`source_us` 必填；正文包含交互时序（参与者/消息顺序）+ 架构概览/关键取舍（放在SD中）。
   - 若项目无交互（例如 batch），在 VS 中注明 `entry_points: []`，本项记 N/A。
5. **Data Model Front Matter**
   - `doc_type: data_model`、`sn`、`source_us` 必填；实体-关系-约束三段齐备，SN 表示业务域。
   - 覆盖多个US时，用 `related_us: [...]` 列出。
   - NFR 关联用 `related_nfr` 或正文描述。
6. **System Design 架构概览与取舍**
   - SD 正文必须包含“分层结构 / 组件职责 / 技术选型取舍 / 集成触点”四节（或等价内容），且与 VS/DM/CONTRACT 的事实一致。
7. **CONTRACT Front Matter + 接口契约定义**（必需；L2深度）
   - `id: CONTRACT-{SN}-NNN`、`sn`、`source_us`；正文包含接口定义、数据格式、错误处理、版本管理。
   - 无接口边界时可写 `N/A - 本模块无接口边界`，但必须说明边界情况。
8. **Artifact Host File 命名**
   - 仅允许 `vertical_slice*.md`、`system_design*.md`、`data_model*.md`、`ui_design*.md`、`contract*.md` 族名。
   - 🚨 禁止用 artifact ID 作为宿主文件名（如 `VS-*.md` / `SD-*.md` / `DM-*.md` / `UID-*.md` / `CONTRACT-*.md`），发现即判 ❌。
   - 拆分文件仅允许追加有语义的 `_[scope_token]` 后缀（例如 `_auth`/`_mobile`），不得出现 `vs-auth.md`、`design_v2.md` 等自由命名；禁止 `_partN`。
9. **Registry 同步**
   - **验收口径**: `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` Section 5（结构/格式/Stage标题/ID格式）
   - 条目格式为 `- {ARTIFACT_ID}: {相对路径}, {标题}`（路径相对 `spec/`）；registry 仅记录 ID/相对路径/标题，不记录 `sn/source_*/related_*`
   - 同步更新 DESIGN 的 `{max}` 与“最后更新”；报告需列出抽查记录
   - 同步校验：`spec/spec_variables.md` 通过 `spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` Section 5；`spec/spec_dashboard.md` 通过 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md` Section 5

### 第2组 · 核心质量项（8项，≥7/8 = ≥88%通过，未达标退回修复）
10. **US→VS 覆盖率**
   - `spec/requirements/` 中的每个 `US-*` 至少出现在一个 VS 的 `source_us` 或 `related_us` 中，允许多对一但不允许遗漏。
   - 必须给出 US→VS 显式映射（标注 source_us/related_us）；列出缺口即为致命错误。
   - **颗粒度护栏**：每个 VS 仅表达一个可交付结果（完成边界清晰）；若出现多结果/多角色/多入口形态，判 ❌ 并要求拆分 VS 与回溯 US。
   - **单一 SN 规则**：VS 不得跨 SN（`source_us/related_us` 必须同 SN）；一个 VS 仅覆盖单一 SN。
   - **同 SN 过大拆分**：同一 SN 内若 US 过多/目标过杂，导致 VS 无法用一句话描述可交付结果或 D1-D4 变成清单，必须拆分 VS。
11. **VS→SD 对齐**
    - 每个核心 VS 都有对应的 SD 交互链路（无需在 SD 中反向引用 VS）。
    - 验收定位方式：优先通过 VS 的 Design Inputs Index 定位对应 SD；或用 SD 的 `source_us/related_us` 与 VS 的 `source_us` 做一致性核对。
    - 若某 VS 明确声明"后台作业，无序列图"，需在 VS 正文标注原因，验收时记已豁免。
12. **VS→DM 映射**
    - 数据模型包含 VS 中提到的实体/事件，且描述引用相同 SN。没有实体的 VS 必须写明"无新增数据持久化"。
    - 若不涉及数据，需在 VS 或 DM 中写"只读流程"。
13. **UID覆盖VS-D1 + 组件库映射 + 无障碍对齐**（条件化验收）
    - **触发条件**: UID文件存在
    - **验收内容**:
      - 每个VS-D1的UI交互点在UID中有对应设计
      - 组件库3状态完整（默认/悬停/禁用或等效），视觉规范数值化（字体px、颜色hex、间距数值）
      - 无障碍等级标记 WCAG 2.1 AA，关键交互点有键盘访问说明
      - 职责边界清晰（UID无业务逻辑，VS-D1无视觉细节）
    - **示例检查**:
      - VS-D1: "点击登录按钮" → UID: "主按钮：默认#1890FF/悬停#40A9FF/禁用#D9D9D9，高度40px"
      - VS-D1: "显示错误提示" → UID: "错误提示：红色#FF4D4F，字体14px，支持屏幕阅读器"
14. **KISS + Vertical Slice**
    - VS 保持简单直观，说明"最小可行实现"，不得引入复杂分层或模块设计。
    - 发现多级图示或抽象层级>2 视为偏离。
    - **颗粒度护栏（仅看输出结果，不依赖 CRAFT 过程）**：
      - 每个 VS 必须能写清 D1-D4 的闭环，且 D4 为可核验结果；只给 UI/API/表结构清单视为“不是 VS”。
      - 一个 VS 只应对应一个可交付结果/完成边界；出现多个独立结果 → 必须拆分 VS。
      - 若 VS 覆盖多个 US（Front Matter 出现 `related_us`），则 **US 总数（source_us + related_us）≤3**，且必须在 VS 正文写清覆盖边界（避免遗漏与误合并）。
      - VS 的边界应收敛到“少数且可命名”的关键组件/模块；若需要跨越过多模块才能讲清楚，通常是切片边界过大（先收窄/拆分切片边界→再相应调整 SD/CONTRACT）。
15. **System Design 层次与模块化**
    - 说明 Vertical Slice 如何穿透层次（前端 / 应用 / 数据 / 外部集成），并指出模块边界。检查 L2 需要的"模块间接口 + 版本协同"说明是否存在。
16. **技术选型阈值**
    - 主技术栈写在 SD 的"技术选型"或"关键取舍"章节，给出 1-2 句话解释业务理由（如"选用消息队列以保障库存一致"）。
17. **Entry Point 联动**
    - 若 `spec/spec_variables.md` 标记入口存在，VS 的 `entry_points` 字段必须列出 name/type/category/trigger，并与 SD 中的入口描述一致。

### 第3组 · 增强治理项（2项，≥2/2 = 100%通过，未达标警告可放行）
18. **业务/技术语言比例**
    - 检查样本段落（VS/UID/SD）确认技术术语密度 ≤20%，并附业务解释。纯技术段落或代码片段一律判 ❌。
19. **边界合规**
    - DESIGN 文档不得包含测试执行、实现步骤、命令行或 API 代码。发现 `AuthService.login()`、curl 脚本等立即 HITL。

---

## ⚙️ 验收次序
> **目标**：顺序与 CRAFT 生产流程一致，阻断错误向后传递（本节仅描述验收执行顺序；固定生产次序见 CRAFT）。

1. **第一轮 · 结构性检查** → 检查第1组（1-9）：Artifact组合、VS/UID/SD/DM/CONTRACT Front Matter、Artifact Host File命名、Registry
   - ⛔ 任一失败 → 立即退回，不继续后续验收
2. **第二轮 · 核心质量检查** → 检查第2组（10-17）：US→VS覆盖、VS→SD/DM对齐、UID覆盖VS-D1、KISS原则、System Design层次、技术选型、CONTRACT完整性、Entry Point
   - ⚠️ <88%（<7/8）→ 质量不足 → 退回修复
3. **第三轮 · 增强治理检查** → 检查第3组（18-19）：业务/技术语言比例、边界合规
   - 💡 <100%（<2/2）→ 警告 → 可放行但需记录改进项

> **放行条件（三档独立判断）**：
> - ✅ 第1组 = 100%（9/9）
> - ✅ 第2组 ≥ 88%（≥7/8）
> - ✅ 第3组 = 100%（2/2）

---

## 📋 报告模板
```markdown
## 📋 CONSTRAINT验收报告 - L2 Design - 第{N}轮

**验收对象**: spec/design/（VS/UID/SD/DM/CONTRACT 宿主共 X 份）
**执行依据**: CONSTRAINT_L2_DESIGN.md（19项，三档验收）

### 第1组 · 结构性必须项（9/9 = 100%，一项失败即整体失败）
1. [✅/❌] Artifact 组合完整
2. [✅/❌] VS Front Matter + Source
3. [✅/❌/N/A] UID Front Matter + 组件规范 + 可访问性（条件化验收）
4. [✅/❌] System Design Front Matter
5. [✅/❌] Data Model Front Matter
6. [✅/❌] System Design 架构概览与取舍
7. [✅/❌] CONTRACT Front Matter + 接口契约定义
8. [✅/❌] Artifact Host File 命名
9. [✅/❌] Registry 同步
**第1组通过**: {P1}/9 = {Z1}%

### 第2组 · 核心质量项（≥7/8 = ≥88%，未达标退回修复）
9. [✅/❌] US→VS 覆盖率
10. [✅/❌] VS→SD 对齐
11. [✅/❌] VS→DM 映射
12. [✅/❌/N/A] UID覆盖VS-D1 + 组件库映射 + 无障碍对齐（条件化验收）
13. [✅/❌] KISS + Vertical Slice
14. [✅/❌] System Design 层次与模块化
15. [✅/❌] 技术选型阈值
16. [✅/❌] Entry Point 联动
**第2组通过**: {P2}/8 = {Z2}%

### 第3组 · 增强治理项（≥2/2 = 100%，未达标警告可放行）
18. [✅/❌] 业务/技术语言比例
19. [✅/❌] 边界合规
**第3组通过**: {P3}/2 = {Z3}%

### 三档验收结果
- **第1组（结构性）**: {Z1}% [✅ 100% / ❌ <100%]
- **第2组（核心质量）**: {Z2}% [✅ ≥88% / ❌ <88%]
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
- **Cross-check**: `spec/spec_variables.md` 的 `SPEC_PRJ_ENTRYPOINTS` 必须与 VS `entry_points`、SD"入口/交互"章节一致。
- **豁免记录**: 某些 VS 无序列图或无新数据结构时，需在 VS 正文写明理由，否则验收不可标 N/A。
- **Registry 抽查**: 至少抽 2 条 VS + 1 条 SD/DM + 1 条 CONTRACT，核对 registry 条目（ID+相对路径+标题）与宿主文件 Front Matter 一致；并核对 DESIGN 的 `{max}` 与“最后更新”已同步。
- **HITL 触发**: 缺少核心宿主、Host 命名违规、含代码/命令行内容、或无法证明 US→VS 覆盖时立即停止并请求哼将修复。

---

*L2 哈将关注“流程标准 + 模块协作”，所有具体设计细节由哼将负责。*
