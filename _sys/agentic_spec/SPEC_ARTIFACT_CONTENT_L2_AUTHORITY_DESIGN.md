# SPEC Artifact 内容规范 L2-DESIGN 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L2-BALANCED DESIGN阶段内容深度要求 - 标准协作，平衡质量与效率
> 🎯 **职责边界**: CORE定义"是什么"，L2定义"L2级别怎么写"（标准化规则）
> 🔗 **相关文档**: L2_AUTHORITY_REQUIREMENTS.md（REQUIREMENTS阶段）、L2_AUTHORITY_VERIFICATION.md（VERIFICATION阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"

---

## 1. L2-DESIGN 内容深度策略

### 1.1 核心原则

**标准化协作**:
- 完整业务上下文，支持团队讨论
- 标准化模板，便于协作理解
- 平衡详细度与效率

**L2-BALANCED DESIGN 内容要求**:
- **VS**: value_path四维度详细设计（每维3-5点）
- **UID**: 界面设计与交互规范（条件化必需，L2深度）
- **SD**: 包含正常流程和异常处理的序列图
- **DM**: 数据模型含实体关系、索引建议
- **SD**: 系统设计（含架构概览与关键取舍）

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

#### 2.1.1 VS (Vertical Slice) 内容规范 - L2增强

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 💡 **UI/交互设计策略**:
> - **VS-D1必须**: 包含完整业务交互流程（覆盖成功/失败/加载/空态、错误处理、输入验证）
> - **UID条件化必需**: VS-D1触发"视觉UI界面"→必须创建UID（L2深度）
> - **判断逻辑**: 优先显式声明 `Visual UI: yes/no`；未声明时由 LLM 语义判断，必要时 HITL

**value_path 四维度** (L2-BALANCED):

**D1 - 前端交互** (详细版):
- UI组件: 具体组件名称和职责
- 用户操作: 完整操作流程（包含输入验证）
- 交互反馈: 即时反馈 + 加载状态 + 错误提示

**D2 - 数据流转**:
- Request: 详细请求格式（字段+类型）
- Response: 详细响应格式（字段+类型）
- 状态管理: 本地状态变化 + 持久化策略

**D3 - 后端处理**:
- 业务逻辑: 详细处理步骤（含边界条件）
- 数据操作: 具体CRUD操作 + 事务处理
- 异常处理: 错误场景和降级策略

**D4 - 结果反馈**:
- 成功路径: 详细成功反馈
- 失败路径: 分类错误处理（业务错误、系统错误、网络错误）

> 🔗 **value_path验证映射完整定义**:
> - **概念定义**: `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7.2
> - **组织落点**: 固定写入 AICTXT 的 `### Verification Mapping`（列为 `Dimension | Primary Verification | Evidence`）
> - **L2示例**: 见 `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_VERIFICATION.md` 中 AICTXT 的 `### Verification Mapping`

**L2增强要求**:
- **value_path 验证映射**:
  - D1 → E2E测试（用户交互验证）
  - D2 → 接口测试（数据契约验证）
  - D3 → 单元测试（业务逻辑验证）
  - D4 → 集成测试（端到端验证）
  - 💡 **设计时考虑可测试性**: VS编写时应考虑后续 Verification Mapping（AICTXT）如何覆盖
  - 💡 **完整示例**: 见 `SPEC_ARTIFACT_CONTENT_L2_AUTHORITY_VERIFICATION.md` 中 AICTXT 的 `### Verification Mapping`
- **related_nfr**: 关联的非功能需求（性能、安全等）

**Front Matter要求**:
```yaml
---
id: VS-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填
related_nfr:  # L2新增：推荐
  - NFR-PERF-001
  - NFR-SEC-001
---
```

**质量标准**:
- ✅ 四维度详细: 每个维度3-5点
- ✅ 技术决策: 关键技术选型有理由
- ✅ 验证映射: 明确验证策略（写入 AICTXT 的 Verification Mapping）

