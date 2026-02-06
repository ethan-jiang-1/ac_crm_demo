# AGENTIC SPEC FORGE（ASF） SKILL 自动加载引擎 - AUTO_SKILL_LOADER

> 📖 **核心概念**: 本文档采用函数式设计模式，定义可执行函数供 AI Agent 调用
> 🎯 **功能定位**: SKILL 自动加载组件，智能匹配并执行 SKILL，为 WORKFLOW HITL 场景提供专业工具支持（基于description语义推断：Production类创建指导 + Quality类自动检查）
> 🔗 **依赖关系**: 与 WORKFLOW HITL 场景协同，在文档创建/验收失败时提供专业方法指导，无缝集成最小化学习成本
> 📋 **文档约定**: 本MD为AI可执行函数文档，使用 YAML 格式定义接口，优化 LLM 理解和执行能力，跨平台兼容

---

## 📋 架构说明

- 本文档是 SKILL 子系统**执行层**（检测→匹配→加载→执行），与发现层（挂载点推荐）互补协作
- 定义7个子函数（AI读取后在内存中执行的虚拟函数），集成到 WORKFLOW/ENTRY HITL 场景：
  - **4个基础函数**: CONTEXT_DETECTOR（上下文检测）→ MATCHER（匹配+意图识别）→ CONTENT_LOADER（内容加载）→ EXECUTOR（执行SKILL）
  - **3个辅助函数**: SKILL_INTRODUCER（介绍SKILL）、USAGE_GUIDE（使用指导）、SKILL_RECOMMENDER（推荐SKILL）

---

## 🤖 AI Agent 执行协议

**⭐ 强制行为约定**：

当 AI Agent 读取并"挂载"本文档后，必须在后续每次处理用户输入时执行以下检测：

### 输出纪律（Stage 1/2/3 Skill：UPIR 低噪音约束）

> 适用：`stage: REQUIREMENTS | DESIGN | VERIFICATION` 的 SKILL（含三阶段 spike/检查/生成类工具）。

**默认策略（优先级从高到低）**：
- ✅ **只写权威文件**：只允许写入/更新 *Artifact Host Files*（例如 `spec/requirements/*.md`），并同步 `spec/spec_artifacts_registry.md`（如适用）。
- ✅ **尽量不落盘**：分析/草稿/总结优先放在对话上下文（in-memory），避免生成低信噪比文件污染 `spec/`。
- ✅ **报告默认在对话中展示**：检查/汇总/建议类输出默认直接回显；仅当用户明确要求"落盘保存"时，才写入 `{项目根目录}/_reports/_*.md`（报告）或 `{项目根目录}/_temp/_*.md`（临时草稿）。
- ✅ **如必须落盘临时内容**：报告类写入 `{项目根目录}/_reports/`；草稿类写入 `{项目根目录}/_temp/`；两者文件名必须以 `_` 开头（UPIR 可忽略）。不得在 `spec/` 目录树下创建临时文件/目录（含 `spec/**/_scratch/`）。
  - 临时文件不得登记到 `spec/spec_artifacts_registry.md`；不得作为后续步骤的必读输入；不得替代 Artifact Host File 的权威内容。
  - 文件数量控制：默认不落盘；如确需落盘，默认 **最多 1 个**（除非用户明确要求拆分/长期保留）。

**收口要求（Skill 结束前必须做到）**：
- 把可复用结论合并回 Artifact Host File（或用最小改动更新 Artifact Host File），并在回复中列出："写入了哪些权威文件"。
- 若产生 `_temp/_*.md` 或 `_reports/_*.md`：在回复中给出 1 行指针（路径 + 用途），并说明其为"非权威/可忽略"。

### /// 前缀触发机制

1. **前缀检测**：检查用户输入是否以 `///` 开头
2. **触发执行**：如检测到 `///`，立即调用 AUTO_SKILL_LOADER 主函数
3. **优先级**：`///` 命令处理**优先于**当前 Task 流程
4. **恢复流程**：SKILL 执行完成后，继续当前 Task

### 触发示例

| 用户输入 | 触发? | 行为 |
|---------|-------|------|
| `///帮助` | ✅ 是 | 调用 AUTO_SKILL_LOADER，展示第一级（阶段 + 基础） |
| `有什么工具可以用？` | ❌ 否 | 不触发SKILL；提示使用 `///help` 查看可用 SKILL 列表 |
| `///更多帮助` | ✅ 是 | 调用 AUTO_SKILL_LOADER，展示第二级（高级 + 其他） |
| `还有别的吗？` | ❌ 否 | 不触发SKILL；提示使用 `///更多帮助` 查看进阶列表 |
| `///user-story-format` | ✅ 是 | 精确匹配并加载该 SKILL |
| `///检查需求` | ✅ 是 | 语义匹配相关 SKILL |
| `怎么写 User Story？` | ❌ 否 | 继续正常对话（不触发SKILL） |
| `请帮我检查需求` | ❌ 否 | 继续正常对话（无 `///` 前缀，且无明确SKILL意图） |
| `/help` | ❌ 否 | 继续正常对话（不是 `///` 前缀） |

### `///帮助` 两级渐进式展示

**第一级：基础帮助**（显式命令）：
- **触发方式**：
  - 显式命令：`///帮助` / `///help`

