# 需求澄清阶段约束原则 - L1-STREAMLINED

> **级别定位**: L1-STREAMLINED (快速迭代级 - 快速可用优于完美)
> **权威引用**:
> - **生产指导**: `spec_stage_crafting/CRAFT_L1_REQUIREMENTS.md`
> - **内容标准**: `agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_REQUIREMENTS.md`
> - **命名规范**: `agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` · `agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md`
> **AICodingAgent守则**: `agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` · `agentic_spec/SPEC_ACA_L1_CHARTER.md`

---

## TL;DR · 哈将职责
- 验收对象=哼将（CRAFT）交付的 L1 REQUIREMENTS：仅 3 种 artifact 类型（US / AC / NFR），递增体现在 DESIGN/VERIFICATION 阶段
- 重点：结构→质量→治理，全部以业务语言表达，禁止出现设计/实现内容
- 输出：Task-S3-4 验收报告，**三档通过**（第1组=100%、第2组≥80%、第3组≥50%），未达标立即退回哼将修复

---

## 🧱 L1 强制验收清单（12 项）
> **检索提示**: 所有宿主文件必须使用命名权威的占位符 `[user_stories_file]` / `[acceptance_criteria_file]` / `[non_functional_requirements_file]`；目录位于 `spec/requirements/`。

### 第1组 · 结构性必须项（6项，6/6 = 100%通过，一项失败即整体失败）
1. **Artifact 组合完整**
   - `[user_stories_file]`、`[acceptance_criteria_file]`、`[non_functional_requirements_file]` 均存在；可拆分但必须沿用占位符基础名。
   - 若内容超过 500 行，必须拆分为多个文件，并使用有语义的 `_[scope_token]` 后缀（例如 `_auth`/`_mobile`）；禁止 `_partN`。拆分后在文内说明边界与原因。

2. **User Story Front Matter + As-Want-So**
   - `id: US-<SN>-NNN`、`sn: <SN>` 必填，SN 表示业务域（MAIN/AUTH/...）。
   - 正文包含业务背景 + **As / I want / So that**；可附初步验收要点。
   - **原子性**：一个US只允许一个可验收成果（允许必要步骤，但不得形成第二成果）；出现多角色/多价值/多验收边界判 ❌，需拆分为多个US。
   - **示例参考**：`AGENTIC_SPEC_FORGE/spec_stage_skill/requirements/user-story-granularity/SKILL.md`（交付视角）

3. **Acceptance Criteria Front Matter + Given-When-Then**
   - `id: AC-<SN>-NNN`、`sn`、`source_us: US-<SN>-NNN` 全量出现。
   - 驱动结构 = Given + When + Then，可追加 And 确认细节。
   - 每条 AC 需指明适用的正常/异常/边界场景。

4. **NFR Front Matter + SN=约束类型**
   - `id: NFR-<TYPE>-NNN`，L1 仅允许 `USA`/`PERF` 两种约束类型（避免引入安全/合规等重约束）。
   - 正文说明约束对象 + 期望阈值或业务描述；全部为业务语言。

5. **Artifact Host File 命名规范**
   - 仅允许 snake_case + `.md`，并沿用命名权威的 placeholder：`[user_stories_file]` 等。
   - 拆分场景仅允许追加有语义的 `_[scope_token]` 后缀，基础名保持一致（如 `[user_stories_file]_auth.md`）；禁止 `_partN` 顺序分片。
   - 🚨 禁止用 artifact ID 作为宿主文件名（如 `US-*.md` / `AC-*.md` / `NFR-*.md`），发现即判 ❌。
   - 目录内不得出现 `requirements_v2final.md`、`US-AUTH-001.md` 等自创文件名。

6. **Registry 映射完整**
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

### 第2组 · 核心质量项（4项，≥4/5 = ≥80%通过，未达标退回修复）
7. **业务语言 100%**
   - 技术术语密度=0%；禁止 API、数据库、框架、代码片段。
   - 允许出现业务工具词（界面、按钮、通知等）。

8. **US↔AC 追溯链完整**
   - 任意 AC 的 `source_us` *必须*存在且 SN 一致。
   - 每个 US 至少映射 1 条 AC；禁止孤立 AC。
   - 追溯链在 artifact Front Matter 可核验（AC.source_us / US.related_ac）；registry 仅用于定位宿主文件。

9. **INVEST 六维度可验证**
   - 每个 US 的 INVEST 段落至少提及全部 6 维（Independent/Negotiable/Valuable/Estimable/Small/Testable）；L1 可用轻量句式，但必须逐项存在。
   - Large/XL US 需附拆分建议或原因。

