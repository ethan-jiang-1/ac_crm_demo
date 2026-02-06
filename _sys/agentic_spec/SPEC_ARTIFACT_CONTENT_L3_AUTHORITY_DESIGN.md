# SPEC Artifact 内容规范 L3-DESIGN 级权威定义

> 🔗 **核心概念见**: SPEC_ARTIFACT_CONTENT_CORE_CONCEPTS.md（语义职责、核心元素、双向工程）
> 📋 **文档定位**: L3-RIGOROUS DESIGN阶段内容深度要求 - 企业级完整性，审计级追溯
> 🎯 **职责边界**: CORE定义"是什么"，L3定义"L3级别怎么写"（企业级规则）
> 🔗 **相关文档**: L3_AUTHORITY_REQUIREMENTS.md（REQUIREMENTS阶段）、L3_AUTHORITY_VERIFICATION.md（VERIFICATION阶段）
> 📁 **文档组织说明**: CONTENT_AUTHORITY采用拆分式组织（9个文件 = 3 Level × 3 Stage），便于按阶段加载。详见 README.md "AUTHORITY文档组织策略"

---

## 1. L3-DESIGN 内容深度策略

### 1.1 核心原则

**企业级完整性**:
- 完整业务分析和决策记录
- 审计级追溯链（depth=3+），严格遵循 **End-to-End Traceability（端到端追溯性）**标准
- 性能/安全/合规全覆盖

> **🌐 L3追溯性标准**:
> 基于 **End-to-End Traceability** 行业实践，L3-RIGOROUS要求：
> - 使用 `source_*` 字段的artifact必须建立追溯主链（AC→US, VS→US, GOAL/SC→US（默认；`primary_us/source_us`；`source_vs` 仅可选横向校验））
> - 关键决策必须在 SD 中显性记录（Key Decisions/Tradeoffs），并保持可审计（必要时附上评审记录/证据指针）
> - 支持正向（需求→设计→实现）和反向（实现→设计→需求）的双向追溯查询
> - 符合ISO 26262、DO-178C等行业追溯性标准

**L3-RIGOROUS DESIGN 内容要求**:
- **VS**: value_path四维度详细设计，包含性能目标、安全要求、审计追溯
- **UID**: 完整界面设计系统（条件化必需，L3深度），含设计系统、审计级无障碍、关键取舍记录（写在UID正文）
- **SD**: 系统设计（正常/异常/性能/安全交互 + 架构概览/关键取舍）
- **DM**: 完整数据模型，含实体关系、索引、分区策略、数据治理

---

## 2. DESIGN Artifact 内容深度要求

> 📌 **语义职责**: 见 CORE_CONCEPTS.md Section 2.2
> 📌 **双向工程**: 见 CORE_CONCEPTS.md Section 3

### 2.1 DESIGN Artifacts 内容规范 (完整版)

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

#### 2.1.1 VS (Vertical Slice) 内容规范 - L3增强

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 💡 **UI/交互设计策略**:
> - **VS-D1必须**: 包含完整业务交互流程（完整状态机、安全反馈、审计埋点、性能反馈、异常链、降级路径）
> - **UID条件化必需**: VS-D1触发"视觉UI界面"→必须有完整UID（L3深度），确保设计系统一致性与审计追溯
> - **判断逻辑**: 优先显式声明 `Visual UI: yes/no`；未声明时由 LLM 语义判断；L3强制 HITL（不确定时不能跳过）

**value_path 四维度** (L3-RIGOROUS):

**D1 - 前端交互** (审计级):
- UI组件: 完整组件树和状态管理
- 用户操作: 完整操作流程 + 输入验证 + 权限检查
- 交互反馈: 即时反馈 + 加载状态 + 错误提示 + 审计日志

**D2 - 数据流转**:
- Request: 完整请求Schema（含验证规则、安全控制）
- Response: 完整响应Schema（含错误码、监控埋点）
- 状态管理: 本地状态 + 持久化 + 同步策略 + 冲突处理

**D3 - 后端处理**:
- 业务逻辑: 完整处理流程（含边界、异常、降级）
- 数据操作: CRUD + 事务 + 锁机制 + 性能优化
- 异常处理: 分级错误处理 + 降级策略 + 告警机制

