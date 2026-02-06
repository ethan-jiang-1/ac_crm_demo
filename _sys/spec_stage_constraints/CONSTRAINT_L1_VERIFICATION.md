# 验证阶段约束原则 - L1-STREAMLINED

> **级别定位**: L1-STREAMLINED（快速迭代，4 个 VERIFICATION artifacts: STRUCT / AICTXT / GOAL / SC）
> **权威引用**:
> - **生产指导**: `../spec_stage_crafting/CRAFT_L1_VERIFICATION.md`
> - **内容标准**: `../agentic_spec/SPEC_ARTIFACT_CONTENT_L1_AUTHORITY_VERIFICATION.md`
> - **命名规范**: `../agentic_spec/SPEC_ARTIFACT_NAMING_L1_AUTHORITY.md`
> **ACA守则**: `../agentic_spec/SPEC_ACA_CORE_PRINCIPLES.md` · `../agentic_spec/SPEC_ACA_L1_CHARTER.md`

---

## TL;DR · 哈将职责
- 验收 `spec/verification/` 下四类制品族（STRUCT/AICTXT/GOAL/SC）：`[project_structure_file]`、`[aictxt_file]`（全局宿主）；以及多个 slice_dir：`spec/verification/[slice_id]/`（每 dir 固定 `goal.md` + `sc.md`，对应 `[goal_file]` + `[scenario_collection_file]`；1 dir ↔ 1 GOAL+SC）
   - `slice_id` 命名与语义：见 `../agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` §1.8.3
   - `slice_id` **必须可读且不得过短**：`sn_nnn_action_object[_qualifier]`，
     `name_token` ≥ 2 个语义词；拒绝 `auth_001`/`login`/`feat1` 这类短或含义模糊命名
   - 若已有目录名为 `vs_*`，以目录名作为 `slice_id` 回填；禁止改目录名
- CONTRACT 在 DESIGN 阶段定义，本阶段仅消费/验证
- 关注：快速 TDD 策略、Red-Green 循环简化、核心路径覆盖≥70%，允许测试债务，KISS 原则
- 输出：Task-S5-3 验收报告（13 项检查），**三档通过**（第1组=100%、第2组≥75%、第3组≥50%），未达标退回修复

---

## ✅ L1 强制验收清单（13 项）
> **宿主提醒**: 所有验证文档位于 `spec/verification/`。默认宿主形态为 slice_dir（`spec/verification/[slice_id]/`）+ 固定文件名 `goal.md` + `sc.md`（1 dir ↔ 1 GOAL+SC）；避免使用聚合宿主或旧的平铺宿主族。归档目录 `spec/_verification_archive_<ARCHIVE_KEY>/` 只读且不参与验收（仅用于 `registry_snapshot.md` 计数）（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）。

### GOAL/SC 宿主文件合规（机械门禁）
- 真 YAML Front Matter：第 1 行 `---`，并在正文标题前闭合；禁止把 Front Matter 写在 fenced code block
- `1 file ↔ 1 block`：正文不得出现额外的“单独一行 `---`”分隔
- 文件名不得以 `_core.md` / `_main.md` / `_all.md` 结尾（避免聚合宿主误读）
- registry 一致性：`GOAL-*`/`SC-*` 条目数=对应宿主族文件数，且路径分别唯一（禁止多 ID 指向同一路径）
- 🚨 多 GOAL/SC 必拆多文件：若存在 N 个 `GOAL-*`（或 `SC-*`）条目，则必须存在 N 个对应宿主文件；禁止把多个 block 聚合到同一文件


### 第1组 · 结构性必须项（7项，7/7 = 100%通过，一项失败即整体失败）
1. **Artifact 组合完整**
   - STRUCT/AICTXT 已创建；且至少存在 1 个 slice_dir（`spec/verification/[slice_id]/`）内含 `goal.md` + `sc.md`；额外说明需嵌入对应宿主，严禁新增宿主类型。