- **展示内容**：
  1. 读取当前 Stage 对应的索引文件：
     - REQUIREMENTS → `_INDEX_STAGE_1.md`
     - DESIGN → `_INDEX_STAGE_2.md`
     - VERIFICATION → `_INDEX_STAGE_3.md`
     - EXECSPEC_COMPILE → `_INDEX_EXECSPEC_COMPILE.md`
     - EXECSPEC_FULFILL → `_INDEX_EXECSPEC_FULFILL.md`
  2. **优先展示最常用的 SKILL**：
     - 当前阶段专项 SKILL (requirements/design/verification/execspec_compile/execspec_fulfill)
     - 通用 Skill 🌟 (common)
  3. 说明使用方式：`///skill-name` 调用具体 SKILL
  4. **引导提示**：
     - "💡 需要更多高级工具？输入 `///更多帮助` 查看进阶 SKILL"

**第二级：完整帮助**（显式命令）：
- **触发方式**：
  - 显式命令：`///更多帮助` / `///help more`

- **展示内容**：
  1. 展示第一级未显示的所有 SKILL：
     - 设计阶段原则 Skill 🎓 (design) - principle-solid / separation-of-concerns-check
     - 其他类别 SKILL（execspec_compile/execspec_fulfill/special等，如果存在）
  2. 说明使用方式：`///skill-name` 调用具体 SKILL
  3. **引导提示**：
     - "📌 这些是进阶工具，建议先掌握基础 SKILL 后使用"

---

## 📁 依赖资源清单

**必需文件**:

| 文件路径 | 用途 | 缺失时处理 |
|---------|------|-----------|
| `_INDEX_STAGE_1.md` | REQUIREMENTS 阶段 SKILL 索引 | ASL_MATCHER 返回 `{error: true, reason: "_INDEX缺失"}` |
| `_INDEX_STAGE_2.md` | DESIGN 阶段 SKILL 索引 | 同上 |
| `_INDEX_STAGE_3.md` | VERIFICATION 阶段 SKILL 索引 | 同上 |
| `_INDEX_EXECSPEC_COMPILE.md` | EXECSPEC_COMPILE 阶段 SKILL 索引 | 同上 |
| `_INDEX_EXECSPEC_FULFILL.md` | EXECSPEC_FULFILL 阶段 SKILL 索引 | 同上 |
| `{category}/{skill-name}/SKILL.md` | 具体 SKILL 定义文件 | ASL_CONTENT_LOADER 尝试3级路径，失败后触发降级 |
| `_ASL_CONFUSION_DETECTOR.md` | 困惑检测子函数定义（轻量版） | 调用 ASL_CONFUSION_DETECTOR 前读取 |

**_INDEX 文件格式**（Markdown表格）:
```markdown
| Skill 名称 | 用途 | 相对路径 |
|-----------|------|---------|
| {skill-name} | {用途描述} | {category}/{skill-name}/SKILL.md |
```

**SKILL.md 文件结构**（预期章节）:
```markdown
---
name: skill-name
description: SKILL用途描述
---

## 概述
## 创建步骤 / 检查步骤 / 执行步骤
## 检查清单
## 示例 / 模板
```

**资源生成来源**:
- `_INDEX_STAGE_*.md` / `_INDEX_EXECSPEC_*.md`: 由 PP_1（SKILL索引生成流程）生成
- `SKILL.md`: 由 SKILL 作者按照创作规范创建

---

## 🏷️ 核心术语定义

| 术语 | 定义 |
|------|------|
| **SKILL** | 可执行的专业方法工具，AI从description语义推断类型：Production类（创建/修复文档）和Quality类（自动验证+报告） |
| **SKILL 路由阶段(Skill_Routing_Stage)** | 当前工作阶段枚举（canonical：REQUIREMENTS/DESIGN/VERIFICATION/EXECSPEC_COMPILE/EXECSPEC_FULFILL），决定优先使用的索引文件 |
| **STAGE_NUM** | 阶段编号（1/2/3），用于优先选择 `_INDEX_STAGE_{N}.md`（Stage 1/2/3 推敲场景） |

---

## 📊 数据格式 Schema

> **设计理念**: 从上游上下文读取所需信息（SKILL 路由阶段(Skill_Routing_Stage), USER_INTENT, SPEC_PRJ_ROOT_DIR等），数据结构灵活适配。
>
> **核心机制**:
> - INPUT: 用户自然语言 + 项目上下文
> - OUTPUT: 执行结果（成功/无匹配/错误）+ SKILL内容/报告
> - INTERNAL: context_object → match_result → skills_content（AI自动推断构建）

---

## 🔧 AUTO_SKILL_LOADER（主函数）

**触发条件**: WORKFLOW HITL 挂载点 / 用户显式调用 `///skill-name` / AI 智能建议

**输入/输出**: LLM从对话上下文读取（SKILL 路由阶段(Skill_Routing_Stage)/挂载点/意图），输出markdown格式的SKILL列表/执行结果/建议

**执行策略**:

```yaml
P (Plan):
  目标: 根据用户意图和当前上下文自动加载并执行合适的 SKILL
  策略: 顺序调用 4 个子函数（检测→匹配→加载→执行）

D (Do):
  1. 调用 ASL_CONTEXT_DETECTOR → context_object
  2. 调用 ASL_MATCHER → match_result
  3. IF matched: 调用 ASL_CONTENT_LOADER → skills_content
  4. IF loaded: 调用 ASL_EXECUTOR → execution_result

C (Check):
  - [ ] 上下文检测成功
  - [ ] SKILL 匹配完成
  - [ ] 内容加载成功（如有匹配）
  - [ ] 执行完成并有结果（如有加载）

A (Act):
  成功: 返回 execution_result 给 WORKFLOW
  失败: 触发 HITL 或返回空操作标识
  无匹配: 流程正常继续（SKILL 是可选增强）
```