**D4 - 结果反馈**:
- 成功路径: 详细成功反馈 + 性能指标
- 失败路径: 分类错误 + 用户友好提示 + 审计记录

**L3增强要求**:
- **性能目标**: 每个维度的明确性能指标
  - D1: 首屏加载<1s, 交互响应<100ms
  - D2: P95响应时间<200ms
  - D3: 数据库查询P95<50ms
  - D4: 端到端P95<500ms
- **安全要求**: 安全边界和防护措施
  - 输入验证、SQL注入防护、XSS防护
  - 权限检查点、审计日志
- **DDD战略设计**: 限界上下文、聚合根说明（如适用）
- **合规要求**: GDPR/SOX等合规点说明（如适用）
- **L3 验证映射要求**:
  - **value_path 验证映射** (详见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 1.7.2):
    - 必须建立四维度到测试策略的完整映射
    - 每个维度至少覆盖3个测试用例（成功/失败/边界）
    - 性能/安全/审计要求必须体现在 AICTXT 的 Verification Mapping（Primary Verification/Evidence）中
    - 70/20/10 测试金字塔比例（70%单元，20%集成，10%E2E）
  - 💡 **L3可测试性**: VS设计时必须明确每个维度的验证策略
  - 💡 **完整示例**: 见 `SPEC_ARTIFACT_CONTENT_L3_AUTHORITY_VERIFICATION.md` Section 2.1.3.1

**Front Matter要求**:
```yaml
---
id: VS-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN
related_nfr:
  - NFR-PERF-001
  - NFR-SEC-001
  - NFR-COMP-001  # L3新增：合规要求
---
```

**质量标准**:
- ✅ 四维度详尽: 每个维度5-8点
- ✅ 性能量化: 明确P95/P99指标
- ✅ 安全完整: 覆盖OWASP Top 10
- ✅ 审计级追溯: SD 的 Key Decisions/Tradeoffs + 审计/评审记录（工具无关）

**VS 粒度策略（L3）**:
- **默认且推荐**: `1 US → 1 VS`（审计口径更清晰；避免“一个 VS 覆盖多件事”导致追溯不确定）
- **原则上不合并**: L3 不鼓励 `1 VS 覆盖多个 US`；若确需合并，**最多 2 个 US**，且必须证明仍是同一可交付结果（D4一致）且边界可审计，并完整列出 `related_us`
- **SN 不跨域**: `VS.sn` 必须与 `source_us` 的 SN 一致；`related_us` 如存在，必须同 SN
- **下游影响（弱相关，不作为默认拆分依据）**: VS 粒度/数量可能影响下游组织复杂度与审计难度；VERIFICATION 的 slice_dir 与 VS 切片一一对应，GOAL/SC 不做额外拆分/合并；`source_vs` 仅可选横向校验。

**强制章节 - VS-as-index** (审计级完整性要求):
- **章节名**: `### 设计输入索引（Design Inputs Index）`
- **位置**: value_path四维度之后，独立章节
- **产出时机**: VS 通常在 DESIGN 阶段最后产出（生产次序由 CRAFT 规定），用于把已产出的设计输入收敛为可审计入口
- **内容**: 列出本切片的DESIGN输入artifacts（SD/DM/UID/CONTRACT）
  - 格式: `- <artifact-type>: <id/link> - <详细用途说明>（验证计划）`
  - 示例:
    - `- SD: SD-AUTH-001 - 登录交互序列图，6步流程（SC-AUTH-003验证正常流程，SC-AUTH-004验证异常）`
  - UID若跳过: `- UID: N/A (file skipped) - 无视觉UI（经HITL确认，纯API项目）`
- **审计要求**: 索引必须完整列出所有实际产出的artifacts，支持第三方验证
- **用途**: 提供DESIGN阶段的完整汇总视图，支持审计追溯

---

#### 2.1.2 UID (UI Design) 内容规范 - L3审计版

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

> 💡 **L3强制要求**: 需求/设计讨论触发"视觉UI界面"→必须有完整UID（L3深度），确保设计系统一致性与审计追溯。

