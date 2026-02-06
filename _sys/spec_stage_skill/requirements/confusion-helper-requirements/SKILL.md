---
name: confusion-helper-requirements
description: 在需求阶段卡住或不确定时使用，提供人话解释和下一步指引。
type: built-in-helper
---

# REQUIREMENTS 阶段解惑助手

> **Scope**: REQUIREMENTS
>
> **版本**: 1.0.0 | **创建日期**: 2026-01-20

---

## 概述

在 REQUIREMENTS 阶段，用户可能遇到各种困惑：不知道下一步该做什么、不确定写的内容是否正确、不理解某些术语、或者遇到错误不知如何解决。本 SKILL 提供智能解惑，根据困惑类型给出人话回复和具体建议。

**核心价值**：
- 自动识别困惑类型（LOST/UNSURE/CONFUSED/STUCK）
- 提供人话回复，避免技术黑话
- 给出具体的下一步操作建议
- 关联相关 SKILL 和文档

**适合人群**：所有在 REQUIREMENTS 阶段遇到困惑的用户

---

## 困惑处理逻辑

### LOST 类型处理（定位型回复）

**触发词**: "该干啥"、"下一步"、"现在做什么"、"不知道"、"迷茫"、"卡住"

**处理策略**:

1. **感知当前进度**:
   - 检查 `spec/requirements/` 目录下的文件
   - 识别已完成的工作（US、AC、NFR等）

2. **给出下一步建议**:
   ```
   根据当前进度，建议你：

   【如果还没有 US】
   → 先创建 User Story（用户故事）
   → 可以用 ///interview-notes-to-user-stories 工具，把需求访谈转成 US

   【如果有 US 但没有 AC】
   → 为每个 US 添加验收条件（Acceptance Criteria）
   → 可以用 ///acceptance-criteria-check 工具

   【如果 US 和 AC 都有了】
   → 检查一下质量：///user-story-readability-check
   → 或者丰富场景感：///user-story-enrich-context

   【如果都完成了】
   → 准备进入 DESIGN 阶段
   → 可以先用 ///帮助 看看还有什么可以优化的
   ```

3. **提供进度检查清单**:
   ```markdown
   ## REQUIREMENTS 阶段检查清单
   - [ ] 至少有 1 个 User Story
   - [ ] 每个 US 都有验收条件（AC）
   - [ ] US 格式符合 As-Want-So 结构
   - [ ] AC 可测试、可验证
   - [ ] 考虑了非功能性需求（NFR）
   ```

### UNSURE 类型处理（调用质量检查 SKILL）

**触发词**: "对不对"、"够不够"、"行不行"、"可以吗"、"写得怎么样"

**处理策略**:

1. **识别检查对象**:
   - 从用户输入中提取关键词（US、AC、需求等）
   - 定位到具体文件

2. **调用对应的质量检查 SKILL**:
   ```
   我来帮你检查一下！

   【检查 User Story】
   → 调用 ///user-story-readability-check
   → 给出可读性评分和改进建议

   【检查验收条件】
   → 调用 ///acceptance-criteria-check（验证模式）
   → 检查 AC 是否可测试

   【检查整体质量】
   → 读取 CONSTRAINT 文件
   → 逐项检查是否符合标准
   ```

3. **给出明确结论**:
   ```
   检查结果：
   ✅ 通过：[具体项目]
   ⚠️  建议改进：[具体项目 + 改进建议]
   ❌ 需要修复：[具体项目 + 修复方法]
   ```

### CONFUSED 类型处理（术语解释）

**触发词**: "是什么"、"什么意思"、"怎么理解"、"看不懂"、"不明白"

**处理策略**:

1. **识别困惑的术语**:
   - 从用户输入中提取术语（US、AC、spec、_sys、L1/L2/L3等）

2. **提供人话解释**:
   ```
   【spec/ 目录】
   这是你的工作区，所有需求文档都放这里。
   - spec/requirements/ - 需求阶段的文档
   - spec/design/ - 设计阶段的文档
   - spec/verification/ - 验证阶段的文档

   【_sys/ 目录】
   这是系统基础设施，AI 用来指导你的"说明书"。
   你不需要改它，只需要知道它在帮你。

   【User Story (US)】
   用户故事，用一句话描述"谁要做什么，为了什么"。
   格式：As a [角色] I want to [功能] So that [价值]

   【Acceptance Criteria (AC)】
   验收条件，怎么判断这个功能做对了。
   格式：Given [前提] When [操作] Then [结果]

   【L1/L2/L3】
   质量等级：
   - L1-STREAMLINED：快速模式，4-6个检查点
   - L2-BALANCED：标准模式，6-10个检查点
   - L3-RIGOROUS：严格模式，10-15个检查点
   ```

3. **提供相关文档链接**:
   ```
   想了解更多？
   → 查看 _sys/spec_stage_crafting/CRAFT_L*_REQUIREMENTS.md
   → 或者用 ///帮助 看看有什么工具可以用
   ```

### STUCK 类型处理（诊断+建议）

**触发词**: "出错"、"报错"、"失败"、"不通过"、"问题"、"bug"

**处理策略**:

1. **诊断问题**:
   - 读取最近的错误信息
   - 识别错误类型（格式错误、缺失内容、验证失败等）

