# CRAFT_METADATA_REGISTRY Artifact ID注册表约定

> **文档定位**: `spec/spec_artifacts_registry.md` 的创建/更新/查询约定（Convention / Protocol）
> **适用范围**: 所有 Level（L1/L2/L3），所有协作模式（C1/C2/C3）
> **写入来源**: [../_direct_core/WORKFLOW_STEP_2_SCAFFOLD_STRUCTURE_SETUP.md](../_direct_core/WORKFLOW_STEP_2_SCAFFOLD_STRUCTURE_SETUP.md) 的 Task-S2-18 通过“逐行复制模板”创建该文件（零创作空间）
> **内容源头（隐式说明，仅供维护同步）**: 本文档包含 SSOT 模板“快照镜像”（见 Section 2.1），执行时无需打开宪法文件。
>
> <!-- SSOT SOURCE: _sys/agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md Section 2 (2.3.1/2.4/2.6) -->
> <!-- SSOT SOURCE: _sys/agentic_spec/SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md (PREFIX-SN-NNN(-SUFFIX)) -->

---

## Section 1: 概览

### 1.1 文件职责
- **单一注册源(SSOT)**：登记所有 Artifact 的 `ARTIFACT_ID → 相对路径 → 标题`
- **注册对象边界**：只登记 **具有 `PREFIX-SN-NNN(-SUFFIX)` 的 Artifact 信息块**，不登记文件/目录；
  仅登记“当前输入面”，排除 `spec/_verification_archive_<ARCHIVE_KEY>/` 与 `_` 前缀目录（`<ARCHIVE_KEY>=YYYYMMDD_HHMM`；见 `../agentic_spec/SPEC_ARCHIVE_KEY_SSOT.md`）
- **零创作空间**：Registry 是协议化数据结构，不能“按理解生成类似内容”
- **可读性补充**：为便于第三方理解 PREFIX 与 SN，模板内包含“PREFIX 白名单对照”与“SN 注册表”区（见 Section 2.1）

### 1.2 结构锚点（创建/更新/查询都依赖）
- 标题：`# Artifact ID注册表`
- 固定引用块（4行 `>` 引用）
- 固定锚点：`## PREFIX 白名单对照（简写/全称/Level）`
- 固定锚点：`## 追溯字段说明（source_*/related_*）`
- 固定锚点：`## Story Namespace（SN）注册表`
- 固定锚点：`## 当前最大序号（按PREFIX）`
- 固定锚点：`## Stage 1/2/3: REQUIREMENTS/DESIGN/VERIFICATION`
- 固定尾部：`*最后更新: YYYY-MM-DD HH:MM:SS*`

### 1.3 条目唯一格式（Critical）
- **唯一允许的条目格式**：
  - `- {ARTIFACT_ID}: {相对路径}, {标题}`
- `{相对路径}`：相对 `spec/` 目录（不写 `spec/` 前缀）

### 1.4 PREFIX 白名单对照（简写/全称/Level）

> **使用说明**: `## 当前最大序号（按PREFIX）` 同时扮演“计数器 + 白名单”。仅更新数字，不新增/删除 PREFIX。

| Stage | PREFIX | 全称 (EN) | 最小Level |
|-------|--------|----------|----------|
| REQUIREMENTS | `US` | User Story | L1+ |
| REQUIREMENTS | `AC` | Acceptance Criteria | L1+ |
| REQUIREMENTS | `NFR` | Non-Functional Requirements | L1+ |
| DESIGN | `VS` | Vertical Slice | L1+ |
| DESIGN | `SD` | System Design | L1+ |
| DESIGN | `DM` | Data Model | L1+ |
| DESIGN | `UID` | User Interface Design | L1+ |
| DESIGN | `CONTRACT` | Interface Contract | L1+ |
| VERIFICATION | `STRUCT` | Project Structure | L1+ |
| VERIFICATION | `AICTXT` | AI Context | L1+ |
| VERIFICATION | `GOAL` | Goal | L1+ |
| VERIFICATION | `SC` | Scenario Collection | L1+ |

> **维护者提示**: 若新增/调整 PREFIX 白名单，需同步更新：
> 1) 本节表格（Section 1.4）
> 2) Section 2.1 模板中的 `## PREFIX 白名单对照（简写/全称/Level）` 词典区

---

## Section 2: 创建约定 (How to Create)

### 2.1 标准模板快照（自包含）

> **维护者提示**: 若 SSOT 模板变更，请同步更新本节 code block（保持逐行一致）。

