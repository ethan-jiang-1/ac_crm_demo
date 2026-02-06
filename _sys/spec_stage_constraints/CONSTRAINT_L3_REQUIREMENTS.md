# 需求澄清阶段约束原则 - L3-RIGOROUS

> **级别定位**: L3-RIGOROUS（端到端溯源 + 严格治理）
> **权威引用**:
> - **生产指导**: `spec_stage_crafting/CRAFT_L3_REQUIREMENTS.md`
> - **内容标准**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_REQUIREMENTS.md`
> - **命名规范**: `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` · `agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md`
> **ACA守则**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` · `agentic_spec/SPEC_ACA_L3_CHARTER.md`

---

## TL;DR · 哈将职责
- 验收对象：`spec/requirements/` 内 `[user_stories_file]`、`[acceptance_criteria_file]`、`[non_functional_requirements_file]`（L3 仅 3 种 artifact 类型）
- 重点：结构→质量→治理，INVEST+风险、双向追溯、合规记录、100%业务语言、变更治理、审批追踪
- 输出：Task-S3-4 报告（20项），**三档通过**（第1组=100%、第2组≥90%、第3组≥70%），未达标退回修复

---

## ✅ L3 强制验收清单（20 项）
> **宿主提醒**: 仅允许命名权威占位符；需要拆分时沿用基础名并追加有语义的 `_[scope_token]` 后缀（例如 `_auth`/`_mobile`）；禁止 `_partN`。

### 第1组 · 结构性必须项（7项，7/7 = 100%通过，一项失败即整体失败）
1. **Artifact 组合完整**
   - `[user_stories_file]`、`[acceptance_criteria_file]`、`[non_functional_requirements_file]` 均存在；可拆分但必须沿用占位符基础名。
   - L3 REQUIREMENTS 支持 3 种 artifact 类型，递增体现在 DESIGN/VERIFICATION 阶段。
   - 若内容超过 500 行，必须拆分为多个文件，并使用有语义的 `_[scope_token]` 后缀（例如 `_auth`/`_mobile`）；禁止 `_partN`。拆分后在文内说明边界与原因。
   - 禁止新增如 `traceability_matrix.md`、`requirements_v2.md` 等自创宿主文件。

2. **User Story Front Matter + As-Want-So**
   - `id: US-<SN>-NNN`、`sn: <SN>` 必填，SN 表示业务域（MAIN/AUTH/...）。
   - 正文包含业务背景 + **As / I want / So that**；INVEST 概览至少覆盖 `I/V/T` 三个维度。
   - `related_ac` 列出所有派生 AC（≥1 条），实现双向追溯；US 序号不可回收，必须递增。
   - 建议附 `risk_level` (Low/Medium/High/Critical) 和 `mitigation_owner` 字段。
   - **原子性**：一个US只允许一个可验收成果（允许必要步骤，但不得形成第二成果）；出现多角色/多价值/多验收边界判 ❌，需拆分为多个US。
   - **示例参考**：`AGENTIC_SPEC_FORGE/spec_stage_skill/requirements/user-story-granularity/SKILL.md`（交付视角）

3. **Acceptance Criteria Front Matter + Given-When-Then**
   - `id: AC-<SN>-NNN`、`sn`、`source_us: US-<SN>-NNN` 全量出现。
   - 正文使用 Given + When + Then，可追加 And 确认细节。
   - 每条 AC 需标明适用的 Normal / Exception / Boundary 场景；若场景不可执行需说明原因。
   - 建议标注对应的 BDD 场景或 VS 编号（为后续映射做准备）。

4. **NFR Front Matter + SN=约束类型**
   - `id: NFR-<TYPE>-NNN`，SN 只能为 PERF/SEC/REL/USA/COMP 等约束类型。
   - 正文说明约束对象 + 期望阈值或业务描述；全部为业务语言。
   - NFR 需描述业务影响（为何要这个阈值），不只是技术指标。
   - 建议在正文中明确关联到相关 VS 或 DESIGN 阶段的 SD/DM/CONTRACT（引用其 ID），不新增 Front Matter 字段。