2. **STRUCT Front Matter + 目录描述**
   - `id: STRUCT-<SN>-NNN`、`sn`；正文描述目录/模块级结构与职责边界，避免罗列到具体源码文件（文件级别清单）。
   - 必须标注测试组织与目录位置（单元/集成/E2E 可合并或映射，按技术栈最佳实践说明）。
   - 若合并/映射，必须写清区分规则（目录/命名/标签）。
   - 必须写明本地运行入口与最小可观察信号（UI/CLI/healthcheck/测试摘要之一；不写脚本流水线）。
3. **AICTXT（测试策略与质量门禁） Front Matter**
   - `id: AICTXT-<SN>-NNN`、`sn`；正文包含核心路径覆盖≥70%、Red-Green 循环简化、允许测试债务。
   - 说明基础测试金字塔比例（70/20/10）。
   - **测试环境** (L1可选): 可额外补充更详细的测试环境说明（加载方式按技术栈选择；敏感信息不入库）。
   - **Runnable Demo Contract（必须）**：写明最小启动/验证步骤 + 可观察信号（UI/CLI/healthcheck/测试摘要之一）；执行证据由 ExecSpec 执行阶段记录，不在 AICTXT 重复记账。
   - **AICTXT 固定结构块（必须）**：正文必须包含以下三个固定标题（标题逐字一致；不使用 `source_vs` 字段）：
     - `## Scope / Coverage Boundary（覆盖边界）`：至少给出 `covered_vs` 与 `shared_boundary`
     - `## Project Profile（Evidence-Based）`：至少给出 5 个字段（允许写 `N/A + reason`）
       - 必须包含 `### EDC-DRY-SSOT-SRP (Engineering Discipline Contract: DRY/SSOT/SRP)` 子块（标题逐字一致），并逐条给出 `- DRY:` / `- SSOT:` / `- SRP:`（不适用允许写 `N/A + reason`）
     - `## Config Contract (Env Vars)`：必须包含 env vars 表格（Key/Meaning/Sensitive/Dev/Test/Fail-fast；敏感值不得出现），并明确环境集合与切换方式（至少 development/test）
       - 若项目存在排他端口/资源并发需求：Dev/Test 写范围，Prod 写固定值，并注明并发选择规则（如按 agent 编号映射槽位）；不适用则写 `NO_DEDICATED_PORTS` 或明确声明无此需求
       - 端口/排他资源只允许运行期注入（env/CLI），禁止通过改源码/配置文件来切换端口（避免并发冲突与合并漂移）
       - 若项目存在本地日志文件输出（如 `logs/`），表内需包含 `LOG_DIR`/`LOG_FILE_PATTERN`（或等价键），并注明多 Agent 隔离规则（如 `logs/agent_{AGENT_ID}/`）；无则可省略
       - 若测试需要启动长驻服务，必须注明“非阻塞启动/停止策略”（仅原则，不写命令）
     - `## Verification Organization`：必须存在（标题逐字一致），说明验证组织方式与分工口径（声明式描述）。
       - `### Verification Mapping`：必须存在表格（列固定为 `Dimension | Primary Verification | Evidence`），至少覆盖核心路径与本轮 P0 验收维度。
4. **GOAL Front Matter**
   - `id: GOAL-<SN>-NNN`、`sn`、`slice_id`、`primary_us`、`source_us`、`sc_ref` 必填；`source_vs` 仅可选横向校验；正文含业务价值、简化衡量指标。
   - **SN 注册表校验**：`GOAL.sn` 必须已登记在 `spec/spec_artifacts_registry.md` 的 SN 注册表中（未登记即 FAIL）。
   - **SN 一致性**：`GOAL.sn` 必须与 `primary_us/source_us` 的 SN 一致（不一致即 FAIL）。
   - 正文必须包含 `## Source US Snapshot`（verbatim; non-SSOT），逐条粘贴本 slice 的 US 原文（来自 Requirements 宿主；不改写、不删减）。
   - GOAL 位于 `spec/verification/[slice_id]/goal.md`；每个 `goal.md` 文件仅包含 1 个 GOAL block（1 file ↔ 1 block）。
   - 机械一致性：目录名必须等于 GOAL Front Matter 的 `slice_id`（禁止不一致）。
   - 若目录名为 `vs_*`，以目录名回填 `slice_id`；禁止改目录名。
   - 🚨 **CRITICAL（默认按 VS 切片；1 dir ↔ 1 GOAL+SC）**:
     - 每个 VS 切片对应 1 个 slice_dir：`spec/verification/[slice_id]/`
     - 每个 slice_dir 内必须同时存在 `goal.md`（1 GOAL block）+ `sc.md`（1 SC block；内含多个 `### Scenario:`）
     - 禁止聚合宿主后缀：`*_core.md` / `*_main.md` / `*_all.md`

   - GOAL Front Matter 必须包含 `sc_ref: SC-<SN>-<NNN>`（作为 GOAL→SC 配对关系的唯一 SSOT；SC 不反向引用 GOAL）。
   - 每条 GOAL 通过 `primary_us/source_us` 覆盖本 VS slice 的 US 集合；`source_vs` 仅可选横向校验。