**VS 粒度策略（L2）**:
- **默认映射**: `1 US → 1 VS`
- **允许合并（更谨慎）**: 仅当多个 US 共享同一可交付结果（D4一致）且入口形态一致时，可合并为 `1 VS 覆盖 2-3 个 US`
- **追溯要求**: VS 用 `source_us` 指向主 US；其余 US 必须列入 `related_us`，并在正文写清覆盖边界（避免遗漏）
- **SN 不跨域**: `VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN
- **下游影响（弱相关，不作为默认拆分依据）**: VS 粒度/数量可能影响下游组织复杂度；VERIFICATION 的 slice_dir 与 VS 切片一一对应，GOAL/SC 不做额外拆分/合并；`source_vs` 仅可选横向校验。

**强制章节 - VS-as-index** (追溯入口 + 设计评审可读性):
- **章节名**: `### 设计输入索引（Design Inputs Index）`
- **位置**: value_path四维度之后，独立章节
- **产出时机**: VS 通常在 DESIGN 阶段最后产出（生产次序由 CRAFT 规定），用于收敛输入文档并形成评审入口
- **内容**: 列出本切片的DESIGN输入artifacts（SD/DM/UID/CONTRACT）
  - 格式: `- <artifact-type>: <id/link> - <用途说明>（由后续GOAL/SC验证）`
  - 示例:
    - `- SD: SD-AUTH-001 - 登录交互序列图（SC验证关键场景）`
  - UID若跳过: `- UID: N/A (file skipped) - 无视觉UI（纯API项目）`
- **用途**: VS 作为 DESIGN 阶段评审入口与下游消费锚点，必须能在本章一键定位到SD/DM/(UID)/CONTRACT

---

#### 2.1.2 UID (UI Design) 内容规范 - L2标准版

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 💡 **使用场景**: 需求/设计讨论触发"视觉UI界面"→必须创建UID（L2深度），承载组件库与视觉规范。

> 🔍 **判断逻辑**:
> - 优先读取显式声明 `Visual UI: yes/no`
> - 未声明时由 LLM 对需求/设计讨论语义进行判断（后续会写入 VS 的 D1 段落与 `Visual UI` 结论）
> - 必要时触发 HITL 确认
> - 混合项目: 按切片独立判断；最终在对应 VS 中写清 `Visual UI` 结论

**核心元素** (L2-BALANCED):
1. **界面结构**: 布局方式、响应式断点、栅格系统
2. **组件规范**: UI组件库（含3种状态：normal/hover/active）
3. **交互设计**: 状态机、动效时长（如300ms淡入）
4. **视觉规范**: 配色（主色/辅色/中性色）、字体（字号/行高）、间距规范
5. **可访问性**: WCAG 2.1 AA基础（aria-label、键盘导航、对比度4.5:1）

**Front Matter要求**:
```yaml
---
id: UID-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填
related_dm: [DM-{SN}-001]  # 可选，关联数据模型
---
```

**质量标准**:
- ✅ 组件库完整（含3种状态）
- ✅ 视觉规范明确（配色/字体/间距）
- ✅ 可访问性基础（WCAG 2.1 AA）

**L2示例**: 包含组件库版本、Design Token、可访问性规范

---

#### 2.1.3 SD (System Design) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L2-BALANCED):
- **参与者**: 哪些组件/系统参与（含职责说明）
- **交互序列**: 按时间顺序的详细步骤（5-8步）
- **关键决策**: 为什么这样设计（技术选型理由）
- **异常处理**: 超时、错误场景的处理流程
- **架构概览**: 模块划分、层次结构、关键数据流（包含架构概览信息）
- **技术选型** (可选): 主要技术栈与取舍理由（前端/后端/数据库等）
- **部署视角** (可选): dev/test/prod 的职责与差异（不写敏感值；只写口径与边界）

---

#### 2.1.4 DM (Data Model) 内容规范

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L2-BALANCED):
- **实体**: 核心数据对象（3-5个）
- **关键字段**: 每个实体的主要属性（含类型）
- **关系**: 实体间的关系（1:1/1:N/N:N）
- **约束**: 唯一性、必填性、外键约束
- **索引建议**: 关键字段的索引类型和理由

---

#### 2.1.5 CONTRACT (Interface Contract) 内容规范 - L2标准版

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L2级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**语义职责**: 定义模块间或系统间的接口协议，支持契约测试和接口边界定义

**核心元素** (L2-BALANCED):
1. **接口定义**: 完整的接口规范
   - 路径、方法、接口说明