5. **ID / SN 规则**
   - 所有 ID 遵循 `<PREFIX>-<SN>-NNN`，SN 用大写字母；US/AC 的 SN = 业务域，NFR 的 SN = 约束域。
   - 任意 ID 缺失/格式错误即判 ❌；检查确保无 `US-1`、`AC-main-3` 等非法格式。

6. **Artifact Host File 命名规范**
   - 仅允许 `user_stories*.md`、`acceptance_criteria*.md`、`non_functional_requirements*.md` 族名。
   - 拆分场景仅允许追加有语义的 `_[scope_token]` 后缀，基础名保持一致（如 `user_stories_auth.md`）；禁止 `_partN` 顺序分片。
   - 🚨 禁止用 artifact ID 作为宿主文件名（如 `US-*.md` / `AC-*.md` / `NFR-*.md`），发现即判 ❌。
   - 目录内不得出现 `requirements_v2final.md`、`US-AUTH-001.md`、`us_auth.md`、`traceability_matrix.md` 等自创文件名。

7. **Registry 映射完整**
   - **验收口径**: `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` Section 5（结构/格式/Stage标题/ID格式）
   - 条目格式为 `- {ARTIFACT_ID}: {相对路径}, {标题}`（路径相对 `spec/`）；registry 仅记录 ID/相对路径/标题，不记录 `sn/source_*/related_*`
   - **SN 注册表一致性**：US/AC 使用的 `sn` 必须在 Registry 的 `## Story Namespace（SN）注册表` 中存在；
     SN 注册表为项目级命名空间清单，与单个故事数量/单次迭代无关；
     每个 SN 行必须写清覆盖范围 + 排除范围；
     允许单故事 SN；新增故事若不匹配现有 SN 必须新增 SN（禁止复用大桶）；
     SN 颗粒度为单一业务域桶，若混杂多角色/多核心流程/多业务域则必须拆分；
     🚨 禁止使用“等/全功能/相关”等模糊表述作为范围描述，出现即判 ❌
   - **NFR 说明**：NFR 的 SN=约束类型，不要求登记在 SN 注册表
   - REQUIREMENTS 的 `{max}`（`US={max}, AC={max}, NFR={max}`）与“最后更新”已同步；验收报告列出抽查条目（例：`US-MAIN-003: requirements/[user_stories_file], {标题}`）
   - 同步校验：`spec/spec_variables.md` 通过 `spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` Section 5；`spec/spec_dashboard.md` 通过 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md` Section 5

### 第2组 · 核心质量项（10项，≥9/10 = ≥90%通过，未达标退回修复）
8. **业务语言 100%**
   - 技术术语密度=0%；禁止 API、数据库、框架、代码片段。
   - 允许出现业务工具词（界面、按钮、通知、入口、角色等）。
   - 不得描述技术实现，发现 `API/SQL/JSON` 等技术表达即判 ❌。
   - 若必须提到技术名词，需用业务含义解释并标注。

9. **US↔AC 追溯链完整（双向）**
   - 任意 AC 的 `source_us` 必须存在且 SN 一致。
   - 每个 US 至少映射 1 条 AC；禁止孤立 AC。
   - 追溯链在 artifact Front Matter 可核验（AC.source_us / US.related_ac 等）；registry 仅用于定位宿主文件。
   - US 中 `related_ac` 反向列出所有 AC，列表缺失或引用不存在 ID 即判 ❌。

10. **INVEST 六维度深化 + 复杂度 + 风险**
    - 每条 US 需写明 INVEST 六维（**I**ndependent/**N**egotiable/**V**aluable/**E**stimable/**S**mall/**T**estable）。
    - 必须给出复杂度/估算（S/M/L），Large US 必须附拆分建议或依赖说明。
    - 每个 US 附加 "Risk" 段落（Low/Medium/High/Critical）+ "Mitigation/Owner"；内容不足即判 ❌。

11. **AC 场景覆盖正常 + 异常 + 边界**
    - 快速检查：正常流程 1 条、异常流程 ≥1 条、边界条件 ≥1 条。
    - 缺失任意一条即判定为 ❌，哼将需补足。
    - 若不适用需写"边界：无（原因）"；场景需映射到未来 BDD（引用 VS 编号或 entry alias）。

12. **NFR 护栏到位**
    - 必须覆盖 `USA`/`PERF`/`REL`/`SEC`/`COMP` 五类约束；缺失任意一类即判 ❌。
    - NFR 需指出业务影响（为何要这个阈值），不只是技术指标。

13. **应用入口识别**
    - 根据 `spec/spec_variables.md` 的入口标签，在 US 或 AC 中写明"入口检测：有/无/待确认 + 说明"。
    - 若"待确认"需列出 open questions；若标记"无"，在正文中写"入口检测：无"。

14. **Feature / 依赖映射**
    - 当 US > 10 或 涉及多域时，需在文首或目录中列出 Feature/域，并在 US 中写 `Dependencies: [US-xxx]`。
    - 没有依赖也要写 "Dependencies: None"；依赖列表可引用其他 US/NFR。

15. **可测试性 + BDD 预热**
    - AC 需落地到可执行的 Given/When/Then，且说明对应的业务价值或 VS；为后续 BDD 做准备。

16. **合规 / 风险记录**
    - NFR 文件需列出法规要求（PCI/GDPR/...）、风险等级、责任人或审批状态。
    - 缺失即判 ❌；可在 NFR 中集中描述或分散到各条 NFR。

17. **变更 / 追溯提示**
    - 文档在正文写"如需变更，通过Git commit记录变更原因"。
    - 缺少变更控制提示则判 ❌。

### 第3组 · 增强治理项（3项，≥2/3 = ≥67%通过，未达标警告可放行）
18. **边界/审批规约**
    - 文档结尾必须出现固定询问："需求看起来可以吗？如果可以，我们可以继续进行设计。"
    - 同时写明"未获批准不得进入设计"；不得提前跨入设计/实现/测试（例如 API 结构、组件命名、TDD 步骤）。
    - 发现 `AuthService`、`INSERT`、`curl`、`REST API`、`SQL` 等立即 HITL。

19. **HITL 守则**
    - 明确写出"若需求未获批准，不得进入设计；必须等待用户正面回应"。
    - 验收时确认文档中包含该守则或链接到 governance 段落。

20. **审批流程追踪**
    - NFR 或 US 中重大变更需标注审批状态（Pending/Approved/Rejected）和审批人。
    - 高风险 US（Risk=High/Critical）需在文档中明确列出决策记录。

---

## ⚙️ 验收次序
> **目标**：顺序与 CRAFT 生产流程一致，阻断错误向后传递。

1. **第一轮 · 结构性检查** → 检查第1组（1-7）：Artifact组合、Front Matter、ID/SN规则、命名规范、Registry
   - ⛔ 任一失败 → 立即退回，不继续后续验收
2. **第二轮 · 核心质量检查** → 检查第2组（8-17）：业务语言、双向追溯、INVEST+风险、场景覆盖、NFR、入口、Feature依赖、BDD、合规、变更
   - ⚠️ <90%（<9/10）→ 质量不足 → 退回修复
3. **第三轮 · 增强治理检查** → 检查第3组（18-20）：边界规约、HITL守则、审批追踪
   - 💡 <67%（<2/3）→ 警告 → 可放行但需记录改进项

> **放行条件（三档独立判断）**：
> - ✅ 第1组 = 100%（7/7）
> - ✅ 第2组 ≥ 90%（≥9/10）
> - ✅ 第3组 ≥ 67%（≥2/3）

---

## 📋 报告模板
```markdown
## 📋 CONSTRAINT验收报告 - L3 Requirements - 第{N}轮