5. **SC Front Matter + Scenario Collection 结构**
   - `id: SC-<SN>-NNN`、`sn`、`slice_id`、`primary_us`、`source_us` 必填；
     `source_us` 覆盖本 VS slice 的 US 集合；`source_vs` 仅可选横向校验；一个 SC 文件承载一组子场景。
   - **SN 注册表校验**：`SC.sn` 必须已登记在 `spec/spec_artifacts_registry.md` 的 SN 注册表中（未登记即 FAIL）。
   - **SN 一致性**：`SC.sn` 必须与 `primary_us/source_us` 的 SN 一致（不一致即 FAIL）。
   - SC 位于 `spec/verification/[slice_id]/sc.md`；每个 `sc.md` 文件仅包含 1 个 SC block（1 file ↔ 1 block）。
   - 机械一致性：目录名必须等于 SC Front Matter 的 `slice_id`（禁止不一致）。
   - 若目录名为 `vs_*`，以目录名回填 `slice_id`；禁止改目录名。
   - SC 文件的正文标题必须包含 `Scenario Collection`（建议 H2：`## Scenario Collection - <name>`；用于抵消 `sc_` 缩写的误读风险）
   - 最小结构门禁（可机械检查）：必须包含 `## Scenarios`，且至少 1 个 `### Scenario:` 子块；每个子块内至少 1 行 `Given `、1 行 `When `、1 行 `Then `（可含 `And ` / `But `）。
   - 禁止占位符（可机械检查）：Scenario 内不得出现 `...` / `TBD` / `TBA` / `PLACEHOLDER` 或任何待办标记（如 `To-do` / `Fix-me`）；Given/When/Then 必须写具体前置/动作/可观察结果。
   - 场景充分性（基于本 slice 的 US/AC；人工检查项）：
     - SC 必须包含 `## Coverage (AC/DoD → Scenario)`，用表格逐条列出“验收检查点（来自 US/AC 或 GOAL 验收准则）→ 覆盖的 Scenario”，不得遗漏
     - 场景数不以固定下限作为充分性判断：以“验收检查点是否覆盖 + 是否包含主流程/关键异常/关键边界”作为判断依据
     - 若 `### Scenario:` 明显少（例如 <3），必须新增 `## Sufficiency Rationale` 解释为何仍覆盖全部验收检查点（否则判 ❌）
   - SC 不要求反向引用 GOAL（避免双向维护漂移）。
6. **Artifact Host File 命名**
   - 仅允许 `project_structure*.md`、`aictxt*.md`，以及 slice_dir 内的固定文件名：`spec/verification/[slice_id]/goal.md` 与 `spec/verification/[slice_id]/sc.md`。
   - 🚨 禁止用 artifact ID 作为宿主文件名（如 `STRUCT-*.md` / `AICTXT-*.md` / `GOAL-*.md` / `SC-*.md`），发现即判 ❌。
   - 🚨 禁止聚合/旧宿主：`goals*.md` / `goal_*.md` / `sc_*.md` / `verification_scenarios*.md`（以及 `*_core/_main/_all` 聚合后缀）。
   - 禁止 `plan.md`、`scenarios_list.md` 等自由命名。