> 🔍 **判断逻辑**:
> - 优先读取显式声明 `Visual UI: yes/no`
> - 未声明时由 LLM 对需求/设计讨论语义进行判断（后续会写入 VS 的 D1 段落与 `Visual UI` 结论）
> - **L3强制**: 不确定时必须触发 HITL（不能跳过）
> - 混合项目: 按切片独立判断；最终在对应 VS 中写清 `Visual UI` 结论

**核心元素** (L3-RIGOROUS):
1. **L2全部内容** +
2. **设计系统**: Design Token完整体系（JSON/YAML格式）
3. **完整状态机**: 8+状态（normal/hover/active/focus/disabled/loading/error/success）
4. **无障碍审计**: WCAG 2.1 AAA + 审计报告（含测试记录）
5. **性能约束**: 首屏渲染<1s，交互响应<100ms
6. **设计审查流程**: 设计评审记录 + 关键取舍记录

**Front Matter要求**:
```yaml
---
id: UID-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填
related_dm: [DM-{SN}-001]  # 推荐
---
```

**L3正文声明要求**:
- **设计系统版本**: "基于 Ant Design 5.x / Material-UI 6.x"
- **无障碍等级**: "WCAG 2.1 AAA / Section 508"
- **审计报告**: "无障碍审计报告：WCAG-AUDIT-2024-01.pdf"

**质量标准**:
- ✅ 设计系统完整（Design Token体系）
- ✅ 状态机覆盖8+状态
- ✅ 无障碍审计（WCAG 2.1 AAA + 报告）
- ✅ 性能约束明确（首屏<1s，响应<100ms）
- ✅ 关键取舍可审计（写入 SD 的 Key Decisions/Tradeoffs，并给出 Evidence 指针）

**L3示例**: 包含Design Token体系、审计报告、关键取舍证据指针（写入SD）

---

#### 2.1.3 SD (System Design) 内容规范 - L3增强

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L3-RIGOROUS):
- **参与者**: 所有组件/系统/服务参与者（含完整职责说明、负责人、SLA承诺）
- **交互序列**: 审计级时序图（8-12步，含时间约束）
  - 正常流程 + 异常流程 + 超时处理
  - 每步包含性能预期（如"验证用户<50ms"）
- **关键决策**: 详细技术选型理由和权衡分析
  - 列出备选方案和选择理由
  - 性能、成本、可维护性的权衡
- **异常处理**: 完整异常场景覆盖
  - 超时、错误、降级、熔断机制
  - 每种异常的恢复策略和用户影响
- **性能设计**: 性能瓶颈分析和优化策略
  - 并发处理能力、吞吐量估算
  - 缓存策略、异步处理点
- **安全设计**: 安全控制点和审计点
  - 认证/授权检查点
  - 敏感数据流转和加密要求
  - 审计日志记录点
- **监控埋点**: 关键指标监控点
  - 性能监控（响应时间、吞吐量）
  - 业务监控（转化率、成功率）
  - 告警阈值定义

**Front Matter要求**:
```yaml
---
id: SD-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填
related_dm: [DM-{SN}-001]  # 推荐
performance_sla:  # L3新增
  p95_latency: "200ms"
  p99_latency: "500ms"
  throughput: "1000 QPS"
---
```

**质量标准**:
- ✅ 参与者完整: 所有组件都有职责说明和SLA
- ✅ 序列详尽: 8-12步，含性能预期和时间约束
- ✅ 异常完整: 超时/错误/降级/熔断全覆盖
- ✅ 性能设计: 瓶颈分析和优化策略明确
- ✅ 安全设计: 所有安全控制点和审计点明确
- ✅ 监控完整: 性能/业务/告警指标定义清晰
- ✅ 审计追溯: 通过Git/PR/评审记录或SD Key Decisions/Tradeoffs记录关键取舍

---

#### 2.1.4 DM (Data Model) 内容规范 - L3增强

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**核心元素** (L3-RIGOROUS):
- **实体**: 完整数据对象清单（5-10个，含业务语义）
  - 每个实体的业务含义和生命周期
  - 数据所有权和访问控制
- **完整字段定义**: 每个实体的所有属性
  - 字段名、类型、长度、精度
  - 必填性、默认值、验证规则
  - 业务语义说明
- **关系**: 完整实体关系图（ERD）
  - 1:1/1:N/N:N关系
  - 外键约束、级联规则
  - 关系的业务语义
