---
name: confusion-helper-execspec-compile
description: 在 ExecSpec 编译过程中卡住或不确定时使用，提供人话解释和下一步。
type: built-in-helper
---

# EXECSPEC_COMPILE 阶段解惑助手

> **Scope**: EXECSPEC_COMPILE
>
> **版本**: 1.0.0 | **创建日期**: 2026-01-20

---

## 概述

在 EXECSPEC_COMPILE 阶段，用户需要将 spec/ 中的文档编译成可执行的 ExecSpec（执行规格）。本 SKILL 帮助解决编译过程中的困惑：不知道如何拆分任务、不确定计划是否合理、不理解 ExecSpec 术语、或者编译检查失败。

**核心价值**：
- 自动识别困惑类型（LOST/UNSURE/CONFUSED/STUCK）
- 提供 ExecSpec 编译的人话指导
- 给出任务拆分和计划设计建议
- 关联 TDD 和敏捷最佳实践

**适合人群**：所有在 EXECSPEC_COMPILE 阶段遇到困惑的用户

---

## 困惑处理逻辑

### LOST 类型处理（定位型回复）

**触发词**: "该干啥"、"下一步"、"现在做什么"、"不知道"、"迷茫"、"卡住"

**处理策略**:

1. **感知当前进度**:
   - 检查 `_exec_specs/` 目录下的文件
   - 识别已完成的工作（MasterPlan、SubPlan、Dashboard等）

2. **给出下一步建议**:
   ```
   根据当前进度，建议你：

   【如果还没有 MasterPlan】
   → 先创建主计划（MasterPlan）
   → 从 spec/ 中提取所有需要实现的功能
   → 按优先级和依赖关系排序

   【如果有 MasterPlan 但没有 SubPlan】
   → 为每个功能创建子计划（SubPlan）
   → 拆分成可执行的小任务（Round）
   → 每个 Round 应该是 1-2 小时的工作量

   【如果有 SubPlan 但没有 Dashboard】
   → 创建进度仪表盘（Dashboard）
   → 列出所有 Round 和它们的状态
   → 方便跟踪执行进度

   【如果都完成了】
   → 生成约束文件：///execspec-constraints-generator
   → 准备进入 EXECSPEC_FULFILL 阶段
   ```

3. **提供进度检查清单**:
   ```markdown
   ## EXECSPEC_COMPILE 阶段检查清单
   - [ ] 创建了 MasterPlan（主计划）
   - [ ] 为每个功能创建了 SubPlan（子计划）
   - [ ] 拆分了可执行的 Round（轮次）
   - [ ] 创建了 Dashboard（进度仪表盘）
   - [ ] 每个 Round 都有明确的输入、输出、验证点
   - [ ] Round 之间的依赖关系清晰
   ```

### UNSURE 类型处理（调用质量检查 SKILL）

**触发词**: "对不对"、"够不够"、"行不行"、"可以吗"、"写得怎么样"

**处理策略**:

1. **识别检查对象**:
   - 从用户输入中提取关键词（MasterPlan、SubPlan、Round等）
   - 定位到具体文件