**错误处理**:
- 遇到错误时，向用户说明情况并提供建议
- 上下文检测失败 → 使用降级上下文继续执行
- SKILL 匹配无结果 → 告知用户"暂无匹配SKILL"，不视为错误
- 所有 SKILL 加载失败 → 触发 HITL，提示用户手动介入

---

## 🔍 ASL_CONTEXT_DETECTOR（子函数1：上下文检测）

**功能**: 解析当前执行上下文，识别当前挂载点状态

**输入/输出**: 从对话上下文提取 SKILL 路由阶段(Skill_Routing_Stage)/挂载点/意图 → 输出 context_object（json/yaml，含 skill_routing_stage/task/is_hitl_mount/mount_type 等）

**执行策略**:

```yaml
P (Plan):
  目标: 构建结构化上下文对象
  策略: 验证上下文 → 识别挂载点 → 提取意图 → 解析数据

D (Do):
  1. 验证并解析基础上下文（SKILL 路由阶段(Skill_Routing_Stage)/TASK）

  2. 识别挂载点类型:
     文档创建失败场景 → creation_failure
     验收失败场景 → validation_failure
     其他场景 → null（非挂载点）

  3. 提取用户意图:
     - 关键词: 动词（创建/修复/检查）+ 名词（需求/设计/测试）
     - 显式调用: "///" 前缀识别
     - 动作类型: create/fix/check/validate

  4. 解析数据对象:
     validation_failure → 提取失败验收项、维度、问题描述
     creation_failure → 提取失败原因、重试次数、已尝试方案

  5. SKILL 路由阶段(Skill_Routing_Stage) 名称标准化（容错）:
     - 仅允许 canonical 枚举值：REQUIREMENTS / DESIGN / VERIFICATION / EXECSPEC_COMPILE / EXECSPEC_FULFILL
     - 若 SKILL 路由阶段(Skill_Routing_Stage) 非法：
       - 不触发 HITL（避免噪声）
       - 直接降级为 SKILL 路由阶段(Skill_Routing_Stage)=REQUIREMENTS（最保守）
       - 输出一行提示："Invalid Skill_Routing_Stage: {raw} → fallback to REQUIREMENTS"

  6. 构建完整 context_object

C (Check):
  - [ ] SKILL 路由阶段(Skill_Routing_Stage) 有效（REQUIREMENTS/DESIGN/VERIFICATION/EXECSPEC_COMPILE/EXECSPEC_FULFILL）
  - [ ] SKILL 路由阶段(Skill_Routing_Stage) 已标准化（容错别名处理）
  - [ ] WORKFLOW_TASK 格式正确（Task-SX-Y）
  - [ ] 挂载点状态判定准确
  - [ ] 用户意图关键词提取完整

A (Act):
  成功: 返回结构化 context_object（供后续子函数使用）
  失败: 构建降级上下文继续执行（使用默认值/最保守配置）
```

**错误处理**:

| 错误类型 | 错误码 | Fallback 行为 |
|---------|--------|--------------|
| SKILL 路由阶段(Skill_Routing_Stage) 无效 | `E_CTX_001` | 使用 SKILL 路由阶段(Skill_Routing_Stage)=REQUIREMENTS（最保守） |
| WORKFLOW_TASK 格式错误 | `E_CTX_002` | 解析 SKILL 路由阶段(Skill_Routing_Stage) 推断 stage_num |
| DATA_OBJECT 解析失败 | `E_CTX_003` | 设置 data_object={type: null, content: null} |
| USER_INTENT 为空 | `E_CTX_004` | 不视为错误，设置 intent_keywords=[]，继续执行 |

---

## 🔍 ASL_CONFUSION_DETECTOR（轻量定义）

为避免 `_AUTO_SKILL_LOADER.md` 过重，困惑检测细则已迁移到轻量文件：
`_sys/spec_stage_skill/_ASL_CONFUSION_DETECTOR.md`
（如不可用，读 `AGENTIC_SPEC_FORGE/spec_stage_skill/_ASL_CONFUSION_DETECTOR.md`）。

该检测器**只判断是否困惑**（is_confusion + confusion_type），**不负责路由**；
路由由本文件根据 `SKILL 路由阶段(Skill_Routing_Stage)` 完成。

---

## 🔍 ASL_MATCHER（子函数2：SKILL 匹配）

**功能**: 从当前阶段对应的 _INDEX_STAGE_*.md 或 _INDEX_EXECSPEC_*.md 中查找最匹配的 SKILL

**输入/输出**: context_object + 用户意图 → match_result（json/yaml，含matched状态/SKILL列表/name/path/confidence等）

**执行策略**:

```yaml
P (Plan):
  目标: 智能匹配最相关 SKILL
  策略: 3个优先级（精确匹配 → 语义匹配 → 通用匹配）
  输出: 最多3个 SKILL，按优先级排序

D (Do):
  1. 加载当前阶段的索引文件：
     - REQUIREMENTS → `_INDEX_STAGE_1.md`
     - DESIGN → `_INDEX_STAGE_2.md`
     - VERIFICATION → `_INDEX_STAGE_3.md`
     - EXECSPEC_COMPILE → `_INDEX_EXECSPEC_COMPILE.md`
     - EXECSPEC_FULFILL → `_INDEX_EXECSPEC_FULFILL.md`

  2. 执行匹配（按优先级）:

     优先级-1: 困惑检测（ASL_CONFUSION_DETECTOR）

       如未加载 ASL_CONFUSION_DETECTOR：先读取 `_sys/spec_stage_skill/_ASL_CONFUSION_DETECTOR.md`
       调用 ASL_CONFUSION_DETECTOR(user_input)

       IF result.is_confusion == true:
         → stage = context_object.skill_routing_stage
         → skill_map = {
             REQUIREMENTS: "confusion-helper-requirements",
             DESIGN: "confusion-helper-design",
             VERIFICATION: "confusion-helper-verification",
             EXECSPEC_COMPILE: "confusion-helper-execspec-compile",
             EXECSPEC_FULFILL: "confusion-helper-execspec-fulfill"
           }
         → skill_name = skill_map[stage]
         → 直接调用 ASL_CONTENT_LOADER 加载 skill_name
         → 调用 ASL_EXECUTOR 执行该 SKILL
         → return（不继续优先级0-3）

       # 否则继续现有流程

     优先级0-意图识别（命令意图3种）:
       分析用户输入（已通过 `///` 触发）的命令意图，识别以下3种意图：

       【意图A - 执行SKILL】:
         触发词: `///skill-name`（显式前缀）
         行为: 跳到优先级1-精确匹配或优先级0.5-模糊匹配

       【意图B - 介绍SKILL】:
         触发词: "介绍XX"/"XX是什么"/"XX做什么"/"告诉我XX的作用"
         行为: 调用 ASL_SKILL_INTRODUCER（子函数5）
         → 从SKILL.md提取：Front Matter + 概述 + 适用场景 + 相关Skills
         → 返回markdown格式介绍，不继续后续匹配

       【意图C - 使用指导】:
         触发词: "怎么用XX"/"XX的使用方法"/"如何使用XX"/"XX的操作步骤"/"第一步做什么"
         行为: 调用 ASL_USAGE_GUIDE（子函数6）
         → 从SKILL.md提取：📥📤🎯 + 常见问题
         → 返回markdown格式使用指导，不继续后续匹配

       **意图识别优先级**: B > C > A
       （先判断询问信息，再判断使用指导，最后执行SKILL）

     优先级0.5-模糊匹配（智能补全和纠正）:
       IF 用户输入 `///` 但skill-name不完整或模糊
         → 从 INDEX 加载可用 SKILL 列表，执行模糊匹配：

         【策略1 - 前缀匹配（高置信度 >90%）】:
           从 INDEX 中找到唯一前缀匹配的 SKILL
           AI行为: 直接加载（提示"找到 {skill-name}，正在加载..."）
           继续: 跳转到优先级1-精确匹配流程

         【策略2 - 子串匹配（中置信度 70-90%）】:
           从 INDEX 中找到多个包含关键词的 SKILL（2-5个）
           AI行为: 询问用户"您是想用以下哪个SKILL？[动态列表]"
           继续: 根据用户选择跳转到优先级1

         【策略3 - 语义相似（低置信度 60-70%）】:
           从 INDEX 中根据 description 语义找到相关 SKILL（1-2个）
           AI行为: 建议"是想用 {skill-name} 吗？（是/否/查看其他）"
           继续: 根据用户确认跳转到优先级1或重新匹配

         【策略4 - 无匹配（<60%）】:
           无匹配项
           AI行为: "未找到匹配SKILL，当前阶段可用SKILL：[从INDEX提取前3个]"
           继续: 不继续后续匹配，等待用户重新输入

         **学习积累（可选）**:
           - 记录用户模糊输入→最终选择的映射
           - 优化未来匹配权重（基于历史选择）

     优先级1-精确匹配:
       IF user_intent.explicit_skill != null (如 `///user-story-format`)
         → 查找 _INDEX 中的对应 SKILL

     优先级2-语义匹配（智能理解用户需求）:
       A. 根据挂载点类型和当前阶段，从 INDEX 加载候选 SKILL
       B. 根据验收失败项关键词，在 INDEX 中搜索相关 SKILL
       C. **语义理解用户表达**：
          - 从用户输入提取关键词（如"User Story"、"代码质量"、"接口设计"）
          - 在 INDEX 的 description 字段中搜索相关 SKILL
          - 按相关度排序，返回前1-3个
       D. 根据用户意图关键词搜索 _INDEX 的 description 列

     优先级3-通用匹配（分层推荐）:
       IF 候选列表为空 AND is_hitl_mount
         → 从 INDEX 中提取 common 类别的 SKILL（通用质量检查类）
         → 说明：如需设计原则检查，可从 design 类别选择（principle-solid/separation-of-concerns-check）

  3. 排序和筛选: 取前3个，计算置信度（high/medium/low）

C (Check):
  - [ ] _INDEX 文件加载成功
  - [ ] 匹配逻辑执行完成
  - [ ] 候选列表有效且不超过3个

A (Act):
  有匹配: 返回匹配结果（json/yaml格式，供后续子函数使用）
  无匹配: 返回无匹配状态（不视为错误）
  失败: 返回错误状态，触发降级处理或HITL