- **约束**: 完整约束清单
  - 主键、唯一性约束
  - Check约束、业务规则约束
  - 触发器和存储过程（如适用）
- **索引策略**: 完整索引设计
  - 主键索引、唯一索引、普通索引
  - 复合索引设计和理由
  - 索引对性能的影响分析
- **数据生命周期**: 数据归档和清理策略
  - 数据保留期限（7天/30天/永久）
  - 归档策略和归档位置
  - GDPR删除要求（如适用）
- **数据安全**: 敏感数据保护
  - 加密字段清单（传输加密/存储加密）
  - 数据脱敏规则
  - 访问审计要求
- **数据迁移**: 版本升级和迁移策略
  - Schema变更策略（在线DDL/停机维护）
  - 数据迁移脚本和回滚方案
  - 兼容性保证

**Front Matter要求**:
```yaml
---
id: DM-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN  # 必填
data_classification: {public/internal/confidential/restricted}  # L3新增
retention_policy: "30 days"  # L3新增
---
```

**质量标准**:
- ✅ 实体完整: 所有业务实体都有定义和语义
- ✅ 字段详尽: 所有字段都有类型/约束/语义
- ✅ 关系明确: ERD完整，级联规则清晰
- ✅ 索引优化: 索引策略有性能分析支持
- ✅ 生命周期: 归档/清理策略符合合规要求
- ✅ 安全保护: 敏感数据加密/脱敏/审计完整
- ✅ 可迁移: Schema变更和数据迁移策略明确
- ✅ 审计追溯: 通过Git/PR/评审记录或SD Key Decisions/Tradeoffs记录数据模型演化关键取舍

---

#### 2.1.5 CONTRACT (Interface Contract) 内容规范 - L3审计级

> 🔗 **Front Matter字段规范**: 见 `SPEC_ARTIFACT_NAMING_CORE_CONCEPTS.md` Section 4.2-4.3 (追溯链字段与语义)
>
> 📝 **本节职责**: 定义L3级别的Front Matter内容填写要求（字段值如何组织、必填/可选约束）

**语义职责**: 定义模块间或系统间的接口协议，支持契约测试、审计级追溯和版本管理

**核心元素** (L3-RIGOROUS):
1. **接口完整定义**: 审计级接口规范
   - 路径、方法、接口说明、业务语义
   - 幂等性说明、并发处理策略
2. **完整Schema定义**:
   - 请求Schema（字段、类型、必需/可选、验证规则、示例值）
   - 响应Schema（成功响应、所有错误码、错误消息）
   - Schema版本号和兼容性说明
3. **完整SLA承诺**:
   - 性能指标（P95/P99延迟要求）
   - 可用性目标（99.9%/99.99%）
   - 降级策略和熔断机制
4. **版本管理**:
   - API版本号（Semantic Versioning）
   - 向后兼容性说明
   - 废弃计划（deprecated endpoints）
5. **契约测试支持（策略级）**:
   - Consumer-Driven Contract Tests
   - Provider Contract Tests
   - 测试覆盖率要求

**表达形式**:
- ✅ 允许：列表/表格 + JSON/YAML 示例（或 OpenAPI/AsyncAPI/GraphQL 的片段）
- 🚫 禁止：任何编程语言的接口定义/函数签名/实现代码（如 TypeScript/Java）

**Front Matter要求**:
```yaml
---
id: CONTRACT-{SN}-NNN
sn: {SN}
source_us: US-{SN}-NNN
api_version: "v1.0.0"  # L3新增
status: {draft/active/deprecated}  # L3新增
---
```

**质量标准**:
- ✅ Schema完整性: 所有字段都有类型、验证规则、示例
- ✅ 错误覆盖: 至少5种错误场景，包含恢复建议
- ✅ SLA明确: P95/P99延迟、可用性、降级策略全部定义
- ✅ 版本追溯: API版本、兼容性说明、废弃计划清晰
- ✅ 测试支持: 包含契约测试策略概要（不含代码/具体文件名）

**职责边界**:
- **CONTRACT**: 定义审计级接口协议（完整Schema + SLA + 版本 + 契约测试）
- **VS-D2**: 描述数据流转业务逻辑和设计决策
- **SD**: 展示接口调用时序 + 架构概览/关键取舍（含接口所在组件/角色与为什么如此设计）

