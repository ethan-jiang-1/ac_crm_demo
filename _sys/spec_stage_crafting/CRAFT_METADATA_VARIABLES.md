# CRAFT_METADATA_VARIABLES SPEC核心变量约定

> **文档定位**: `spec/spec_variables.md` 的创建/更新/查询约定（Convention / Protocol）
> **适用范围**: 所有 Level（L1/L2/L3），所有协作模式（C1/C2/C3）
> **写入来源**: [../_direct_core/WORKFLOW_STEP_2_SCAFFOLD_STRUCTURE_SETUP.md](../_direct_core/WORKFLOW_STEP_2_SCAFFOLD_STRUCTURE_SETUP.md) 的 Task-S2-16 通过“逐行复制模板”创建该文件（零创作空间）
> **内容源头（隐式说明，仅供维护同步）**: 本文档包含 SSOT 模板“快照镜像”（见 Section 2.1），执行时无需打开宪法文件。
>
> <!-- SSOT SOURCE: _sys/agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md Section 3 (3.3/3.4) -->

---

## Section 1: 概览

### 1.1 文件职责
- 记录项目 **6 个变量（5个核心 + 1个补充）** + **3 个 Stage 状态块**，用于跨工作流运行的上下文连续性
- Stage 状态值固定为：`NOT_STARTED → INITIALIZED → REFINED → LOCKED`

### 1.2 结构锚点（创建/更新/查询都依赖）
- 标题：`# SPEC核心变量`
- 固定“文件定位”引用块：紧随标题后的 `> **文件定位**: ...`（见 Section 2.1 模板）
- 核心变量区：`## 核心变量 (5个+1个补充)`
- Stage 状态区：`## 阶段状态 (3个)` + `### Stage 1/2/3: ...`
- 固定尾部：`*最后更新: YYYY-MM-DD HH:MM:SS*`

### 1.3 可更新边界（只允许更新这些内容）
- ✅ 允许更新：
  - Stage 1/2/3 的 `- **状态**:` / `- **开始时间**:` / `- **完成时间**:`
  - `SPEC_PRJ_DESC`（项目描述在推敲后可细化）
  - `SPEC_PRJ_ENTRYPOINTS`（入口类型标签在信息充分后可补全）
  - 文件末尾 `*最后更新*` 时间戳
- ❌ 默认禁止更新：
  - `SPEC_PRJ_NAME` / `SPEC_PRJ_ROOT_DIR` / `SPEC_PRJ_LEVEL` / `SPEC_USER_COLLABORATION_MODE`

---

## Section 2: 创建约定 (How to Create)

### 2.1 标准模板快照（自包含）

> **维护者提示**: 若 SSOT 模板变更，请同步更新本节 code block（保持逐行一致）。

