# SPEC Artifact 内容规范 L1-DESIGN 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L1-STREAMLINED DESIGN阶段内容深度要求 - 快速原型，够用即可
> 🎯 **职责边界**: CORE定义"是什么"，L1定义"L1级别怎么写"（简化规则）
> 🔗 **相关文档**: L1_AUTHORITY_REQUIREMENTS.md（REQUIREMENTS阶段）、L1_AUTHORITY_VERIFICATION.md（VERIFICATION阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"

---

## 1. L1-DESIGN 内容深度策略

### 1.1 核心原则

**快速够用**:
- 用简短小段说明（几句话以内），避免长篇，但信息够让用户反馈
- 核心路径优先，非核心可省略
- MVP导向，追求可用不追求完美

**DESIGN阶段简化规则**:
- 简化VS（每维度极短段落，约2-3句）+ 基础SD/DM
- **UID条件化必需**（界面设计：VS-D1触发"视觉UI界面"时必须创建；无UI跳过）
- 系统架构概览与关键设计取舍归入 SD（System Design），不引入额外 artifact 类型
- 技术概念≤20%

---

## 2. DESIGN Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.2
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 DESIGN Artifacts 内容规范

> 🔗 **语义职责**: 见 `SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md` Section 2.2

> 📌 **追溯链字段说明**:
> - **追溯主链**: 通过`source_*`字段建立的纵向派生链路
>   - 验收线: `US → AC` (验收标准从需求派生)
>   - 价值主线: `US → VS → GOAL/SC` (设计→实现的价值流)
> - **引用关系**: 通过`related_*`字段建立的横向关联网络
>
> **详细定义**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.4
>
> 📌 **阶段追溯口径（关键；避免口径混乱）**:
> - **DESIGN 阶段**: 仅使用 `source_us/related_us` 锚定需求（VS/SD/DM/UID/CONTRACT 等均如此）；**不允许使用 `source_vs`**
> - **VERIFICATION 阶段**: GOAL/SC 默认以 `primary_us/source_us` 追溯 US；`source_vs` 仅可选横向校验（若存在则必须指向有效 VS）

#### 2.1.1 VS (Vertical Slice) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 💡 **UI/交互承载策略**:
> - **VS-D1必须**: 包含业务交互流程概述（所有项目）
> - **UID条件化必需**: VS-D1触发"视觉UI界面"→必须创建 `ui_design*.md`；无UI跳过
> - **判断逻辑**: 优先显式声明 `Visual UI: yes/no`；未声明时由 LLM 语义判断，必要时 HITL

**value_path 四维度** (L1-STREAMLINED):

**D1 - 前端交互** (简化版):
- UI组件: 用户看到什么界面
- 用户操作: 点击/输入什么
- 交互反馈: 界面如何响应

**D2 - 数据流转**:
- Request: 发送什么数据
- Response: 返回什么数据
- 状态管理: 本地状态变化

**D3 - 后端处理**:
- 业务逻辑: 核心处理流程（简述）
- 数据操作: 读/写哪些数据

**D4 - 结果反馈**:
- 成功路径: 正常情况下的反馈
- 失败路径: 错误时的处理

**质量标准**:
- ✅ 四维度完整: D1-D4都要有
- ✅ 端到端: 从用户操作到结果反馈完整路径
- ✅ 业务语言: 70%+业务表达

**VS 粒度策略（L1）**:
- **默认映射**: `1 US → 1 VS`（最稳妥）
- **允许合并**: 仅当多个 US 共享同一可交付结果（D4一致）且入口形态一致时，可合并为 `1 VS 覆盖 2-3 个 US`
- **追溯要求**: VS 用 `source_us` 指向主 US；其余 US 必须列入 `related_us`（并在正文一句话说明覆盖范围）
- **SN 不跨域**: `VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN
- **下游影响（弱相关，不作为默认拆分依据）**: VS 粒度/数量可能影响下游组织复杂度；VERIFICATION 的 slice_dir 与 VS 切片一一对应，GOAL/SC 不做额外拆分/合并；`source_vs` 仅可选横向校验。

**强制章节 - VS-as-index** (追溯入口 + 设计评审可读性):
- **章节名**: `### 设计输入索引（Design Inputs Index）`
- **位置**: value_path四维度之后，独立章节
- **产出时机**: VS 通常在 DESIGN 阶段最后产出（生产次序由 CRAFT 规定），用于汇总已产出的设计输入并形成评审入口
- **内容**: 列出本切片的DESIGN输入artifacts（SD/DM/UID/CONTRACT）
  - 格式: `- <artifact-type>: <id/link> - <用途说明>`
  - 示例: `- SD: SD-AUTH-001 - 登录交互序列图`
  - UID若跳过: `- UID: N/A (file skipped) - 无视觉UI（纯API项目）`
- **用途**: VS 作为 DESIGN 阶段评审入口与下游消费锚点，必须能在本章一键定位到SD/DM/(UID)/CONTRACT

#### 2.1.2 UID (UI Design) 内容规范 - L1简化版

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 💡 **使用场景**: 需求/设计讨论触发"视觉UI界面"时创建（UID条件化必需）。CLI/API/Backend项目跳过。