```

**错误处理**:

| 错误类型 | 错误码 | Fallback 行为 |
|---------|--------|--------------|
| _INDEX 文件不存在 | `E_MATCH_001` | 返回 `{error: true, reason: "当前阶段索引缺失"}` |
| _INDEX 表格解析失败 | `E_MATCH_002` | 返回 `{error: true, reason: "表格格式错误"}` |
| 显式调用的 SKILL 不存在 | `E_MATCH_003` | 继续语义匹配，不视为致命错误 |
| 所有优先级都无匹配 | `E_MATCH_004` | 返回 `{matched: false}`，不视为错误 |

---

## 🔍 ASL_CONTENT_LOADER（子函数3：内容加载）

**功能**: 加载匹配的 SKILL 文件内容

**输入/输出**: match_result + SPEC_PRJ_ROOT_DIR → skills_content（json/yaml，含loaded状态/SKILL内容数组/name/path/content/metadata等）

**执行策略**:

```yaml
P (Plan):
  目标: 3级路径加载机制
  策略:
    主路径: {SPEC_PRJ_ROOT_DIR}/_sys/spec_stage_skill/{path}
    备选路径: AGENTIC_SPEC_FORGE/spec_stage_skill/{path}
    降级: 高置信度触发HITL，低置信度跳过

D (Do):
  FOR EACH skill IN match_result.skills:
    1. 尝试主路径 → 成功则解析内容
    2. 失败则尝试备选路径 → 成功则解析内容
    3. 仍失败则降级处理:
       - high confidence: 触发 HITL（让用户提供路径或跳过）
       - medium/low: 自动跳过

    4. 解析 SKILL 内容（如加载成功）:
       - Front Matter（name, description, stage）
       - 主要章节（概述/步骤/检查清单/示例）
       - 构建 skill_content 对象

    5. 记录结果: loaded_skills 或 skipped_skills

C (Check):
  - [ ] 至少尝试了主路径
  - [ ] 路径失败时尝试了备选路径
  - [ ] 降级处理按置信度正确触发
  - [ ] Front Matter 解析正确（如成功）

A (Act):
  成功: 返回已加载的SKILL内容（json/yaml格式，供后续子函数使用）
  部分成功: 返回部分加载结果 + 跳过列表
  失败: 返回加载失败状态，触发HITL
```

**错误处理**:

| 错误类型 | 错误码 | Fallback 行为 |
|---------|--------|--------------|
| 主路径和备选路径都失败（high confidence） | `E_LOAD_001` | 触发 HITL：询问用户提供路径或跳过 |
| 主路径和备选路径都失败（medium/low） | `E_LOAD_002` | 自动跳过，记录到 skipped_skills |
| SKILL.md Front Matter 缺失 | `E_LOAD_003` | 使用默认值：`{name: "unknown", description: "...", stage: context.stage}` |
| SKILL.md 主要章节缺失 | `E_LOAD_004` | 部分解析，标记 `{load_status: "partial"}` |
| 所有 SKILL 都跳过 | `E_LOAD_005` | 返回 `{loaded: false, reason: "所有 SKILL 加载失败"}` |

---

## 🔍 ASL_EXECUTOR（子函数4：执行 SKILL）

**功能**: 执行加载的 SKILL 指令，与用户交互完成任务

**输入/输出**: skills_content + context_object → markdown格式的执行过程/修复建议/后续步骤（展示给用户）

**执行策略**:

```yaml
P (Plan):
  目标: 区分 Production/Quality SKILL，执行对应逻辑
  策略:
    Production: 引导用户创建/修复文档（交互式）
    Quality: 自动检查并生成报告（自动化）

D (Do):
  FOR EACH skill_content IN skills_content:

    1. 识别 SKILL 类型（从 description 或 INDEX 中动态推断）:
       - 从 description 判断：包含"生成"/"转换"/"创建" → Production 类
       - 否则归类为 Quality SKILL

    2. 执行分支:

       【Production SKILL】:
         - 展示 SKILL 概述和用途
         - 询问用户选择: 按步骤指导 / 自己控制节奏 / 跳过
         - 根据选择展示步骤和检查清单
         - 完成后验证，记录用户决策

       【Quality SKILL】:
         - 加载验证规则（从 skill_content.key_sections.steps）
         - 对目标文档执行检查（使用 Read/Grep 工具）
         - 分类问题: 高置信度（可自动修复）vs 低置信度（需人工）
         - 生成验证报告（通过/可修复/需人工）
         - 询问是否执行自动修复
         - 执行修复（如用户同意），记录结果

    3. 记录执行结果:
       - skill_name, inferred_type（从description推断）, status（completed/partial/skipped/failed）
       - actions_taken: [操作列表]
       - issues_fixed: [{file, line, issue, fix}]
       - issues_marked: [{file, line, issue, suggestion}]
       - user_decisions: {used_guidance, auto_fix_approved, custom_choices}

C (Check):
  - [ ] SKILL 类型识别正确
  - [ ] 用户交互流程完整
  - [ ] Production: 步骤指导完成
  - [ ] Quality: 检查执行完成，报告生成
  - [ ] 执行结果记录完整

A (Act):
  成功: 向用户展示执行结果（markdown文本）+ 后续建议
  部分成功: 展示完成部分 + 未完成说明 + 建议
  失败: 说明失败原因，提供替代方案或手动指导