2. **给出具体解决方案**:
   ```
   【格式错误】
   问题：US 格式不符合 As-Want-So 结构
   解决：
   1. 检查是否有 "As a"、"I want to"、"So that" 三部分
   2. 参考模板：_sys/spec_stage_craft/STAGE_1_REQUIREMENTS_CRAFT_L*.md
   3. 或者用 ///user-story-format 工具重新生成

   【缺失内容】
   问题：US 没有验收条件（AC）
   解决：
   1. 为每个 US 添加 AC 章节
   2. 用 ///acceptance-criteria-check 工具生成

   【验证失败】
   问题：CONSTRAINT 检查不通过
   解决：
   1. 查看具体失败项
   2. 根据 CONSTRAINT 文件的要求修改
   3. 用对应的 SKILL 重新检查
   ```

3. **提供预防建议**:
   ```
   避免类似问题：
   → 写完后用 ///user-story-readability-check 检查
   → 参考 _sys/ 目录下的 CRAFT 和 CONSTRAINT 文件
   → 有疑问随时问"这是什么"或"怎么做"
   ```

---

## REQUIREMENTS 阶段术语表

| 术语 | 人话解释 | 详细说明 |
|------|---------|---------|
| **spec/** | 你的工作区 | 所有需求文档都放这里，这是你的"作业本" |
| **_sys/** | 系统说明书 | AI 用来指导你的"教科书"，你不需要改它 |
| **User Story (US)** | 用户故事 | 一句话描述"谁要做什么，为了什么" |
| **Acceptance Criteria (AC)** | 验收条件 | 怎么判断功能做对了 |
| **NFR** | 非功能性需求 | 性能、安全、易用性等要求 |
| **L1/L2/L3** | 质量等级 | L1快速、L2标准、L3严格 |
| **CRAFT** | 创建指导 | 教你怎么写文档 |
| **CONSTRAINT** | 质量标准 | 检查文档是否合格 |
| **SKILL** | 工具 | 帮你完成具体任务的助手 |

---

## REQUIREMENTS 阶段下一步逻辑表

| 当前状态 | 下一步建议 | 推荐 SKILL |
|---------|-----------|-----------|
| 刚开始，什么都没有 | 创建第一个 User Story | ///interview-notes-to-user-stories |
| 有需求访谈记录 | 把访谈转成 US | ///interview-notes-to-user-stories |
| 有 US，但没有 AC | 添加验收条件 | ///acceptance-criteria-check |
| US 和 AC 都有了 | 检查质量 | ///user-story-readability-check |
| US 太精炼，缺乏场景感 | 丰富场景描述 | ///user-story-enrich-context |
| 需要考虑非功能性需求 | 添加 NFR | ///nfr-to-user-impact |
| 都完成了，准备下一阶段 | 最后检查一遍 | ///帮助（查看所有工具） |

---

## REQUIREMENTS 阶段常见错误表

| 错误类型 | 症状 | 解决方法 |
|---------|------|---------|
| **格式错误** | US 不符合 As-Want-So 结构 | 参考 CRAFT 文件，或用 ///user-story-format |
| **缺失 AC** | US 没有验收条件 | 用 ///acceptance-criteria-check 生成 |
| **AC 不可测试** | AC 太模糊，无法验证 | 用 Given-When-Then 格式重写 |
| **术语混乱** | 技术术语和业务术语混用 | 统一使用业务语言，技术细节留到 DESIGN |
| **缺乏场景感** | US 太抽象，看不懂 | 用 ///user-story-enrich-context 添加场景描述 |
| **遗漏 NFR** | 只考虑了功能，没考虑性能等 | 用 ///nfr-to-user-impact 补充 |

---

## 关联 SKILL

### 前置 SKILL
- 无（这是第一阶段）

### 同阶段 SKILL
- **interview-notes-to-user-stories**: 把需求访谈转成 User Story
- **acceptance-criteria-check**: 生成或验证验收条件
- **user-story-readability-check**: 检查 US 可读性
- **user-story-enrich-context**: 丰富 US 场景描述
- **nfr-to-user-impact**: 添加非功能性需求

### 后续 SKILL
- **confusion-helper-design**: DESIGN 阶段解惑助手

---

## 使用说明

### 📥 AI会读取什么
- 用户的困惑输入（自然语言）
- `spec/requirements/` 目录下的文件（判断进度）
- `_sys/` 目录下的 CRAFT 和 CONSTRAINT 文件（提供标准）

### 📤 AI会产生什么
- 人话回复（根据困惑类型）
- 下一步操作建议
- 相关 SKILL 推荐
- 术语解释（如需要）
- 错误诊断和解决方案（如遇到问题）

### 🎯 如何使用

**自动触发**（推荐）:
当你说出困惑类的话时，AI 会自动调用这个助手：
- "我现在该干啥？"
- "这个写得对不对？"
- "US 是什么意思？"
- "为什么报错了？"

**手动调用**:
```
///confusion-helper-requirements
```

### ❓ 常见问题

**Q: 这个助手和 ///帮助 有什么区别？**
A: `///帮助` 列出所有可用的 SKILL；这个助手根据你的具体困惑给出针对性建议。

**Q: 我可以直接问问题吗？**
A: 可以！直接说"我不知道下一步该做什么"，AI 会自动调用这个助手。

**Q: 如果助手给的建议不适合我怎么办？**
A: 告诉 AI 你的具体情况，它会调整建议。或者用 `///帮助` 查看所有工具自己选择。

---

*confusion-helper-requirements 为 REQUIREMENTS 阶段提供智能解惑支持*