```markdown
# SPEC核心变量

> **文件定位**: `spec/` 元数据（Metadata）- 跨工作流运行上下文连续性的唯一变量与阶段状态记录（SSOT，非 Artifact）
> **更新边界**: 禁止自创变量；状态机只允许 `NOT_STARTED/INITIALIZED/REFINED/LOCKED`；入口类型只允许 `WEB_APP/API/JOB/CLI/LIB/MIXED/TBD`

## 核心变量 (5个+1个补充)

1. **SPEC_PRJ_NAME**: `{项目名称}`（人类可读的项目标题）
2. **SPEC_PRJ_DESC**: `{项目描述}`（业务语义，1-3句，≤200字；不写技术栈/实现细节）
3. **SPEC_PRJ_ROOT_DIR**: `{项目根目录绝对路径}`
4. **SPEC_PRJ_LEVEL**: `L1-STREAMLINED` | `L2-BALANCED` | `L3-RIGOROUS`
5. **SPEC_USER_COLLABORATION_MODE**: `C1-CONFIRM` | `C2-PARTICIPATE` | `C3-LEAD`
6. **SPEC_PRJ_ENTRYPOINTS**: `{入口类型标签}`（`WEB_APP`/`API`/`JOB`/`CLI`/`LIB`/`MIXED`/`TBD`）

## 阶段状态 (3个)

### Stage 1: REQUIREMENTS
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **完成时间**: `TBD`

### Stage 2: DESIGN
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **完成时间**: `TBD`

### Stage 3: VERIFICATION
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **完成时间**: `TBD`

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

### 2.2 创建流程（逐字复制 + 占位符替换）
1. 创建目标文件：`spec/spec_variables.md`
2. 将本文件 Section 2.1 code block **逐行复制**到目标文件（不新增/不删减/不重排任何行）
3. 仅替换占位符（6个变量）：
   - `SPEC_PRJ_NAME`：`{项目名称}`（人类可读的项目标题）
   - `SPEC_PRJ_DESC`：`{项目描述}`（业务语义，1-3句，≤200字；不写技术栈/实现细节）
   - `SPEC_PRJ_ROOT_DIR`：项目根目录绝对路径
   - `SPEC_PRJ_LEVEL`：`L1-STREAMLINED` | `L2-BALANCED` | `L3-RIGOROUS`
   - `SPEC_USER_COLLABORATION_MODE`：`C1-CONFIRM` | `C2-PARTICIPATE` | `C3-LEAD`
   - `SPEC_PRJ_ENTRYPOINTS`：例如 `CLI`（信息不足时可写 `TBD`）
4. 初始化 Stage 状态（保持本文件模板结构不变）：
   - `- **状态**:` 设为 `NOT_STARTED`
   - `- **开始时间**:` / `- **完成时间**:` 保留 `TBD`，后续在更新时写入真实时间戳
5. 替换文件末尾时间戳：
   - `*最后更新: {YYYY-MM-DD HH:MM:SS}*` → 当前时间戳

### 2.3 创建后自检（机械判定）
- [ ] 6个变量（5个核心 + 1个补充）均存在且变量名拼写完全一致
- [ ] Stage 1/2/3 三个区块存在，且 Stage 3 为 `VERIFICATION`
- [ ] 状态值仅限 `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- [ ] 不存在 checklist/执行计划/任务清单等非模板内容
- [ ] 仅替换占位符，结构与本文件 Section 2.1 code block 一致

---

## Section 3: 更新约定 (How to Update)

### 3.1 Stage 状态更新
- 更新定位：对应 `### Stage N: ...` 区块内部
- 状态机（固定）：
  - `NOT_STARTED → INITIALIZED → REFINED → LOCKED`
- 更新时间戳规则：
  - 状态变为 `INITIALIZED`：填写该 Stage 的 `开始时间`
  - 状态变为 `LOCKED`：填写该 Stage 的 `完成时间`

### 3.2 SPEC_PRJ_DESC 更新
- 仅在推敲后对描述做“更准确/更具体”的补充，不改变字段名/结构

### 3.3 SPEC_PRJ_ENTRYPOINTS 更新
- 在入口类型清晰后更新（例如 `WEB_APP`/`API`/`JOB`/`CLI`/`LIB`/`MIXED`）
- 建议保持为简短标签字符串，避免引入复杂结构

### 3.4 更新时间戳
- 任何更新后，必须同步更新文件末尾 `*最后更新: ...*`

---

## Section 4: 读取约定 (How to Read / Query)

### 4.1 读取接口
- **按变量 key 查询**：搜索 `**SPEC_PRJ_ROOT_DIR**:` 等行
- **按 Stage 查询**：定位 `### Stage 2: DESIGN`，读取其状态/开始/完成时间

### 4.2 查询用例
- 获取项目根目录：读取 `**SPEC_PRJ_ROOT_DIR**:`
- 判断当前阶段状态：读取对应 Stage 区块内 `- **状态**:`
- 判断阶段是否已完成：检查 `- **完成时间**:` 是否仍为占位符

---

## Section 5: 质量自检清单
- [ ] 标题后存在固定引用块（2行：`> **文件定位**:` + `> **更新边界**:`）
- [ ] 变量数量与命名严格一致（6个，不多不少）
- [ ] Stage 区块数量严格一致（3个，不多不少）
- [ ] 状态值合法，时间字段保持统一格式
- [ ] 不存在额外字段/额外章节

---

## Section 6: 禁止行为 (ZERO TOLERANCE)
- ❌ 将本文件改写为表格/流程清单/进度说明
- ❌ 自创变量（如 `SPEC_CURRENT_TIMESTAMP`、`SPEC_FRAMEWORK_VERSION`）
- ❌ 改动 Section/标题锚点（影响查询与自动化读取）