```

**错误处理**:

| 错误类型 | 错误码 | Fallback 行为 |
|---------|--------|--------------|
| SKILL 类型识别失败 | `E_EXEC_001` | 默认使用 Production 模式 |
| 验证规则加载失败（Quality SKILL） | `E_EXEC_002` | 跳过该 SKILL，标记 `{status: "failed", reason: "规则加载失败"}` |
| 文档检查工具不可用 | `E_EXEC_003` | 返回部分结果，提示用户手动检查 |
| 用户取消执行 | `E_EXEC_004` | 标记 `{status: "user_cancelled"}`，不视为错误 |
| 自动修复失败 | `E_EXEC_005` | 记录失败原因到 issues_marked，继续执行 |

---

## 🔍 ASL_SKILL_INTRODUCER（子函数5：介绍SKILL）

**功能**: 当用户询问某个SKILL详情时，从SKILL.md动态提取信息生成介绍

**回答问题**: "这是什么"（what）

**触发词**: 介绍、是什么、做什么、作用、告诉我XX

**与其他函数的区别**:
- vs ASL_USAGE_GUIDE: INTRODUCER回答"what"（功能介绍），GUIDE回答"how"（操作步骤）
- vs ASL_EXECUTOR: INTRODUCER只展示信息，EXECUTOR执行SKILL
- vs ASL_WORKFLOW_RECOMMENDER: INTRODUCER响应用户主动询问，RECOMMENDER自动推荐

**输入/输出**: skill_name → markdown格式的SKILL介绍

**提取章节**（从现有SKILL.md）:
- Front Matter（必选）
- ## 概述 - 核心价值前3条（必选）
- ## 适用场景 - 场景1（必选）
- ## 相关 Skills（可选）

**输出格式**:

```markdown
# {skill_name}

{description}

**核心价值**：
- {核心价值1}
- {核心价值2}
- {核心价值3}

**典型场景**：{适用场景1的描述}

**相关工具**：{前置/后续SKILL}

💡 **下一步**：输入 `///{skill_name}` 使用，或询问 "怎么用 {skill_name}" 获取详细指导
```

**执行策略**:

```yaml
P (Plan):
  目标: 动态生成SKILL介绍
  策略: 读取SKILL.md → 提取章节 → 生成markdown介绍

D (Do):
  1. 使用ASL_CONTENT_LOADER加载SKILL.md

  2. 提取信息（从标准章节动态读取）:
     - Front Matter: name, description, stage
     - 从description语义推断: SKILL类型（Production/Quality/Enhancement）
     - 概述章节: "核心价值"列表前3条
     - 适用场景章节: 场景1的标题和描述
     - 相关Skills章节: "前置"和"后续"SKILL

  3. 生成介绍文本:
     - 使用markdown格式
     - 保留emoji和图标
     - 添加"下一步"建议

  4. 错误处理（3级降级策略）:
     Level 1 - 缺少"概述"或"适用场景":
       → 显示Front Matter + 提示"详细信息缺失"
       → 输出: "[{name}]: {description}。用法：///{name}"

     Level 2 - Front Matter缺失或格式错误:
       → 从文件名提取skill_name
       → 输出: "⚠️ 元信息缺失，基本信息：{从文件名推断}"

     Level 3 - 文件不存在或无法读取:
       → 返回错误信息 + 显示可用SKILL列表
       → 输出: "❌ 无法找到SKILL '{name}'，可用SKILL：[列表]"

C (Check):
  - [ ] SKILL.md 加载成功
  - [ ] 信息提取完整（Front Matter + 概述 + 场景）
  - [ ] markdown格式正确
  - [ ] 相关SKILL提取准确

A (Act):
  成功: 向用户展示介绍（markdown文本）+ "下一步"建议
  失败: 降级处理（根据错误级别）
```

**错误处理**:

| 错误类型 | 错误码 | Fallback 行为 |
|---------|--------|--------------|
| 缺少章节 | `E_INTRO_001` | Level 1降级：显示Front Matter |
| Front Matter错误 | `E_INTRO_002` | Level 2降级：从文件名推断 |
| 文件无法读取 | `E_INTRO_003` | Level 3降级：显示可用SKILL列表 |

---

## 🔍 ASL_USAGE_GUIDE（子函数6：使用指导）

**功能**: 当用户询问SKILL使用方法时，从SKILL.md提取操作步骤生成使用指导

**回答问题**: "怎么用"（how）

**触发词**: 怎么用、使用方法、第一步、如何使用、操作步骤

**与其他函数的区别**:
- vs ASL_SKILL_INTRODUCER: INTRODUCER回答"what"（功能介绍），GUIDE回答"how"（操作步骤）
- vs ASL_EXECUTOR: GUIDE只展示使用说明，EXECUTOR执行SKILL
- vs ASL_WORKFLOW_RECOMMENDER: GUIDE响应用户主动询问，RECOMMENDER自动推荐

**输入/输出**: skill_name → markdown格式的使用指导

**提取章节**（从现有SKILL.md）:
- ## 使用说明 - 📥 AI会读取什么（必选）
- ## 使用说明 - 📤 AI会产生什么（必选）
- ## 使用说明 - 🎯 如何使用（必选）
- ## 使用说明 - 常见问题（可选，取前2个Q&A）

**输出格式**:

```markdown
# 使用指导：{skill_name}

## 📥 准备工作

{AI会读取什么的内容}

## 🎯 操作步骤

{如何使用的内容}

## 📤 查看结果

