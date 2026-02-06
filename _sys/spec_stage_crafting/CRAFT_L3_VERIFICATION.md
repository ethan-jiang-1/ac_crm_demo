# CRAFT_L3_VERIFICATION - 验证规范指导

⚠️ **文档定位**: 这是规范指导（NOT 代码实施本身）

⚠️ **Verification 阶段语义**:
> **Verification 阶段是 Plan-only：定义“可验证的交付口径”**，必须覆盖 `STRUCT/AICTXT/GOAL/SC`；
> **编码/运行/真实测试在 Session 4 执行**。

> 级别特征: L3-RIGOROUS (4 artifacts: STRUCT, AICTXT, GOAL, SC)
> 协作模式: C3-LEAD
> 权威依据: `../agentic_spec/SPEC_ARTIFACT_NAMING_L3_AUTHORITY.md` + `CRAFT_XML_MARKS.md`

⚠️ **封闭性约束**: L3-RIGOROUS VERIFICATION **仅支持上述4个artifact类型** (STRUCT/AICTXT/GOAL/SC)，
**禁止自定义新的artifact类型**（如CODE/TEST/DOC/TASK等）。

---

<craft-verification-req1-l3>

**验证精策_要求1_文档体系（L3）**

<document-organization>

### Artifact Host File（宿主文件）族群（必须遵循）

- `spec/verification/[project_structure_file]`
- `spec/verification/[aictxt_file]`
- 🚨 禁止用 artifact ID 命名宿主文件（如 `STRUCT-*.md` / `AICTXT-*.md` / `GOAL-*.md` / `SC-*.md`）
- `spec/verification/[slice_id]/sc.md`（对应 `[scenario_collection_file]`；固定文件名；1 dir ↔ 1 GOAL+SC）
   - `slice_id` 命名与语义：见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8.3
   - `slice_id` **必须可读且不得过短**：`sn_nnn_action_object[_qualifier]`，
     `name_token` ≥ 2 个语义词；拒绝 `auth_001`/`login`/`feat1` 这类短或含义模糊命名
   - 若已有目录名为 `vs_*`，以目录名作为 `slice_id` 回填；禁止改目录名
- **标题要求**: 每个 `spec/verification/[slice_id]/sc.md` 的 H2 标题必须包含 `Scenario Collection`（例如：`## Scenario Collection - <name>`）
- `spec/verification/[slice_id]/goal.md`（对应 `[goal_file]`；固定文件名；1 dir ↔ 1 GOAL+SC）

**颗粒度护栏**：每个 slice_dir 只对应一个 VS 切片（与 VS 切法一致）。
VS 必须表达**单一可交付结果**（完成边界清晰）；
若 GOAL/SC 出现多成功结果/多入口形态，判定 VS 粒度错误，必须回到 VS 拆分后再同步。

### 文档生产次序（固定）

`STRUCT → AICTXT → SC → GOAL`

- STRUCT 先定义测试组织/位置（按技术栈最佳实践）与运行入口。
- L3 的“严格”体现在：可审计与可复核，而不是增加制品类型。
 - 归档目录 `spec/_verification_archive_<ARCHIVE_KEY>/` 只读，不参与本阶段生产（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。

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

> 🚨 **强制**: `spec/verification/[slice_id]/` 数量必须等于 `VS_NEW`（仅当前新增 slice；归档 slice 不再生产）  
> - `VS_CURRENT` = `spec/spec_artifacts_registry.md` DESIGN 区 VS 条目 ID 集合  
> - `VS_ARCHIVED` = 所有 `spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md` 的 DESIGN VS 条目 ID 集合  
> - `VS_NEW = VS_CURRENT - VS_ARCHIVED`  
> - 若存在归档目录但缺失 `registry_snapshot.md` → 先 HITL 再继续（约束层视为 FAIL）  
> 每个 slice_dir 必须含非空 `goal.md` + `sc.md`；禁止空目录占位。
> - **Fail-Closed**：若 `|slice_dir| != |VS_NEW|`，必须中止并补齐；不得进入下一任务。

</document-organization>

</craft-verification-req1-l3>

---

<craft-verification-req2-l3>

**验证精策_要求2_验证组织与映射（L3）**

<ai-context-management>

### AICTXT（L3）固定结构（必须）

AICTXT 必须包含（标题逐字一致）：

- `## Scope / Coverage Boundary（覆盖边界）`
- `## Project Profile（Evidence-Based）`
  - 必须包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)`
- `## Config Contract (Env Vars)`
- `## Verification Organization`
  - `### Verification Mapping`（表格列固定为 `Dimension | Primary Verification | Evidence`）

提示：若项目存在排他端口/资源并发需求，请在 `## Config Contract (Env Vars)` 表内注明 Dev/Test 范围、Prod 固定值，并写清并发选择规则（如按 agent 编号映射槽位）；不适用则写 `NO_DEDICATED_PORTS` 或明确声明无此需求。端口/排他资源**只允许运行期注入**（env/CLI），避免改源码/配置导致合并冲突。若项目存在本地日志文件输出（如 `logs/`），建议在表内声明 `LOG_DIR`/`LOG_FILE_PATTERN` 并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略。若测试需启动长驻服务，补充“非阻塞启动/停止策略”（仅原则，不写命令）。

### L3 的四维覆盖（必须可审计）

Verification Mapping 的 Dimension 必须覆盖：
- Performance
- Security
- Integration
- Automation