**验收对象**: spec/requirements/ 目录（X个宿主，共Y行）
**执行依据**: CONSTRAINT_L3_REQUIREMENTS.md（20项，三档验收）

### 第1组 · 结构性必须项（7/7 = 100%，一项失败即整体失败）
1. [✅/❌] Artifact 组合完整
2. [✅/❌] User Story Front Matter + As-Want-So
3. [✅/❌] Acceptance Criteria Front Matter + Given-When-Then
4. [✅/❌] NFR Front Matter + SN=约束类型
5. [✅/❌] ID / SN 规则
6. [✅/❌] Artifact Host File 命名规范
7. [✅/❌] Registry 映射完整
**第1组通过**: {P1}/7 = {Z1}%

### 第2组 · 核心质量项（≥9/10 = ≥90%，未达标退回修复）
8. [✅/❌] 业务语言 100%
9. [✅/❌] US↔AC 追溯链完整（双向）
10. [✅/❌] INVEST 六维度深化 + 复杂度 + 风险
11. [✅/❌] AC 场景覆盖正常 + 异常 + 边界
12. [✅/❌] NFR 护栏到位
13. [✅/❌] 应用入口识别
14. [✅/❌] Feature / 依赖映射
15. [✅/❌] 可测试性 + BDD 预热
16. [✅/❌] 合规 / 风险记录
17. [✅/❌] 变更 / 追溯提示
**第2组通过**: {P2}/10 = {Z2}%