> 🔍 **判断逻辑**:
> - 优先读取显式声明 `Visual UI: yes/no`
> - 未声明时由 LLM 对需求/设计讨论语义进行判断，必要时 HITL
> - 混合项目: 按切片独立判断；最终在对应 VS 中写清 `Visual UI` 结论

**核心元素** (L1-STREAMLINED):
1. **界面结构**: 页面布局说明（可用简图或文字描述）
   - 示例: "登录页面：顶部Logo，中部表单（用户名+密码），底部登录按钮"
2. **关键组件**: 主要UI组件清单
   - 示例: "文本输入框×2、主按钮×1、链接×1（忘记密码）"
3. **交互要点**: 核心交互流程
   - 示例: "点击登录→验证中显示loading→成功跳转/失败提示"

**质量标准**:
- ✅ Front Matter完整（id/sn/source_us）
- ✅ 需求锚定明确（source_us指向有效US）
- ✅ 简洁够用（L1不追求完美，快速可用）

**职责边界**:
- **VS-D1**: "用户输入账号密码→点击登录→成功跳转主页"（业务流程）
- **UID**: "输入框宽度300px，按钮高度40px，主色#1890FF"（视觉细节）

**L1示例**:
```yaml
---
id: UID-AUTH-001
sn: AUTH
source_us: US-AUTH-001
---

## 登录界面设计

### 界面结构
- 垂直居中布局
- 顶部: Logo + 标题"用户登录"
- 中部: 表单区域（用户名输入框 + 密码输入框）
- 底部: 登录按钮 + "忘记密码"链接

### 关键组件
- 文本输入框 ×2（用户名/密码）
- 主按钮 ×1（登录）
- 链接 ×1（忘记密码）

### 交互要点
- 点击登录 → 显示loading状态
- 成功 → 跳转主页
- 失败 → 显示错误提示（红色文本）
```

#### 2.1.3 SD (System Design) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **参与者**: 哪些组件/系统参与
- **交互序列**: 按时间顺序的关键步骤（3-5步）
- **关键决策**: 为什么这样设计

#### 2.1.4 DM (Data Model) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L1-STREAMLINED):
- **实体**: 核心数据对象（2-3个）
- **关键字段**: 每个实体的主要属性
- **关系**: 实体间的关系

#### 2.1.5 CONTRACT (Interface Contract) 内容规范 - L1简化版

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L1级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**语义职责**: 定义模块间或系统间的接口协议，支持接口边界定义

**核心元素** (L1-STREAMLINED):
1. **接口基本信息**: 接口名称、路径、方法
   - 示例: "POST /api/auth/login - 用户登录接口"
2. **请求格式**: 必需字段和类型
   - 示例: "username (string), password (string)"
3. **响应格式**: 成功和失败响应
   - 示例: "成功: {token, userId}, 失败: {error, message}"

**表达形式**:
- ✅ 允许：列表/表格 + JSON/YAML 示例（或 OpenAPI/GraphQL/事件契约的片段）
- 🚫 禁止：任何编程语言的接口定义/函数签名/实现代码（如 TypeScript/Java）

**质量标准**:
- ✅ Front Matter完整（id/sn/source_us）
- ✅ 接口定义清晰（路径+方法+基本Schema）
- ✅ 简洁够用（L1不追求完美，快速可用）

**职责边界**:
- **CONTRACT**: 定义接口协议（请求/响应Schema）
- **VS-D2**: 描述数据流转业务逻辑（为什么这样设计）
- **SD**: 展示组件间交互时序（何时调用接口）

**L1示例**:
```yaml
---
id: CONTRACT-AUTH-001
sn: AUTH
source_us: US-AUTH-001
---

## 登录接口契约

**接口**: POST /api/auth/login

**请求**:
- username: string (必需)
- password: string (必需)

**响应**:
- 成功 (200): {token: string, userId: string}
- 失败 (401): {error: "INVALID_CREDENTIALS", message: string}
```

**无接口边界时的N/A处理**:
```yaml
---
id: CONTRACT-{SN}-001
sn: {SN}
---

## 接口契约

N/A - 本模块为纯前端组件，无后端接口边界
```


---

## 3. L1-DESIGN 典型示例

### 3.1 VS示例（良好）

```markdown
---
id: VS-AUTH-001
sn: AUTH
source_us: US-AUTH-001
---

## 用户登录路径

### value_path

**前端交互**: 用户在登录页输入账号密码，点击登录
**数据流转**: 表单数据提交到系统验证
**后端处理**: 系统验证凭证并生成登录状态
**结果反馈**: 登录成功跳转主页，显示欢迎消息
```

---

## 4. L1-DESIGN 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| VS | Front Matter + value_path四维 + 闭环 | 3/3通过 |
| UID | Front Matter + 界面结构 + 组件清单 (条件化必需) | 3/3通过 |
| SD | Front Matter + 参与者 + 时序 | 3/3通过 |
| DM | Front Matter + 实体≥2 + 字段清晰 | 3/3通过 |
| CONTRACT | Front Matter + 接口路径 + Schema基本 | 3/3通过 |

---

## 5. L1-DESIGN 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| VS四维不全 | 只有D1和D3 | D1-D4必须全覆盖 |
| VS过度技术化 | "React组件调用API" | "用户点击按钮提交数据" |
| SD过于复杂 | 10个组件20个步骤 | 2-4个组件3-5步 |