每维至少 1 条 Primary Verification；若豁免必须写明：`豁免(原因) + 风险 + 回补触发条件`。

### Runnable Demo Contract（必须）

- AICTXT 必须写明：最小启动/验证步骤 + 可观察信号（UI/CLI/healthcheck/测试摘要之一）。
- 执行证据由 ExecSpec 执行阶段记录，不在 AICTXT 重复记账。

</ai-context-management>

</craft-verification-req2-l3>

---

<craft-verification-req3-l3>

**验证精策_要求3_GOAL/SC 与契约消费（L3）**

<goal-definition>

### GOAL（L3）

- 每个 GOAL 必须包含 `id/sn/slice_id/primary_us/source_us/sc_ref`（`source_vs` 可选）；正文包含业务价值、衡量指标、完成条件与门禁阈值。
- GOAL 正文必须包含 `## Source US Snapshot`（verbatim; non-SSOT），
  逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）。
- GOAL Front Matter 必须包含 `sc_ref: SC-<SN>-<NNN>`（GOAL→SC 配对唯一 SSOT；SC 不反向引用 GOAL）。
- L3 要求 GOAL 可被第三方复核：避免"形容词式完成"，用可测量/可验证口径表达。
- **文件命名**: GOAL 位于 `spec/verification/[slice_id]/goal.md`（固定文件名）；🚨 禁止 `goals*.md` 聚合宿主/索引宿主。
- 机械一致性：目录名必须等于 GOAL Front Matter 的 `slice_id`（禁止不一致）。
- 🚨 **CRITICAL（默认按 VS 切片；1 dir ↔ 1 GOAL+SC）**: 多个 GOAL 必须拆成多个 slice_dir；
  每个 slice_dir 内必须同时存在 `goal.md` 与 `sc.md`（每文件仅 1 个对应 block）。
  若 GOAL/SC 描述多成功结果/多入口形态，判为 VS 粒度错误 → 回到 VS 拆分并同步

- **编号配对**: 同一 `SN` 下，GOAL 与 SC 共享同一套 NNN 序列（配对键 `<SN>-<NNN>`）。

</goal-definition>

<scenario-design>

### SC（L3；Scenario Collection）

- 每个 SC 必须包含 `id/sn/slice_id/primary_us/source_us`（source_us 覆盖本 VS slice 的 US 集合；
  `source_vs` 可选）；Given/When/Then + And（必要时）。
- **文件命名**: SC 位于 `spec/verification/[slice_id]/sc.md`（固定文件名）；🚨 禁止 `verification_scenarios*.md` 聚合宿主与 `sc_*.md` 旧平铺宿主形态。
- 机械一致性：目录名必须等于 SC Front Matter 的 `slice_id`（禁止不一致）。
- **文件约束**: 每个 `spec/verification/[slice_id]/sc.md` 文件仅包含 1 个 SC block（1 file ↔ 1 block）。
- 正文必须包含 `## Scenarios`，并用多个 `### Scenario:` 子块组织 Given/When/Then（可含 And/But）。
- SC 不要求反向引用 GOAL（避免双向维护漂移）；每个 SC 文件内包含多个 `### Scenario:` 子场景，并按需标注性能/安全/集成维度（如适用）。
- **场景充分性（以本 slice 的 US/AC 为准）**：每条验收检查点至少 1 个 Scenario 覆盖；
  Coverage 表不得遗漏；并确保四维度（性能/安全/集成/自动化）有对应场景或等价验证口径
- **Coverage 表（强制）**：在 SC 中增加 `## Coverage (AC/DoD → Scenario)`，逐条列出“验收检查点 → 覆盖的 Scenario”
- 禁止占位符：Scenario 内不得出现 `...` / `TBD` / `TBA` / `PLACEHOLDER` 或任何待办标记（如 `To-do` / `Fix-me`）；Given/When/Then 必须写具体前置/动作/可观察结果（可被转写为测试断言）
- 若 `### Scenario:` 明显少（例如 <3），必须新增 `## Sufficiency Rationale` 解释为何仍覆盖全部验收检查点

</scenario-design>

<contract-consumption>

### CONTRACT 消费与验证口径（来自 DESIGN）

- Verification Mapping 必须消费 DESIGN 阶段 CONTRACT（引用 CONTRACT ID），并明确契约验证的 Primary Verification 与 Evidence 槽位。
- 不新增“契约测试制品类型”；一切以 SC 与 AICTXT Mapping 的声明式口径表达。

</contract-consumption>

</craft-verification-req3-l3>

---

<craft-verification-req4-l3>

**验证精策_要求4_质量门禁与例外治理（L3）**

<quality-gates>

### L3 质量门禁（声明式；必须可定位）

- 覆盖率目标：≥90%
- 门禁建议：覆盖率/静态扫描/依赖安全扫描/性能基准（如适用）
- Fail-fast：任何门禁失败必须阻断推进

</quality-gates>

<exception-governance>

### 例外/豁免（L3 必须可审计）

- 所有豁免必须写：原因、风险、补偿措施、回补触发条件。
- 豁免必须能在 Verification Mapping 的 Evidence 槽位旁定位。

</exception-governance>

<stage-verbatim-directive>

### 逐字传递指令（避免越界）

- Stage 3 只固化口径；不得在本阶段产出实现代码/可执行脚本。
- 若出现“测试组织/计划”膨胀：将其压缩为 Verification Mapping 的行（Dimension → Primary Verification → Evidence）。

</stage-verbatim-directive>

</craft-verification-req4-l3>
