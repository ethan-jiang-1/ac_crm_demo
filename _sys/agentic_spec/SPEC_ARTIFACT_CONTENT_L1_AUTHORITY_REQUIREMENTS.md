# SPEC Artifact 内容规范 L1-REQUIREMENTS 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L1-STREAMLINED REQUIREMENTS阶段内容深度要求 - 快速原型，够用即可
> 🎯 **职责边界**: CORE定义"是什么"，L1定义"L1级别怎么写"（简化规则）
> 🔗 **相关文档**: L1_AUTHORITY_DESIGN.md（DESIGN阶段）、L1_AUTHORITY_VERIFICATION.md（VERIFICATION阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"

---

## 1. L1-REQUIREMENTS 内容深度策略

### 1.1 核心原则

**快速够用**:
- 用简短小段说明（几句话以内），避免长篇，但信息够让用户反馈
- 核心路径优先，非核心可省略
- MVP导向，追求可用不追求完美

**REQUIREMENTS阶段简化规则**:
- 核心US + 基本AC，NFR可选
- 100%业务语言表达
- 快速反馈导向

---

## 2. REQUIREMENTS Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.1
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 REQUIREMENTS Artifacts 内容规范

> 🔗 **语义职责**: 见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.1
>
> 💡 **本节职责**: L1级别的US/AC/NFR内容深度要求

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
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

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

**Front Matter要求**:
```yaml
---
id: US-{SN}-NNN
sn: {SN}
source_us: US-{PARENT_SN}-NNN  # 可选，如果派生自其他US
---
```

#### 2.1.2 AC (Acceptance Criteria) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **Given（前提）**: 初始状态 - 简化描述
- **When（操作）**: 用户动作 - 清晰动词
- **Then（结果）**: 期望结果 - 可观察

**质量标准**:
- ✅ 可测试性: 每个Then都能验证
- ✅ 具体性: 避免模糊表达
- ✅ 覆盖性: 至少包含1个正常场景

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
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **约束类型**: L1 默认聚焦 `USA`（可用性/易用性/交互体验）；如用户明确关心“快/不卡顿”，再补 `PERF`（用户感知性能）
- **约束标准**: 用业务语言描述期望
- **业务理由**: 为什么需要这个约束（简短）

**质量标准**:
- ✅ 业务导向: 用户能理解的语言
- ✅ 分类清晰: 明确约束类型

**Front Matter要求**:
```yaml
---
id: NFR-{约束类型}-NNN
sn: {约束类型}  # 如USA, PERF
---
```



## 3. L1-REQUIREMENTS 典型示例

### 3.1 US示例（良好）

```markdown
---
id: US-STUDY-001
sn: STUDY
---

## 创建学习计划

**业务背景**:
用户学习新技能时缺乏规划，需要帮助明确目标。

**As a** 个人学习者
**I want** 创建学习计划并设置目标
**So that** 系统化规划学习路径

**初步验收要点**:
- 能输入计划名称和描述
- 能设置时间范围
- 创建成功后可见

**规模**: S | **依赖**: 无
```

---

## 4. L1-REQUIREMENTS 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| US | Front Matter + As-Want-So + 业务语言 | 3/3通过 |
| AC | Front Matter + Given-When-Then + source_us | 3/3通过 |
| NFR | Front Matter + 约束类型 + 业务语言 | 3/3通过 |

---

## 5. L1-REQUIREMENTS 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| US技术化 | "使用JWT token认证" | "使用账号密码登录" |
| AC结果模糊 | "系统正常工作" | "显示成功消息并跳转" |
| NFR过于技术 | "使用Redis缓存" | "系统响应快速" |
