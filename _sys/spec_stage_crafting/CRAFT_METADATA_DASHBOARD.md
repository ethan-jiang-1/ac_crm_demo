# CRAFT_METADATA_DASHBOARD 项目进度仪表盘约定

> **文档定位**: `spec/spec_dashboard.md` 的创建/更新/查询约定（Convention / Protocol）
> **适用范围**: 所有 Level（L1/L2/L3），所有协作模式（C1/C2/C3）
> **写入来源**: [../_direct_core/WORKFLOW_STEP_2_SCAFFOLD_STRUCTURE_SETUP.md](../_direct_core/WORKFLOW_STEP_2_SCAFFOLD_STRUCTURE_SETUP.md) 的 Task-S2-17 通过“逐行复制模板”创建该文件（零创作空间）
> **内容源头（隐式说明，仅供维护同步）**: 本文档包含 SSOT 模板“快照镜像”（见 Section 2.1），执行时无需打开宪法文件。
>
> <!-- SSOT SOURCE: _sys/agentic_spec/SPEC_FRAMEWORK_METADATA_CORE_CONCEPTS.md Section 4 (4.3) -->

---

## Section 1: 概览

### 1.1 文件职责
- 展示项目全局进度（项目概览 / 阶段进度 / 意图状态追踪 / 里程碑）
- Dashboard 不是 Artifact，也不参与追溯链；它是框架维护的基础设施视图
- ExecSpec 执行进度不在本文件记录，仅记录 Stage 1/2/3 推敲状态
- 仅由 Session 1/2 更新；Session 3/4 只读，任何更改需用户明确授权

### 1.2 结构锚点（创建/更新/查询都依赖）
- 标题：`# 项目进度仪表盘`
- 固定“文件定位”引用块：紧随标题后的 `> **文件定位**: ...`（见 Section 2.1 模板）
- 固定锚点：`## 项目概览`
- 固定锚点：`## 阶段进度` + `### Stage 1/2/3: ...`
- 固定锚点：`## 意图状态追踪`（含表格；3个意图：Stage 1/2/3 推敲）
- 固定锚点：`## 里程碑`
- 固定尾部：`*最后更新: YYYY-MM-DD HH:MM:SS*`

---

## Section 2: 创建约定 (How to Create)

### 2.1 标准模板快照（自包含）

> **维护者提示**: 若 SSOT 模板变更，请同步更新本节 code block（保持逐行一致）。

```markdown
# 项目进度仪表盘

> **文件定位**: `spec/` 元数据（Metadata）- 项目进度的可视化快照（非 Artifact，不参与追溯链）
> **更新口径**: 以 [spec_artifacts_registry.md](./spec_artifacts_registry.md) 为计数来源；状态机只允许 `NOT_STARTED/INITIALIZED/REFINED/LOCKED`
> **权限边界**: 仅 Session 1/2 负责更新；Session 3/4 只读（如需更改需用户明确授权）

## 项目概览
- **项目名称**: `{SPEC_PRJ_NAME}`
- **执行级别**: `{SPEC_PRJ_LEVEL}`
- **协作模式**: `{SPEC_USER_COLLABORATION_MODE}`
- **启动时间**: `{YYYY-MM-DD HH:MM:SS}`

## 阶段进度

### Stage 1: REQUIREMENTS
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **Artifact统计**: US={count}, AC={count}, NFR={count}

### Stage 2: DESIGN
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **Artifact统计**: VS={count}, SD={count}, DM={count}, UID={count}, CONTRACT={count}

### Stage 3: VERIFICATION
- **状态**: `NOT_STARTED` | `INITIALIZED` | `REFINED` | `LOCKED`
- **开始时间**: `TBD`
- **Artifact统计**: STRUCT={count}, AICTXT={count}, GOAL={count}, SC={count}

## 意图状态追踪

> **意图提示**: 本表仅跟踪 `spec/` 推敲阶段的 **3 个意图**（Stage 1/2/3）。
> 本表只做“状态记录/前置依赖声明”，不作为执行指令（避免越界）。

| 意图 | 状态 | 备注 |
|------|------|------|
| REQUIREMENTS 推敲 | ⬜ 待开始 | 参考 `spec/spec_variables.md` 中 Stage 1 状态推进（NOT_STARTED → ... → LOCKED） |
| DESIGN 推敲 | ⬜ 待开始 | 参考 `spec/spec_variables.md` 中 Stage 2 状态推进（NOT_STARTED → ... → LOCKED） |
| VERIFICATION 推敲 | ⬜ 待开始 | 参考 `spec/spec_variables.md` 中 Stage 3 状态推进（NOT_STARTED → ... → LOCKED） |

> **状态说明**: ⬜ 待开始 → 🔄 进行中 → ✅ 已完成 | 🔒 未就绪（有前置依赖）

## 里程碑
- **TBD**: 脚手架搭建完成
- **TBD**: REQUIREMENTS推敲完成
- **TBD**: DESIGN推敲完成
- **TBD**: VERIFICATION推敲完成

---

*最后更新: {YYYY-MM-DD HH:MM:SS}*
```