### 第3组 · 增强治理项（≥2/3 = ≥67%，未达标警告可放行）
18. [✅/❌] 边界/审批规约
19. [✅/❌] HITL 守则
20. [✅/❌] 审批流程追踪
**第3组通过**: {P3}/3 = {Z3}%

### 三档验收结果
- **第1组（结构性）**: {Z1}% [✅ 100% / ❌ <100%]
- **第2组（核心质量）**: {Z2}% [✅ ≥90% / ❌ <90%]
- **第3组（增强治理）**: {Z3}% [✅ ≥67% / ⚠️ <67%]

### 失败项详单
- 验收项X: 失败原因 + 证据（文件名/行号）+ 修复建议

### 结论
[✅ / ❌] （三档全部达标 → ✅，否则 ❌ 并回传整改建议）
```

---

## 🛠️ 执行提示
- **语言策略**：使用业务词，遇到技术术语要标注并建议哼将重写。
- **Host file**：仅通过占位符表达，切勿在验收报告中写入真实文件名，使用"`spec/requirements/[user_stories_file]`"描述即可。
- **Registry 交叉验证**：随机抽 2-3 个 ID，核对 registry 条目（ID+相对路径+标题）与宿主文件 Front Matter 一致；并核对 REQUIREMENTS 的 `{max}` 与“最后更新”已同步。
- **入口检测**: 与 `spec/spec_variables.md` 的 banner 文案保持一致；若为 "待确认"，报告需提醒 HITL。
- **Feature 分组**: 建议在 `[user_stories_file]` 冒头提供索引表，便于审查。
- **抽查策略**: 每轮至少抽 2 条 US + 2 条 AC + 1 条 NFR，与 registry 对照 ID/路径；校验 INVEST 六维完整性、风险段落。
- **合规证据**: NFR 中需清晰描述法规要求（PCI/GDPR/...）、风险等级、责任人；可集中或分散描述。
- **变更治理**: 确认文档包含变更记录流程说明（通过Git commit）。
- **审批追踪**: 检查高风险 US（High/Critical）是否有决策记录；重大变更是否标注审批状态。
- **触发 HITL**：发现设计/实现内容、Host file 命名违规、缺少核心 artifact、技术语言污染、未附标准问句/守则、缺少变更控制提示时立即停止并向使用者请求澄清。

---

*L3 哈将确保“需求=可审计资产”。哼将负责填充业务内容与合规细节。*
