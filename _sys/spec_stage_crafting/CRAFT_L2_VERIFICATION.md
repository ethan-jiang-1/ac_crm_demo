# CRAFT_L2_VERIFICATION - 验证规范指导

⚠️ **文档定位**: 这是规范指导（NOT 代码实施本身）

⚠️ **Verification 阶段语义**:
> **Verification 阶段是 Plan-only：定义“可验证的交付口径”**，必须覆盖 `STRUCT/AICTXT/GOAL/SC`；
> **编码/运行/真实测试在 Session 4 执行**。

> 级别特征: L2-BALANCED (4 artifacts: STRUCT, AICTXT, GOAL, SC)
> 协作模式: C2-PARTICIPATE
> 权威依据: `../agentic_spec/SPEC_ARTIFACT_NAMING_L2_AUTHORITY.md` + `CRAFT_XML_MARKS.md`

⚠️ **封闭性约束**: L2-BALANCED VERIFICATION **仅支持上述4个artifact类型** (STRUCT/AICTXT/GOAL/SC)，
**禁止自定义新的artifact类型**（如CODE/TEST/DOC/TASK等）。

---

<craft-verification-req1-l2>

**验证精策_要求1_文档体系（L2）**

<document-organization>

### L2-BALANCED 需覆盖的核心关注点（维度 ≠ Artifact 数量）

1. 项目结构（代码/测试/资源的组织边界）
2. TDD策略（完整 Red-Green-Refactor + 测试金字塔 70/20/10）
3. 验证组织（Verification Organization）与映射（Verification Mapping）
4. 场景覆盖（SC：Scenario Collection；文件内包含多个 Given/When/Then 子场景）
5. 测试数据与替身策略（Fixtures/Factories + Mock/Stub/Fake）
6. 质量门禁（覆盖率阈值 + 静态扫描/格式化等）

> 📌 这些关注点必须被 `STRUCT/AICTXT/GOAL/SC` 四类 Artifact 覆盖；不得新增“组织层 Artifact”。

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

> ⚠️ 不新增宿主文件；额外说明以章节方式嵌入上述 4 个宿主文件。

### 文档生产次序（固定）

`STRUCT → AICTXT → SC → GOAL`

- STRUCT 先定义测试组织/位置（按技术栈最佳实践）与运行入口，否则后续策略会反复返工。
- AICTXT 固化 TDD 门禁 + Verification Mapping，形成可审计的“验收口径”。
- GOAL/SC 默认以 US 为追溯 SSOT（`primary_us/source_us`；US 集合按 VS 切片定义）；
  并采用“先 SC 后 GOAL”的配对生成（GOAL 通过 Front Matter 的 `sc_ref` 配对 SC；`source_vs` 仅可选横向校验）。

</document-organization>

<directory-hierarchy>

### 推荐目录形状（保持简洁；按需拆分）

```
spec/verification/
├── [project_structure_file]
├── [aictxt_file]
├── <slice_id_1>/
│   ├── sc.md              # [scenario_collection_file]
│   └── goal.md            # [goal_file]
└── <slice_id_2>/
    ├── sc.md
    └── goal.md
```

> 🚨 **强制**: `spec/verification/[slice_id]/` 数量必须等于 `VS_NEW`（仅当前新增 slice；归档 slice 不再生产）  
> - `VS_CURRENT` = `spec/spec_artifacts_registry.md` DESIGN 区 VS 条目 ID 集合  
> - `VS_ARCHIVED` = 所有 `spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md` 的 DESIGN VS 条目 ID 集合  
> - `VS_NEW = VS_CURRENT - VS_ARCHIVED`  
> - 若存在归档目录但缺失 `registry_snapshot.md` → 先 HITL 再继续（约束层视为 FAIL）  
> 每个 slice_dir 必须含非空 `goal.md` + `sc.md`；禁止空目录占位。
> - **Fail-Closed**：若 `|slice_dir| != |VS_NEW|`，必须中止并补齐；不得进入下一任务。

- ✅ 拆分策略：按 VS_NEW 数量创建 slice_dir（`spec/verification/[slice_id]/`）；不得少于或多于 VS_NEW 数量；禁止 `_partN`，并避免 `*_core/_main/_all` 等聚合误读。
- 🚨 **CRITICAL（默认按 VS 切片；1 dir ↔ 1 GOAL+SC）**: 多个 GOAL 必须拆成多个 slice_dir；
  每个 slice_dir 内必须同时存在 `goal.md` 与 `sc.md`（每文件仅 1 个对应 block）。
  若 GOAL/SC 描述多成功结果/多入口形态，判为 VS 粒度错误 → 回到 VS 拆分并同步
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

</directory-hierarchy>

</craft-verification-req1-l2>

---

<craft-verification-req2-l2>

**验证精策_要求2_TDD策略与AI上下文（L2）**

<ai-context-management>

### AICTXT（L2）核心要求（必须）

AICTXT 必须包含（标题逐字一致）：

- `## Scope / Coverage Boundary（覆盖边界）`
- `## Project Profile（Evidence-Based）`
  - 必须包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)`
- `## Config Contract (Env Vars)`
- `## Verification Organization`
  - `### Verification Mapping`（表格列固定为 `Dimension | Primary Verification | Evidence`）

