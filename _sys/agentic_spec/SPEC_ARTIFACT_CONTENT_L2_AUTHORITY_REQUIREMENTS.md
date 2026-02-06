# SPEC Artifact 内容规范 L2-REQUIREMENTS 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L2-BALANCED REQUIREMENTS阶段内容深度要求 - 标准协作，平衡质量与效率
> 🎯 **职责边界**: CORE定义"是什么"，L2定义"L2级别怎么写"（标准化规则）
> 🔗 **相关文档**: L2_AUTHORITY_DESIGN.md（DESIGN阶段）、L2_AUTHORITY_VERIFICATION.md（VERIFICATION阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"

---

## 1. L2-REQUIREMENTS 内容深度策略

### 1.1 核心原则

**标准化协作**:
- 完整业务上下文，支持团队讨论
- 标准化模板，便于协作理解
- 平衡详细度与效率

**L2-BALANCED REQUIREMENTS 内容要求**:
- **US**: 包含业务背景、业务规则、依赖关系
- **AC**: 覆盖正常场景和异常场景（3-5个）
- **NFR**: 约束可衡量，验证方法明确

---

## 2. REQUIREMENTS Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.1
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 REQUIREMENTS Artifacts 内容规范

> 🔗 **语义职责**: 见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.1
>
> 💡 **本节职责**: L2级别的US/AC/NFR内容深度要求

> 📌 **追溯链字段说明**:
> - **追溯主链**: 通过`source_*`字段建立的纵向派生链路
>   - 验收线: `US → AC` (验收标准从需求派生)
>   - 价值主线: `US → VS → GOAL/SC` (设计→实现的价值流)
> - **引用关系**: 通过`related_*`字段建立的横向关联网络
>
> **详细定义**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.4

#### 2.1.1 US (User Story) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **Role（角色）**: As a {具体角色} - 必须明确用户类型
- **Action（动作）**: I want to {具体功能} - 业务语言表达
- **Value（价值）**: So that {业务价值} - 简短说明（2-4句）
- **Business Context（业务背景）**: 简短说明为什么需要（2-3句）

**质量标准**:
- ✅ 业务语言: 100%业务表达，技术术语密度=0%
- ✅ 可验证性: 能通过AC验证
- ✅ 独立性: 尽量减少对其他US的依赖
- ✅ 原子性: 一个US只对应一个可验收成果；允许必要步骤但不得形成第二成果；多角色/多价值/多验收边界需拆分为多个US

**L2增强要求**:
- **related_ac字段**: 必须明确关联的AC列表
- **业务背景**: 更详细的上下文说明（4-6句）
- **依赖关系**: 明确标注对其他US的依赖

**Front Matter要求**:
```yaml
---
id: US-{SN}-NNN
sn: {SN}
source_us: US-{PARENT_SN}-NNN  # 可选
related_ac:  # L2新增：必填
  - AC-{SN}-001
  - AC-{SN}-002
---
```

#### 2.1.2 AC (Acceptance Criteria) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **Given（前提）**: 初始状态 - 简化描述
- **When（操作）**: 用户动作 - 清晰动词
- **Then（结果）**: 期望结果 - 可观察

**质量标准**:
- ✅ 可测试性: 每个Then都能验证
- ✅ 具体性: 避免模糊表达
- ✅ 覆盖性: 至少包含1个正常场景

**L2增强要求**:
- **覆盖性**: 必须包含正常场景 + 至少1个异常场景
- **详细度**: 每个场景更详细的步骤说明

**Front Matter要求**:
```yaml
---
id: AC-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填
---
```

#### 2.1.3 NFR (Non-Functional Requirements) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **约束类型**: 性能/安全/可用性（选一个主要的）
- **约束标准**: 用业务语言描述期望
- **业务理由**: 为什么需要这个约束（简短）

**质量标准**:
- ✅ 业务导向: 用户能理解的语言
- ✅ 分类清晰: 明确约束类型

**L2增强要求**:
- **可衡量性**: 尽量给出明确指标（如"响应时间<2s"）
- **多维度**: 可包含多个约束类型
  - 推荐覆盖：`USA`（交互体验）+ `PERF`（性能）+ `REL`（可靠性）+ `SEC`（安全），按项目特征触发加严；合规类通常在 L3 强制

**Front Matter要求**:
```yaml
---
id: NFR-{约束类型}-NNN
sn: {约束类型}  # 如USA, PERF, REL, SEC
---
```



## 3. L2-REQUIREMENTS 典型示例

### 3.1 US示例

```markdown
---
id: US-STUDY-001
sn: STUDY
---

### 故事描述
**业务背景**: 用户学习新技能时缺乏规划，导致零散目标模糊。需要结构化工具帮助明确目标和时间安排。

**As a** 个人学习者 **I want** 创建学习计划并设置目标和时间 **So that** 系统化规划学习路径

### 验收标准
- AC-STUDY-001/002/003/004

### 业务规则
- 计划名称必填≤50字符
- 开始日期≥今天，结束日期>开始日期
- 至少1个学习目标

### 依赖关系
- 依赖: US-AUTH-001 | 优先级: 高
```

---

## 4. L2-REQUIREMENTS 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| US | 业务背景 + AC≥3 + 业务规则 + 依赖 | 4/4通过 |
| AC | 正常场景 + 异常场景≥1 + source_us | 3/3通过 |
| NFR | 约束可衡量 + 验证方法 | 2/2通过 |

---

## 5. L2-REQUIREMENTS 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| US缺业务规则 | 只有As-I want-So that | 必须包含业务规则和依赖关系 |
| AC异常场景缺失 | 只有正常场景 | 必须包含至少1个异常场景 |
| NFR约束模糊 | "性能要好" | "响应时间<200ms，并发≥100" |