2. **请求Schema**: 完整字段定义
   - 字段名、类型、必需/可选、验证规则
3. **响应Schema**: 完整响应结构
   - 成功响应、错误码清单、错误消息
4. **错误处理**: 常见错误场景
   - 4xx客户端错误、5xx服务端错误

**表达形式**:
- ✅ 允许：列表/表格 + JSON/YAML 示例（或 OpenAPI/AsyncAPI/GraphQL 的片段）
- 🚫 禁止：任何编程语言的接口定义/函数签名/实现代码（如 TypeScript/Java）

**Front Matter要求**:
```yaml
---
id: CONTRACT-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN
---
```

**质量标准**:
- ✅ 接口定义完整（路径+方法+Schema）
- ✅ 错误处理清晰（至少3种错误场景）
- ✅ 字段类型明确（string/number/boolean/object/array）

**职责边界**:
- **CONTRACT**: 定义接口协议（完整Schema + 错误处理）
- **VS-D2**: 描述数据流转业务逻辑
- **SD**: 展示接口调用时序
- **SD**: 描述接口参与者/调用时序与架构概览（接口位置/角色属于 SD 的架构概览）

**L2示例**:
```yaml
---
id: CONTRACT-AUTH-001
sn: AUTH
source_us: US-AUTH-001
---

## 用户登录接口契约

**接口**: POST /api/auth/login

**请求Schema**:
- username: string (必需) - 用户名，3-20字符
- password: string (必需) - 密码，8-32字符，需加密传输
- rememberMe: boolean (可选) - 记住登录状态，默认false

**响应Schema**:
- 成功 (200):
  ```json
  {
    "token": "string",
    "userId": "string",
    "expiresAt": "ISO8601 datetime"
  }
  ```
- 失败 (401 Unauthorized):
  - INVALID_CREDENTIALS: 用户名或密码错误
  - ACCOUNT_LOCKED: 账号已锁定
- 失败 (400 Bad Request):
  - VALIDATION_ERROR: 输入验证失败
```

**无接口边界时的N/A处理**:
```yaml
---
id: CONTRACT-{SN}-001
sn: {SN}
---

## 接口契约

N/A - 本模块为纯前端组件，无后端接口边界

**边界说明**: 此模块仅处理UI渲染和本地状态管理，不涉及后端API调用
```


## 3. L2-DESIGN 典型示例

### 3.1 SD示例（含架构概览）

```markdown
---
id: SD-MAIN-001
sn: MAIN
source_us: US-MAIN-001
related_us: [US-MAIN-002, US-MAIN-003]
---

### 系统分层
**表现层**: Vue3组件（PlanForm, PlanList）+ Vue Router + Vuex
**业务层**: Plan Service（计划逻辑）+ Auth Service（认证）
**数据层**: SQLite + Sequelize ORM

### 技术选型
**前端**: Vue 3 - 轻量易学，团队熟悉
**后端**: Express.js - 简单快速
**数据库**: SQLite - 轻量级，适合桌面应用

### 部署架构
- 部署: Electron桌面应用
- 环境: dev(内存)/prod(文件)

### 关键决策
**SQLite vs MySQL**: 个人工具，选SQLite简化部署降低维护
```

---

## 4. L2-DESIGN 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| VS | 四维度详细 + 技术决策 + 关联设计 | 3/3通过 |
| UID | 组件库完整 + 视觉规范明确 + 可访问性基础 (条件化必需) | 3/3通过 |
| SD | 参与者职责 + 交互序列 + 架构概览/取舍 | 3/3通过 |
| DM | 字段类型 + 关系定义 + 约束明确 | 3/3通过 |
| CONTRACT | 接口定义完整 + 错误处理清晰 + 字段类型明确 | 3/3通过 |

---

## 5. L2-DESIGN 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| VS技术决策缺理由 | "使用React" | "使用React - 理由: 团队熟悉+生态丰富" |
| SD技术选型无据 | 只列技术栈 | 每个选型必须说明理由（放在SD的架构概览/取舍部分） |
| SD缺异常处理 | 只有正常流程 | 必须包含超时/错误处理 |
| DM缺索引建议 | 只有字段定义 | 必须说明索引类型和理由 |