```markdown
# Artifact ID注册表

> **注册表说明**: `spec/` 元数据（Metadata）- 项目内所有 Artifact 的 `ID → 相对路径 → 标题` 单一注册源（SSOT；PREFIX 缩写来自通用软件工程/敏捷产物类型）。
> **条目格式**: 仅允许 `- {ARTIFACT_ID}: {相对路径}, {标题}`
> **ID格式**: `PREFIX-SN-NNN(-SUFFIX)`（示例：`US-AUTH-001`）
> **Stage标题**: 必须使用 `Stage 1/2/3: REQUIREMENTS/DESIGN/VERIFICATION`（禁止简称）

---

## PREFIX 白名单对照（简写/全称/Level）

> 本节是“缩写词典”，用于第三方快速读懂 PREFIX；不参与条目解析。

### Stage 1: REQUIREMENTS
- `US` — User Story — L1+
- `AC` — Acceptance Criteria — L1+
- `NFR` — Non-Functional Requirements — L1+

### Stage 2: DESIGN
- `VS` — Vertical Slice — L1+
- `SD` — System Design — L1+
- `DM` — Data Model — L1+
- `UID` — User Interface Design — L1+
- `CONTRACT` — Interface Contract — L1+

### Stage 3: VERIFICATION
- `STRUCT` — Project Structure — L1+
- `AICTXT` — AI Context — L1+
- `GOAL` — Goal — L1+
- `SC` — Scenario Collection — L1+

## 追溯字段说明（source_*/related_*）

> 本节是“最小语义入口”，用于第三方理解追溯字段；不参与条目解析。

- `source_*`：指向直接上游 artifact（单个），用于纵向派生追溯
- `related_*`：指向相关 artifacts（列表），用于横向关联/引用，不改变纵向追溯链

## Story Namespace（SN）注册表

> 本节用于解释 SN（Story Namespace / story names base）的含义，并登记本项目的所有 SN。
> 新增 SN 时必须在此处补充（每个 SN 需写清楚它是什么）。
> SN 注册表为项目级命名空间清单，与单个故事数量/单次迭代无关。
> 允许单故事 SN；新增故事若不匹配现有 SN 必须新增 SN（禁止复用大桶）。
> 每个 SN 必须写清覆盖范围 + 排除范围（避免“泛化主域/边界重叠”）。
> SN 是业务域分类桶，不是项目大桶；若范围无法用 1-2 句说清，
> 或出现多角色/多核心流程/多业务域混杂，必须拆分 SN。
> SN 注册表仅覆盖业务域 SN（US/AC/VS/GOAL/SC 使用）；NFR 的 SN=约束类型不在此表登记。

| SN | 含义/范围 | 备注 |
|----|----------|------|
| [待定义] | [本项目尚未登记 SN] | |

## 当前最大序号（按PREFIX）

**REQUIREMENTS**: US=000, AC=000, NFR=000
**DESIGN**: VS=000, SD=000, DM=000, UID=000, CONTRACT=000 (L1+)
**VERIFICATION**: STRUCT=000, AICTXT=000, GOAL=000, SC=000

---

## Stage 1: REQUIREMENTS

[本阶段尚未分配Artifact ID]

## Stage 2: DESIGN

[本阶段尚未分配Artifact ID]

## Stage 3: VERIFICATION

[本阶段尚未分配Artifact ID]

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

### 2.2 创建流程（逐字复制）
1. 创建目标文件：`spec/spec_artifacts_registry.md`
2. 将本文件 Section 2.1 code block **逐行复制**到目标文件（不新增/不删减/不重排任何行）
3. 仅替换占位符：
   - `*最后更新: {YYYY-MM-DD HH:MM:SS}*` → 当前时间戳

### 2.3 创建后自检（机械判定）
- [ ] Stage 1/2/3 均为占位符：`[本阶段尚未分配Artifact ID]`（初始状态不得出现任何条目）
- [ ] 存在 `## PREFIX 白名单对照（简写/全称/Level）`，且包含 `US/AC/NFR/VS/SD/DM/UID/CONTRACT/STRUCT/AICTXT/GOAL/SC`
- [ ] 存在 `## 追溯字段说明（source_*/related_*）`，且包含 `source_*` / `related_*` 两行说明
- [ ] 存在 `## Story Namespace（SN）注册表`，且包含表头 `SN | 含义/范围`
- [ ] `## 当前最大序号（按PREFIX）` 三行存在且与本文件 Section 2.1 code block 一致（含 `(L2+)`/`(L3)` 等标注）
- [ ] Stage 标题使用全称（禁止 Stage 简称）
- [ ] 除最后更新时间戳外，与本文件 Section 2.1 code block 逐行一致

---

## Section 3: 更新约定 (How to Update)