7. **纵向完整性检查（机械门禁）**
   - `VS_CURRENT` = `spec/spec_artifacts_registry.md` DESIGN 区 VS 条目 ID 集合（未登记视为 FAIL）
   - `VS_ARCHIVED` = 所有 `spec/_verification_archive_<ARCHIVE_KEY>/registry_snapshot.md` 的 DESIGN VS 条目 ID 集合
     - 若存在归档目录但缺失 `registry_snapshot.md` → 判 ❌（无法安全计算 VS_NEW）
   - `VS_NEW = VS_CURRENT - VS_ARCHIVED`
   - 统计 `spec/verification/[slice_id]/` 目录数（M）
   - 要求 **M == |VS_NEW|（100% 覆盖）**，且每个 slice_dir 内 `goal.md` + `sc.md` 均存在且非空
   - **Fail-Closed**：不满足即判 ❌，必须补齐后复验，不得继续下一检查
   - 任一不满足即判 ❌

### 第2组 · 核心质量项（4项，≥3/4 = ≥75%通过，未达标退回修复）
8. **GOAL 覆盖 VS slice 的 US 集合（追溯 SSOT）**
   - 每个 VS slice 至少一个 GOAL（以 slice_dir 为准）；缺失 `primary_us/source_us` 或复用旧 ID 视为失败。
   - GOAL 的 `source_us` 必须覆盖该 VS slice 的 US 集合（`source_us + related_us`）。
   - **颗粒度护栏**：GOAL 仅表达一个 VS slice 的**可交付结果**（完成边界清晰）；
     禁止跨 VS slice 混合或多成功结果/多入口形态，需回到 VS 调整。
9. **GOAL 配对 SC（sc_ref + slice_dir）**
   - 每个 GOAL 必须在 Front Matter 中包含且仅包含 1 个 `sc_ref: SC-<SN>-<NNN>`。
   - 被引用的 `SC-<SN>-<NNN>` 必须存在；同一 `SN` 下 GOAL.id / SC.id / `primary_us` 的 `<SN>-<NNN>` 必须一致；同一 slice_dir 内必须存在配对的 `sc.md`。
10. **TDD 策略快速可用**
   - AICTXT 明确核心路径覆盖≥70%、Red-Green 简化、Refactor 可省略、允许测试债务。
   - 快速可用优于完美，技术债务后续迭代补齐。
11. **AICTXT 覆盖边界清晰**
    - AICTXT 必须通过 `## Scope / Coverage Boundary（覆盖边界）` 声明其覆盖的 VS 范围或共享边界（不使用 `source_vs` 字段）。

### 第3组 · 增强治理项（2项，≥1/2 = ≥50%通过，未达标警告可放行）
12. **边界合规 + 无可执行代码**
    - 全文禁止出现实现代码与可执行脚本（函数/类/SQL/大段命令流水线）；只描述策略与任务。
    - 允许少量“执行入口”形式的单行命令清单（如运行测试/构建/格式化），不得包含复杂脚本或敏感信息。
    - 允许 YAML Front Matter 与 Gherkin（Given/When/Then）等声明式结构。
    - 若需引用接口名称，使用业务描述（如"用户登录接口"）。
13. **Registry 同步**
    - **验收口径**: `spec_stage_crafting/CRAFT_METADATA_REGISTRY.md` Section 5（结构/格式/Stage标题/ID格式）
    - 条目格式为 `- {ARTIFACT_ID}: {相对路径}, {标题}`（路径相对 `spec/`）；registry 仅记录 ID/相对路径/标题，不记录 `sn/source_*/related_*`
    - 同步更新 VERIFICATION 的 `{max}` 与“最后更新”；报告需列出至少 1 条每类抽查
    - 同步校验：`spec/spec_variables.md` 通过 `spec_stage_crafting/CRAFT_METADATA_VARIABLES.md` Section 5；`spec/spec_dashboard.md` 通过 `spec_stage_crafting/CRAFT_METADATA_DASHBOARD.md` Section 5

---