{AI会产生什么的内容}

## ❓ 常见问题

Q: {问题1}
A: {答案1}

Q: {问题2}
A: {答案2}

💡 **启动命令**：`///{skill_name}` 或 `///{skill_name的前缀}`（支持模糊匹配）
```

**执行策略**:

```yaml
P (Plan):
  目标: 动态生成SKILL使用指导
  策略: 读取SKILL.md → 提取使用说明章节 → 生成markdown指导

D (Do):
  1. 使用ASL_CONTENT_LOADER加载SKILL.md

  2. 提取使用说明章节:
     - 定位"## 使用说明"章节
     - 提取"📥 AI会读取什么"小节内容
     - 提取"📤 AI会产生什么"小节内容
     - 提取"🎯 如何使用"小节内容
     - 提取"常见问题"小节的前2个Q&A对（如有）

  3. 生成使用指导文本:
     - 按"准备工作→操作步骤→查看结果→常见问题"顺序组织
     - 保留emoji图标（📥📤🎯❓）
     - 添加启动命令（支持模糊匹配说明）

  4. 错误处理（3级降级策略）:
     Level 1 - 缺少"常见问题"小节:
       → 显示📥📤🎯三部分 + 提示"常见问题缺失"
       → 输出: 完整使用指导 + "⚠️ 更多问题请参阅SKILL文档"

     Level 2 - "使用说明"章节缺失或格式错误:
       → 从Front Matter提取description
       → 输出: "⚠️ 使用说明章节缺失。基本用法：{description}。启动命令：///{name}"

     Level 3 - 文件不存在或无法读取:
       → 返回错误信息 + 显示当前阶段可用SKILL
       → 输出: "❌ 无法找到SKILL '{name}'，当前阶段可用SKILL：[列表]"

C (Check):
  - [ ] SKILL.md 加载成功
  - [ ] "使用说明"章节定位成功
  - [ ] 📥📤🎯 三个小节至少提取2个
  - [ ] markdown格式正确
  - [ ] 常见问题提取成功（如有）

A (Act):
  成功: 向用户展示使用指导（markdown文本）+ 启动命令
  失败: 降级处理（根据错误级别）
```

**错误处理**:

| 错误类型 | 错误码 | Fallback 行为 |
|---------|--------|--------------|
| 缺少FAQ小节 | `E_GUIDE_001` | Level 1降级：显示📥📤🎯+提示FAQ缺失 |
| 使用说明章节缺失 | `E_GUIDE_002` | Level 2降级：显示Front Matter description |
| 文件无法读取 | `E_GUIDE_003` | Level 3降级：显示当前阶段可用SKILL列表 |

---

## 🔍 ASL_SKILL_RECOMMENDER（子函数7：智能推荐SKILL）

**功能**: 基于上下文智能推荐合适的 SKILL

**调用方式**（默认不自动触发）:
- **挂载点主动调用**（高度自信时）:
  - 挂载点在合适时机自行决定调用（如 HITL 检查点、验收准备阶段）
  - ❌ 不硬编码具体步骤（如"S3-3"），由挂载点自行决定
  - ✅ 通用设计：挂载点传入 context，函数基于 context 推荐
- **用户询问“有什么SKILL/工具”**（无 `///`）: 不调用本函数；提示用户输入 `///help` 查看列表

**输入 context 参数**（通用，不绑定具体步骤）:
- skill_routing_stage: REQUIREMENTS/DESIGN/VERIFICATION/EXECSPEC_COMPILE/EXECSPEC_FULFILL（当前阶段）
- stage_num: 1/2/3（可选；用于 Stage 1/2/3 索引选择；如缺失可由 skill_routing_stage 推断）
- recent_action: "完成US编写"/"验收准备"等（最近动作描述）
- confidence_level: "high"/"medium"（调用方的置信度，high时才自动推荐）

**执行流程**:

```yaml
1. 动态加载 SKILL 列表（❌ 不要硬编码）:
   - skill_routing_stage=REQUIREMENTS → 读取 `_INDEX_STAGE_1.md`
   - skill_routing_stage=DESIGN → 读取 `_INDEX_STAGE_2.md`
   - skill_routing_stage=VERIFICATION → 读取 `_INDEX_STAGE_3.md`
   - skill_routing_stage=EXECSPEC_COMPILE → 读取 `_INDEX_EXECSPEC_COMPILE.md`
   - skill_routing_stage=EXECSPEC_FULFILL → 读取 `_INDEX_EXECSPEC_FULFILL.md`
   - 从 INDEX 中提取所有可用的 skill-name

2. 遍历每个 SKILL，动态读取内容:
   FOR each skill-name IN INDEX:
     - 读取 `{category}/{skill-name}/SKILL.md`
     - 提取 Front Matter: description, stage
     - 提取章节（如有）: "快速开始 - 预计耗时"、"限制条件 - 适用场景"

3. 语义理解和分类（从 description 动态推断）:
   Production类: 包含"生成"、"转换"、"创建" → 用于生成新内容
   Quality类: 包含"检查"、"验证"、"质量" → 用于文档完成后验证
   Enhancement类: 包含"增加"、"丰富"、"具体化" → 用于增强已有内容

4. 推荐排序:
   - 优先: 轻量级（<5min）+ 适用当前场景
   - 分组: Quality（必做）> Enhancement（建议）> Production（可选）
   - 每组最多2个，避免信息过载

5. 输出推荐列表:
   # 💡 推荐SKILL
   **当前场景**: {动态识别}
   **识别意图**: {动态推断}

	   ## 必做推荐（Quality类）
	   ### 1. {动态选择的skill_name}
	   **功能**: {从description提取}
	   **启动**: `///{skill_name}`