提示：若项目存在排他端口/资源并发需求，请在 `## Config Contract (Env Vars)` 表内注明 Dev/Test 范围、Prod 固定值，并写清并发选择规则（如按 agent 编号映射槽位）；不适用则写 `NO_DEDICATED_PORTS` 或明确声明无此需求。端口/排他资源**只允许运行期注入**（env/CLI），避免改源码/配置导致合并冲突。若项目存在本地日志文件输出（如 `logs/`），建议在表内声明 `LOG_DIR`/`LOG_FILE_PATTERN` 并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略。若测试需启动长驻服务，补充“非阻塞启动/停止策略”（仅原则，不写命令）。

### Verification Mapping（L2 的最小可审计口径）

- Dimension：建议至少覆盖 `Core Path / Error & Boundary / Integration / NFR (if any)`
- Primary Verification：填“主要验证载体”（通常是 SC IDs；也可以是声明式验证活动描述）
- Evidence：填“证据槽位”（例：测试摘要/截图/日志片段/CI链接），但不在 Stage 3 填写实际证据

### Runnable Demo Contract（必须）

- AICTXT 必须写明：最小启动/验证步骤 + 可观察信号（UI/CLI/healthcheck/测试摘要之一）。
- 执行证据由 ExecSpec 执行阶段记录，不在 AICTXT 重复记账。

### Mock/Stub/Fake（L2 推荐明确）

- Mock：行为验证（interaction）
- Stub：状态/返回值控制
- Fake：轻量可运行实现（更接近真实行为）

</ai-context-management>

</craft-verification-req2-l2>

---

<craft-verification-req3-l2>

**验证精策_要求3_GOAL 与场景组织（L2）**

<goal-definition>

### GOAL（L2）

- 每个 GOAL 必须包含 `id/sn/slice_id/primary_us/source_us/sc_ref`（`source_vs` 可选）；正文包含业务价值、衡量指标、完成条件。
- GOAL 正文必须包含 `## Source US Snapshot`（verbatim; non-SSOT），
  逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）。
- GOAL 的颗粒度应可被 1 轮 SubPlan 落实与验证（避免把多个独立功能塞进同一个 GOAL）。
- GOAL Front Matter 必须包含 `sc_ref: SC-<SN>-<NNN>`（GOAL→SC 配对唯一 SSOT；SC 不反向引用 GOAL）。
- **文件命名**: GOAL 位于 `spec/verification/[slice_id]/goal.md`（固定文件名）；🚨 禁止 `goals*.md` 聚合宿主/索引宿主（以 registry/dashboard 替代）。
- 机械一致性：目录名必须等于 GOAL Front Matter 的 `slice_id`（禁止不一致）。
- **编号配对**: 同一 `SN` 下，GOAL.id / SC.id / `primary_us` 的 `<SN>-<NNN>` 必须一致；GOAL 通过 `sc_ref` 指向配对 SC。

</goal-definition>

<scenario-design>

### SC（L2；Scenario Collection）

- 每个 SC 必须包含 `id/sn/slice_id/primary_us/source_us`（source_us 覆盖本 VS slice 的 US 集合；
  `source_vs` 可选）；正文使用 Given/When/Then（可追加 And）。
- SC 不要求反向引用 GOAL（避免双向维护漂移）；每个 `spec/verification/[slice_id]/sc.md` 文件内包含多个 `### Scenario:` 子场景。
- 机械一致性：目录名必须等于 SC Front Matter 的 `slice_id`（禁止不一致）。
- 正文必须包含 `## Scenarios`，并用多个 `### Scenario:` 子块组织 Given/When/Then（可含 And/But）。
- 场景覆盖：至少包含核心正常流程 + 关键异常/边界。
- **场景充分性（以本 slice 的 US/AC 为准）**：每条验收检查点至少 1 个 Scenario 覆盖；
  Coverage 表不得遗漏；数量不设硬下限，但通常会落在 4-6 个 Scenario
- **Coverage 表（强制）**：在 SC 中增加 `## Coverage (AC/DoD → Scenario)`，逐条列出“验收检查点 → 覆盖的 Scenario”
- 禁止占位符：Scenario 内不得出现 `...` / `TBD` / `TBA` / `PLACEHOLDER` 或任何待办标记（如 `To-do` / `Fix-me`）；Given/When/Then 必须写具体前置/动作/可观察结果（可被转写为测试断言）
- 若 `### Scenario:` 明显少（例如 <3），必须新增 `## Sufficiency Rationale` 解释为何仍覆盖全部验收检查点

</scenario-design>

</craft-verification-req3-l2>

---

<craft-verification-req4-l2>

**验证精策_要求4_质量与协作（L2）**

<quality-gates>

### L2 质量门禁建议（声明式）

- 覆盖率目标：≥80%（核心路径优先；边界逐轮补齐）
- 合并门禁：测试通过 + 格式化/静态检查（如适用）
- 失败策略：Fail-fast（失败即阻断合并/部署）

</quality-gates>

<team-collaboration>

### 团队协作口径（C2-PARTICIPATE）

- Verification Organization 明确“谁负责验证什么维度/哪组场景”。
- Verification Mapping 作为团队对齐的最小共同语言（Dimension → Primary Verification → Evidence）。

</team-collaboration>

<stage-verbatim-directive>

### 逐字传递指令（避免越界）

- Stage 3 只固化口径；不得在本阶段产出实现代码/可执行脚本。
- 若发现“实现细节抢跑”倾向：立即回到 Verification Mapping，把实现细节改写为可验证口径。

</stage-verbatim-directive>

</craft-verification-req4-l2>