## ⚙️ 验收次序
> **目标**：顺序与 CRAFT 生产流程一致，阻断错误向后传递。

1. **第一轮 · 结构性检查** → 检查第1组（1-7）：Artifact组合、STRUCT/AICTXT/GOAL/SC Front Matter、Artifact Host File命名、纵向完整性
   - ⛔ 任一失败 → 立即退回，不继续后续验收
2. **第二轮 · 核心质量检查** → 检查第2组（8-11）：GOAL覆盖VS、SC覆盖GOAL、TDD策略、AICTXT覆盖边界
   - ⚠️ <75%（<3/4）→ 质量不足 → 退回修复
3. **第三轮 · 增强治理检查** → 检查第3组（12-13）：边界合规、Registry同步
   - 💡 <50%（<1/2）→ 警告 → 可放行但需记录改进项

> **放行条件（三档独立判断）**：
> - ✅ 第1组 = 100%（7/7）
> - ✅ 第2组 ≥ 75%（≥3/4）
> - ✅ 第3组 ≥ 50%（≥1/2）

---

## 📋 报告模板
```markdown
## 📋 CONSTRAINT验收报告 - L1 Verification - 第{N}轮

**验收对象**: spec/verification/（STRUCT/AICTXT/GOAL/SC 宿主共 X 份）
**执行依据**: CONSTRAINT_L1_VERIFICATION.md（13项，三档验收）

### 第1组 · 结构性必须项（7/7 = 100%，一项失败即整体失败）
1. [✅/❌] Artifact 组合完整
2. [✅/❌] STRUCT Front Matter + 目录描述
3. [✅/❌] AICTXT / TDD Strategy Front Matter
4. [✅/❌] GOAL Front Matter
5. [✅/❌] SC Front Matter + Scenario Collection 结构
6. [✅/❌] Artifact Host File 命名
7. [✅/❌] 纵向完整性检查（VS_NEW→slice_dir 100%）
**第1组通过**: {P1}/7 = {Z1}%

### 第2组 · 核心质量项（≥3/4 = ≥75%，未达标退回修复）
8. [✅/❌] GOAL 覆盖 VS slice（追溯 SSOT）
9. [✅/❌] GOAL 配对 SC（sc_ref + slice_dir）
10. [✅/❌] TDD 策略快速可用
11. [✅/❌] AICTXT 覆盖边界清晰
**第2组通过**: {P2}/4 = {Z2}%

### 第3组 · 增强治理项（≥1/2 = ≥50%，未达标警告可放行）
12. [✅/❌] 边界合规 + 无可执行代码
13. [✅/❌] Registry 同步
**第3组通过**: {P3}/2 = {Z3}%

### 三档验收结果
- **第1组（结构性）**: {Z1}% [✅ 100% / ❌ <100%]
- **第2组（核心质量）**: {Z2}% [✅ ≥75% / ❌ <75%]
- **第3组（增强治理）**: {Z3}% [✅ ≥50% / ⚠️ <50%]

### 失败项详单
- 验收项X: 失败原因 + 证据（文件/行号）+ 修复建议

### 结论
[✅ / ❌] （三档全部达标 → ✅，否则 ❌ 并回传整改建议）
```

---

## 🛠️ 执行提示
- **快速可用优先**: L1 强调快速迭代，允许测试债务，Refactor 可简化。
- **核心路径优先**: 覆盖率≥70%，聚焦核心业务流程，边界用例可后续补充。
- **KISS 原则**: 测试策略保持简单直观，不引入复杂分层或过度 Mock。
- **测试金字塔**: 基础比例如 70-20-10（单元-集成-E2E），可根据项目调整。
- **Registry 抽查**: 至少抽查 GOAL/SC 各 1 条，核对 registry 条目与宿主文件 Front Matter 一致，并验证 `source_vs` 等追溯字段有效。
- **HITL 触发**: 缺少任何宿主、Host 命名违规、或文档含代码示例时立即停止并请求人工干预。

---

*L1 哈将确保"快速 TDD 策略可用 + KISS 原则"。哼将负责具体实现。*