2. **调用对应的质量检查 SKILL**:
   ```
   我来帮你检查一下！

   【生成约束文件】
   → 调用 ///execspec-constraints-generator
   → 生成 ExecSpecMasterConstraints 文件，定义命名规范、质量门禁等

   【检查任务拆分】
   → 检查 Round 粒度是否合适（1-2小时）
   → 检查依赖关系是否清晰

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
   - 从用户输入中提取术语（ExecSpec、MasterPlan、SubPlan、Round、Dashboard等）

2. **提供人话解释**:
   ```
   【ExecSpec（执行规格）】
   把 spec/ 中的文档转化成可执行的计划。
   就像把"建房子"的设计图转化成"第一天做什么、第二天做什么"的施工计划。

   【MasterPlan（主计划）】
   整个项目的总体计划，列出所有要做的功能。
   例如："1. 用户登录，2. 数据展示，3. 报表导出"

   【SubPlan（子计划）】
   每个功能的详细计划，拆分成小任务。
   例如："用户登录"拆分成"1. 前端表单，2. 后端验证，3. Token 生成"

   【Round（轮次）】
   一个可执行的小任务，1-2 小时完成。
   例如："Round 1: 创建登录表单 HTML + CSS"

   【Dashboard（仪表盘）】
   进度跟踪表，列出所有 Round 和它们的状态。
   例如："Round 1: ✅ 完成，Round 2: 🔄 进行中，Round 3: ⏸️ 待开始"

   【TDD（测试驱动开发）】
   先写测试再写代码的方法。
   在 ExecSpec 中，每个 Round 都要明确测试方法。
   ```

3. **提供相关文档链接**:
   ```
   想了解更多？
   → 查看 _sys/agentic_coding/ 目录下的 ExecSpec 相关文档
   → 或者用 ///帮助 看看有什么工具可以用
   ```

### STUCK 类型处理（诊断+建议）

**触发词**: "出错"、"报错"、"失败"、"不通过"、"问题"、"bug"

**处理策略**:

1. **诊断问题**:
   - 读取最近的错误信息
   - 识别错误类型（缺失计划、任务粒度不当、依赖混乱等）

2. **给出具体解决方案**:
   ```
   【缺失 MasterPlan】
   问题：没有创建主计划
   解决：
   1. 读取 spec/requirements/ 中的所有 US
   2. 读取 spec/design/ 中的架构和接口
   3. 列出所有要实现的功能
   4. 按优先级排序

   【任务粒度过大】
   问题：Round 太大，无法在 1-2 小时完成
   解决：
   1. 识别 Round 中的子任务
   2. 拆分成更小的 Round
   3. 确保每个 Round 有明确的输入、输出、验证点

   【任务粒度过小】
   问题：Round 太小，过于琐碎
   解决：
   1. 合并相关的小任务
   2. 确保每个 Round 有独立的价值
   3. 避免过度拆分

   【依赖关系混乱】
   问题：Round 之间的依赖不清晰
   解决：
   1. 画出依赖关系图
   2. 识别循环依赖
   3. 重新排序，确保依赖单向流动

   【缺少验证点】
   问题：Round 没有明确的验证方法
   解决：
   1. 为每个 Round 添加验证点
   2. 明确如何判断 Round 完成
   3. 关联 spec/verification/ 中的测试用例
   ```

3. **提供预防建议**:
   ```
   避免类似问题：
   → 先创建 MasterPlan，再拆分 SubPlan
   → 每个 Round 控制在 1-2 小时
   → 用 ///execspec-constraints-generator 生成约束文件
   → 有疑问随时问"这是什么"或"怎么做"
   ```

---

## EXECSPEC_COMPILE 阶段术语表

| 术语 | 人话解释 | 详细说明 |
|------|---------|---------|
| **ExecSpec** | 执行规格 | 把设计文档转化成可执行的计划 |
| **MasterPlan** | 主计划 | 整个项目的总体计划，列出所有功能 |
| **SubPlan** | 子计划 | 每个功能的详细计划，拆分成小任务 |
| **Round** | 轮次 | 一个可执行的小任务，1-2 小时完成 |
| **Dashboard** | 仪表盘 | 进度跟踪表，列出所有 Round 和状态 |
| **TDD** | 测试驱动开发 | 先写测试再写代码 |
| **依赖关系** | 任务顺序 | 哪些任务必须先完成，哪些可以并行 |
| **验证点** | 完成标准 | 如何判断任务完成 |

---

## EXECSPEC_COMPILE 阶段下一步逻辑表

| 当前状态 | 下一步建议 | 推荐 SKILL |
|---------|-----------|-----------|
| 刚开始，什么都没有 | 创建 MasterPlan | 手动创建，参考 CRAFT |
| 有 MasterPlan，但没有 SubPlan | 拆分 SubPlan | 手动拆分，参考 CRAFT |
| 有 SubPlan，但没有 Round | 拆分 Round | 手动拆分，参考 CRAFT |
| 有 Round，但没有 Dashboard | 创建 Dashboard | 手动创建，参考 CRAFT |
| 都有了，不确定质量 | 生成约束文件 | ///execspec-constraints-generator |
| 都完成了，准备下一阶段 | 最后检查一遍 | ///帮助（查看所有工具） |

---

## EXECSPEC_COMPILE 阶段常见错误表

| 错误类型 | 症状 | 解决方法 |
|---------|------|---------|
| **缺失 MasterPlan** | 没有总体计划 | 从 spec/ 中提取所有功能，创建主计划 |
| **任务粒度不当** | Round 太大或太小 | 调整粒度，确保 1-2 小时完成 |
| **依赖关系混乱** | Round 顺序不合理 | 画出依赖图，重新排序 |
| **缺少验证点** | 不知道如何判断完成 | 为每个 Round 添加验证点 |
| **缺少 Dashboard** | 无法跟踪进度 | 创建进度仪表盘 |
| **与 spec/ 不一致** | ExecSpec 和设计文档不匹配 | 重新对照 spec/，确保一致 |

---

## 关联 SKILL

### 前置 SKILL
- **confusion-helper-verification**: VERIFICATION 阶段解惑助手

### 同阶段 SKILL
- **execspec-constraints-generator**: 生成 ExecSpecMasterConstraints 约束文件

### 后续 SKILL
- **confusion-helper-execspec-fulfill**: EXECSPEC_FULFILL 阶段解惑助手

---

## 使用说明

### 📥 AI会读取什么
- 用户的困惑输入（自然语言）
- `_exec_specs/` 目录下的文件（判断进度）
- `spec/` 目录下的所有文档（提取功能和需求）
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
- "这个任务拆分对不对？"
- "Round 是什么意思？"
- "为什么检查不通过？"

**手动调用**:
```
///confusion-helper-execspec-compile
```

### ❓ 常见问题

**Q: 我不知道怎么拆分任务怎么办？**
A: 先创建 MasterPlan 列出所有功能，然后为每个功能创建 SubPlan，最后拆分成 1-2 小时的 Round。

**Q: Round 应该多大？**
A: 1-2 小时完成的任务。太大了难以执行，太小了过于琐碎。

**Q: 这个阶段要写代码吗？**
A: 不要！EXECSPEC_COMPILE 阶段只做计划，不写代码。代码在 EXECSPEC_FULFILL 阶段写。

---

*confusion-helper-execspec-compile 为 EXECSPEC_COMPILE 阶段提供智能解惑支持*