### 3.1 何时更新
- **创建新 Artifact**：分配新 ID 后，立即登记到 Registry
- **移动宿主文件**：Artifact 所在 host file 路径变化时，同步更新 `{相对路径}`
- **修改标题**：Artifact 的 H2 标题（`## {ARTIFACT_ID}: {标题}`）变化时，同步更新 `{标题}`
- **新增 SN**：在 `## Story Namespace（SN）注册表` 段落登记并写清含义/范围；
  每个 SN 行必须写清覆盖范围 + 排除范围
- **归档触发**：在 `spec/_verification_archive_<ARCHIVE_KEY>/` 下生成 `registry_snapshot.md`（Registry 归档快照），
  并清空当前 `## Stage 3: VERIFICATION` 章节条目（保留 Stage 标题与占位符行；不改动 `{max}` 统计）

### 3.2 更新定位（只允许改这些位置）
- 追加条目：对应的 `## Stage N: ...` 章节内部
- 更新 SN 注册表：`## Story Namespace（SN）注册表` 表格行（不得改表头）
- 更新最大序号：`## 当前最大序号（按PREFIX）` 的对应 PREFIX 数字
- （禁止改动）`## PREFIX 白名单对照（简写/全称/Level）`：模板固定词典区，不随项目变更
- 更新时间戳：文件末尾 `*最后更新: ...*`

### 3.3 追加条目规则
- 若 Stage 章节内仍存在占位符 `[本阶段尚未分配Artifact ID]`：
  - 先删除该占位符行，再追加真实条目
- 追加条目必须使用唯一格式：
  - `- {ARTIFACT_ID}: {相对路径}, {标题}`

**正确示例**：
```markdown
## Stage 1: REQUIREMENTS
- US-AUTH-001: requirements/user_stories_auth.md, 用户邮箱登录
```

### 3.4 最大序号更新规则（按PREFIX）
- 只更新数值，不改变 PREFIX 列表与 Level 标注（如 `CONTRACT=000`）
- 若新条目为 `US-AUTH-004`：
  - 将 `US=003` 更新为 `US=004`（若已大于等于 004 则不回退）

### 3.5 时间戳更新规则
- 每次更新 Registry 内容后，必须同步更新文件末尾 `*最后更新: ...*`

---

## Section 4: 读取约定 (How to Read / Query)

### 4.1 解析规则
- 条目解析：`- {ARTIFACT_ID}: {相对路径}, {标题}`
- Stage 归属：由条目所在的 `## Stage N: ...` 章节决定

### 4.2 查询用例
- **按 ID 查询**：在 Registry 中搜索 `US-AUTH-001`
- **按 Stage 查询**：定位 `## Stage 2: DESIGN`，在该章节内浏览条目
- **按 PREFIX 查询**：全文件搜索 `- VS-` / `- GOAL-` 等（PREFIX + `-`）
- **看懂缩写**：定位 `## PREFIX 白名单对照（简写/全称/Level）`
- **查看 SN 定义**：定位 `## Story Namespace（SN）注册表`
- **获取宿主文件**：解析条目中的 `{相对路径}`，并在 `spec/` 下定位该文件

---

## Section 5: 质量自检清单

### 5.1 结构完整性
- [ ] 固定引用块 + PREFIX对白名单区 + 追溯字段说明区 + SN注册表区 + 最大序号区 + 3个 Stage 章节 + 最后更新时间戳 均存在
- [ ] 固定引用块首行包含 “`spec/` 元数据（Metadata）” 与 “SSOT”
- [ ] 不存在任何非固定锚点章节（除本文件 Section 1.2 定义的锚点外）

### 5.2 格式正确性
- [ ] 所有条目均符合 `- {ARTIFACT_ID}: {相对路径}, {标题}`
- [ ] `ARTIFACT_ID` 符合 `PREFIX-SN-NNN(-SUFFIX)`（禁止 `REQ_US_001` 等）
- [ ] SN 注册表仅登记业务域 SN（US/AC/VS/GOAL/SC）；不得登记 NFR 约束类型
- [ ] SN 注册表为项目级命名空间清单，与单个故事数量/单次迭代无关
- [ ] 每个 SN 行必须写清覆盖范围 + 排除范围
- [ ] SN 颗粒度为单一业务域桶（1-2 句可说明；不得混杂多角色/多核心流程/多业务域）

### 5.3 可选：字符级一致性（创建时）
- [ ] 除最后更新时间戳外，与本文件 Section 2.1 code block 逐行一致

---

## Section 6: 禁止行为 (ZERO TOLERANCE)
- ❌ 注册 metadata 文件或目录（如 `spec_variables.md`、`_sys/`、`spec/`）
- ❌ 在 registry 中重定义命名规则（命名权威只在命名宪法中）
- ❌ 使用 Stage 简称或改变 Stage 标题
- ❌ 将 Stage 章节/条目改写为表格/统计面板等非标准结构
- ❌ 重新创建整个文件以“更新”（只允许增量更新）