10. **AC 场景覆盖正常 + 异常 + 边界**
    - 快速检查：正常流程 1 条、异常流程 ≥1 条、边界条件 ≥1 条。
    - 缺失任意一条即判定为 ❌，哼将需补足。

### 第3组 · 增强治理项（2项，≥1/2 = ≥50%通过，未达标警告可放行）
11. **边界/审批规约**
    - 文档结尾必须出现固定询问："需求看起来可以吗？如果可以，我们可以继续进行设计。"
    - 不得提前跨入设计/实现/测试（例如 API 结构、组件命名、TDD 步骤）。

12. **NFR 护栏到位**
    - **默认聚焦**：至少覆盖 `USA`（可用性/易用性/交互体验）；`PERF`（用户感知性能）为可选增强。
    - **避免过度工程化**：L1 不要求 SEC/REL/COMP；如项目明确触发安全/可靠性/合规，建议升级到 L2/L3 再纳入验收口径。
    - NFR 需指出业务影响（为何要这个阈值）。

---

## ⚙️ 验收执行顺序
> **目标**：顺序与 CRAFT 生产流程一致，阻断错误向后传递。

1. **第一轮 · 结构性检查** → 检查第1组（1-6）：Artifact组合、Front Matter、命名规范、Registry
   - ⛔ 任一失败 → 立即退回，不继续后续验收
2. **第二轮 · 核心质量检查** → 检查第2组（7-10）：业务语言、追溯链、INVEST、场景覆盖
   - ⚠️ <80%（<4/5）→ 质量不足 → 退回修复
3. **第三轮 · 增强治理检查** → 检查第3组（11-12）：边界规约、NFR护栏
   - 💡 <50%（<1/2）→ 警告 → 可放行但需记录改进项

> **放行条件（三档独立判断）**：
> - ✅ 第1组 = 100%（6/6）
> - ✅ 第2组 ≥ 80%（≥4/5）
> - ✅ 第3组 ≥ 50%（≥1/2）  

---

## 📋 验收模板
```markdown
## 📋 CONSTRAINT验收报告 - L1 Requirements - 第{N}轮

**验收对象**: spec/requirements/ 目录（X个宿主，共Y行）
**执行依据**: CONSTRAINT_L1_REQUIREMENTS.md（12项，三档验收）

### 第1组 · 结构性必须项（6/6 = 100%，一项失败即整体失败）
1. [✅/❌] Artifact 组合完整
2. [✅/❌] US Front Matter + As-Want-So
3. [✅/❌] AC Front Matter + Given-When-Then
4. [✅/❌] NFR Front Matter + SN=约束类型
5. [✅/❌] Artifact Host File 命名规范
6. [✅/❌] Registry 映射完整
**第1组通过**: {P1}/6 = {Z1}%

### 第2组 · 核心质量项（≥4/5 = ≥80%，未达标退回修复）
7. [✅/❌] 业务语言 100%
8. [✅/❌] US↔AC 追溯链完整
9. [✅/❌] INVEST 六维度可验证
10. [✅/❌] AC 场景覆盖（正常/异常/边界）
**第2组通过**: {P2}/4 = {Z2}%

### 第3组 · 增强治理项（≥1/2 = ≥50%，未达标警告可放行）
11. [✅/❌] 边界/审批规约
12. [✅/❌] NFR 护栏到位
**第3组通过**: {P3}/2 = {Z3}%

### 三档验收结果
- **第1组（结构性）**: {Z1}% [✅ 100% / ❌ <100%]
- **第2组（核心质量）**: {Z2}% [✅ ≥80% / ❌ <80%]
- **第3组（增强治理）**: {Z3}% [✅ ≥50% / ⚠️ <50%]

### 失败项详单
- 验收项X: 失败原因 + 证据（文件名/行号）+ 修复建议

### 结论
[✅ / ❌] （三档全部达标 → ✅，否则 ❌ 并回传整改建议）
```

---

## 🛠️ 执行提示
- **语言策略**：使用业务词，遇到技术术语要标注并建议哼将重写。
- **Host file**：仅通过占位符表达，切勿在验收报告中写入真实文件名，使用“`spec/requirements/[user_stories_file]`”描述即可。
- **Registry 交叉验证**：随机抽 2-3 个 ID，核对 registry 条目（ID+相对路径+标题）与宿主文件 Front Matter 一致；并核对 REQUIREMENTS 的 `{max}` 与“最后更新”已同步。
- **触发 HITL**：发现设计/实现内容、Host file 命名违规或缺少核心 artifact 时立即停止并向使用者请求澄清。

---

*哈将只关注“结果正确”，所有“怎么做”的细节由哼将承担。*