```

	**调用示例**:

```yaml
# 示例1：挂载点主动调用（高置信度）
用户输入: "US都写完了，接下来做什么？"
挂载点判定: 上下文信号明确（"都写完了"+"接下来做什么"），允许调用推荐
调用:
  ASL_SKILL_RECOMMENDER({
    skill_routing_stage: "REQUIREMENTS",
    stage_num: 1,
    recent_action: "完成US编写",
    confidence_level: "high"
  })
输出:
  # 💡 推荐SKILL
  **当前场景**: 推敲REQUIREMENTS阶段，US编写完成
  **识别意图**: 文档质量检查 + 准备验收

  ## 必做推荐（Quality类）
  ### 1. user-story-readability-check
  **功能**: 检查User Story是否对非技术人员友好
  **启动**: `///user-story-readability-check`

		  ## 建议推荐（Enhancement类）
		  ### 2. user-story-enrich-context
		  **功能**: 为精炼的User Story增加真实场景描述
		  **启动**: `///user-story-enrich-context`
```

---

## 🔄 整体工作流

> 📖 **图表渲染**: 以下 mermaid 图可通过以下方式查看：
> - **VSCode**: 安装 Mermaid Preview 插件
> - **Typora**: 原生支持 mermaid 渲染
> - **GitHub/GitLab**: 原生支持在 Markdown 中渲染
> - **CLI**: 使用 `mermaid-cli` (npm install -g @mermaid-js/mermaid-cli)
> - **在线预览**: https://mermaid.live

---

### 图1：顶层意图识别流程（核心）

```mermaid
flowchart TD
    Start([用户输入]) --> Detector[ASL_CONTEXT_DETECTOR<br/>检测上下文]
    Detector --> Matcher[ASL_MATCHER<br/>意图识别]
    Matcher --> IntentA{意图A<br/>执行SKILL}
    Matcher --> IntentB{意图B<br/>介绍SKILL}
    Matcher --> IntentC{意图C<br/>使用指导}

    IntentA --> FlowA[见图2详细流程]
    IntentB --> FuncB[ASL_SKILL_INTRODUCER]
    IntentC --> FuncC[ASL_USAGE_GUIDE]

    FuncB --> Output([输出给用户])
    FuncC --> Output
```

**说明**: 所有用户输入先经过上下文检测和意图识别，然后根据3种命令意图分流处理

---

### 图2：意图A执行SKILL流程（最复杂）

```mermaid
flowchart TD
    Start([意图A触发]) --> Loader[ASL_CONTENT_LOADER<br/>加载SKILL内容]
    Loader --> CheckLoad{加载成功?}

    CheckLoad -->|否| HITL[触发HITL<br/>提示手动介入]
    CheckLoad -->|是| Executor[ASL_EXECUTOR<br/>执行SKILL]

    Executor --> CheckType{SKILL类型?}
    CheckType -->|Production| Prod[引导用户<br/>创建/修复文档]
    CheckType -->|Quality| Qual[自动检查<br/>生成报告]

    Prod --> Output([向用户展示结果])
    Qual --> Output
    HITL --> Output
```

**说明**: 意图A是唯一需要4步执行的复杂流程，包含加载和执行两个阶段

---

### 图3：意图B/C辅助流程（信息查询）

```mermaid
flowchart LR
    subgraph B [意图B - 介绍SKILL]
        B1[INTRODUCER] --> B2[提取Front Matter<br/>概述/场景]
        B2 --> B3[输出markdown介绍]
    end

    subgraph C [意图C - 使用指导]
        C1[USAGE_GUIDE] --> C2[提取使用说明<br/>📥📤🎯+FAQ]
        C2 --> C3[输出markdown指导]
    end

```

**说明**: 意图B/C都是快速响应，直接调用辅助函数输出结果，无需加载和执行

---

### 文本摘要版（ASCII Fallback）

> 💡 如果无法渲染 mermaid 图，可参考以下简化文本版：

```
整体流程:
用户输入 → DETECTOR(检测上下文) → MATCHER(意图识别) → 3个分支

├─ 意图A(执行SKILL) → LOADER → EXECUTOR → 输出结果
├─ 意图B(介绍SKILL) → INTRODUCER → 输出介绍
├─ 意图C(使用指导) → USAGE_GUIDE → 输出指导

意图A详细流程:
意图A → LOADER → 加载成功? → 是 → EXECUTOR → SKILL类型?
                            │               ├─ Production → 引导创建/修复
                            │               └─ Quality → 自动检查报告
                            └─ 否 → HITL提示手动介入
```

---

### 关键特点

- **意图优先级**: B > C > A（先判断询问信息，再执行SKILL）
- **7个子函数**: 4个基础（DETECTOR/MATCHER/LOADER/EXECUTOR）+ 3个辅助（INTRODUCER/GUIDE/RECOMMENDER）
- **数据流**: 子函数间传递 json/yaml 格式，最终输出 markdown 文本给用户
- **容错机制**: 每个环节都有降级/HITL处理，保证流程可继续

---

*AUTO_SKILL_LOADER 为 SPEC 框架提供智能 SKILL 加载能力*