### 2.2 创建流程（逐字复制 + 占位符替换）
1. 创建目标文件：`spec/spec_dashboard.md`
2. 将本文件 Section 2.1 code block **逐行复制**到目标文件（不新增/不删减/不重排任何行）
3. 仅替换占位符（最小化初始化）：
   - `{SPEC_PRJ_NAME}` / `{SPEC_PRJ_LEVEL}` / `{SPEC_USER_COLLABORATION_MODE}`：替换为真实值
   - `启动时间`：替换为当前时间戳
   - Stage 1/2/3 初始 `- **状态**:` 设为 `NOT_STARTED`
   - `Artifact统计` 的 `{count}` 初始化为 `0`
   - 文件末尾 `*最后更新: {YYYY-MM-DD HH:MM:SS}*` → 当前时间戳

### 2.3 创建后自检（机械判定）
- [ ] 4个核心区块存在：项目概览/阶段进度/意图状态追踪/里程碑
- [ ] 阶段进度按 Stage 1/2/3 组织（禁止改写为步骤清单）
- [ ] 包含“意图状态追踪”表格（结构与本文件 Section 2.1 code block 一致）
- [ ] 文件末尾存在最后更新时间戳

---

## Section 3: 更新约定 (How to Update)

### 3.0 更新权限（边界）
- 更新行为仅限 Session 1/2；Session 3/4 不得更新本文件
- 如编译/执行阶段发现需要修正，必须先获得用户明确授权后再更新

### 3.1 阶段进度更新
- 更新定位：对应 `### Stage N: ...` 区块内部
- 仅更新该 Stage 的：
  - `- **状态**:` / `- **开始时间**:` / `- **Artifact统计**: ...`

### 3.2 Artifact 统计更新
- **数据源建议**：以 `spec/spec_artifacts_registry.md` 为准进行计数
- 每次新增/变更 Artifact 后，同步更新对应 Stage 的统计数
- **Level适用性提示**：L1/L2/L3 使用同一套 Artifact 类型；差异仅体现在内容深度，不体现在统计字段。
  - 若某类 Artifact 尚未创建：保持 `{count}=0`，不得删除字段/改写顺序

### 3.3 意图状态追踪更新
- 仅更新表格中的“状态/备注”，不改变表格结构与列名
- 保持状态说明行不变（`⬜/🔄/✅/🔒` 的含义固定）
- 推敲阶段（意图1/2/3）只更新对应推敲行；不新增执行期意图行

### 3.4 里程碑更新
- 可将占位符日期替换为真实日期，或追加新的里程碑行
- 不重排既有里程碑顺序（保持时间线可读）

### 3.5 更新时间戳
- 任何更新后，必须同步更新文件末尾 `*最后更新: ...*`

---

## Section 4: 读取约定 (How to Read / Query)

### 4.1 查询用例
- 获取项目基本信息：读取 `## 项目概览` 区块
- 获取当前阶段状态：读取 `## 阶段进度` 下对应 Stage 的 `- **状态**:`
- 获取 Artifact 分布：读取各 Stage 的 `- **Artifact统计**:`
- 判断下一步“意图”推进：读取 `## 意图状态追踪` 表格
- 获取关键事件时间线：读取 `## 里程碑` 列表

---

## Section 5: 质量自检清单
- [ ] 标题后存在固定引用块（2行：`> **文件定位**:` + `> **更新口径**:`）
- [ ] 结构锚点完整（4区块 + 3个Stage + 表格 + 时间戳）
- [ ] 阶段进度未被替换为步骤清单/执行计划
- [ ] Artifact 统计字段仍保持本文件模板的键名与顺序
- [ ] “意图状态追踪”表格保持 3 个意图行（Stage 1/2/3），且表头不变
- [ ] 不存在额外章节/额外字段

---

## Section 6: 禁止行为 (ZERO TOLERANCE)
- ❌ 将本文件改写为 checklist/执行计划
- ❌ 删除/改名“意图状态追踪”表格
- ❌ 自创新的 dashboard 字段或章节（如“技术偏好/下次行动/工具配置”）
- ❌ 将 dashboard 注册为 artifact
- ❌ Session 3/4 修改 `spec/spec_dashboard.md`（除非用户明确授权）