**L3示例**:
```yaml
---
id: CONTRACT-AUTH-001
sn: AUTH
source_us: US-AUTH-001
api_version: "v1.0.0"
status: active
---

## 用户登录接口契约

**接口**: POST /api/v1/auth/login

**幂等性**: 非幂等（每次调用生成新token）

**请求Schema**:
- username: string (必需) - 用户名，3-20字符，字母数字下划线
- password: string (必需) - 密码，8-32字符，需HTTPS传输
- rememberMe: boolean (可选，默认false) - 记住登录状态
- clientId: string (必需) - 客户端标识，用于审计追踪

**响应Schema**:
- 成功 (200 OK):
  ```json
  {
    "token": "string (JWT)",
    "refreshToken": "string",
    "userId": "string (UUID)",
    "expiresAt": "string (ISO8601)",
    "permissions": ["string"]
  }
  ```
- 失败响应:
  - 401 Unauthorized:
    - INVALID_CREDENTIALS: 用户名或密码错误，恢复建议：检查凭证
    - ACCOUNT_LOCKED: 账号已锁定，恢复建议：联系管理员
    - MFA_REQUIRED: 需要多因素认证，恢复建议：调用/api/v1/auth/mfa
  - 400 Bad Request:
    - VALIDATION_ERROR: 输入验证失败，返回字段级错误详情
  - 429 Too Many Requests:
    - RATE_LIMIT_EXCEEDED: 超过速率限制（5次/分钟）
  - 503 Service Unavailable:
    - SERVICE_DEGRADED: 服务降级，恢复建议：稍后重试

**SLA承诺**:
- P95延迟: ≤200ms
- P99延迟: ≤500ms
- 可用性: 99.9%
- 降级策略: 超载时返回503，建议客户端exponential backoff重试

**版本管理**:
- 当前版本: v1.0.0
- 向后兼容: v1.x.x版本保证向后兼容
- 废弃计划: 无

**契约测试（策略级，不含代码）**:
- Consumer Contract: {TBD 或引用 VERIFICATION 中的测试计划章节}
- Provider Contract: {TBD 或引用 VERIFICATION 中的测试计划章节}
- 覆盖率要求: ≥90%（或写明阶段性豁免与计划）
```

**无接口边界时的N/A处理**:
```yaml
---
id: CONTRACT-{SN}-001
sn: {SN}
api_version: "N/A"
status: n/a
---

## 接口契约

N/A - 本模块为纯前端组件，无后端接口边界

**边界声明**:
- 模块类型: 前端UI组件库
- 交互方式: Props接口（见UID-{SN}-001）
- 无需后端API契约
```

---

## 3. L3-DESIGN 典型示例

（示例内容可根据需要补充）

---

## 4. L3-DESIGN 质量验收总览

| Artifact | 核心检查点 | 通过标准 |
|----------|----------|---------|
| VS | 四维详尽 + 性能目标 + 安全要求 + 审计日志 | 4/4通过 |
| UID | Design Token + 8+状态 + WCAG AAA + 审计报告 (条件化必需) | 4/4通过 |
| SD | 参与者完整 + 序列详尽 + 架构概览/取舍 + 性能/安全/监控设计 | 6/6通过 |
| DM | 实体完整 + 字段详尽 + 索引优化 + 生命周期/安全/迁移策略 | 8/8通过 |
| CONTRACT | Schema完整 + 错误覆盖≥5 + SLA明确 + 版本追溯 + 测试支持 | 5/5通过 |

---

## 5. L3-DESIGN 常见错误速查

| 错误类型 | 错误示例 | 正确做法 |
|---------|---------|---------|
| VS缺性能指标 | 只有功能路径 | 必须包含性能目标和安全要求 |
| SD缺高可用/容灾设计 | 单点架构 | 必须在SD中说明容灾/降级/限流方案与边界 |
| SD缺权衡分析 | 只有结论 | 必须在SD中说明权衡过程与放弃方案（Key Decisions/Tradeoffs） |
| DM缺审计字段 | 只有业务字段 | 必须包含created/updated/deleted审计字段 |
