# exec_spec_sub_plan.md

> SUBPLAN_KEY: SLICE:VS-AUTH-001

## 元信息
- Summary: 实现用户认证系统（手机号验证码、微信扫码、Token 自动刷新、RBAC 权限）
- Confidence Threshold: HIGH
- SubPlan Type: SLICE
- Primary Goal: GOAL-AUTH-001
- Slice ID: VS-AUTH-001
- Estimated Rounds: 4-5

## 📚 必读文档
- `spec/verification/VS-AUTH-001/goal.md` (GOAL-AUTH-001)
- `spec/verification/VS-AUTH-001/sc.md` (SC-AUTH-001)
- `spec/design/vertical_slice_auth.md` (VS-AUTH-001)
- `spec/requirements/user_stories_auth.md` (US-AUTH-001)
- `spec/requirements/acceptance_criteria_auth.md` (AC-AUTH-001~004)

## Goal（目标）
- What: 实现用户可以通过多种方式安全登录系统，系统确保身份验证和权限控制
- Why: 销售代表需要随时随地快速访问系统，传统账号密码在移动端体验不佳
- Boundary / Out of Scope:
  - 用户注册/开户（假设用户已存在）
  - 详细权限管理界面（仅实现 RBAC 基础接口）

## Strategy（手段）
- Strategy Summary: 
  - 使用 JWT Token (Access + Refresh) 实现无状态认证
  - Redis 存储 Refresh Token 和登录状态
  - 集成短信服务商发送验证码
  - 集成微信 OAuth 实现扫码登录
- Key Decisions / Constraints:
  - JWT Access Token 15分钟过期，Refresh Token 7天
  - 短信验证码 5分钟过期，1分钟内不可重复发送
  - 登录失败 5次锁定 30分钟
- Integration Points:
  - 短信服务商（阿里云/腾讯云）
  - 微信 OAuth 服务
  - Redis (Token 存储)
- Risks & Recovery Signals:
  - 风险: 外部服务不可用 → 恢复: 降级为 Mock，标记 `📌 待集成`

### Shared Decisions Impact
- Impact: REQUESTED
- Decision Requests:
  - 短信服务商选择（阿里云 vs 腾讯云）
  - 微信 OAuth 应用配置
- Risks & Recovery Signals:
  - 外部依赖失败时使用 Mock 实现

## Acceptance（验收）
- DoD (Pass):
  - 手机号验证码登录成功/失败场景测试通过
  - 微信扫码登录流程测试通过
  - Token 自动刷新机制测试通过
  - RBAC 权限控制测试通过
  - 单元测试覆盖率 ≥ 80%
- Failure Signals:
  - 登录接口返回 500 错误
  - Token 刷新失败导致用户被踢出
- Evidence Shape:
  - pytest 测试报告
  - API 契约测试结果

## User Story (expanded)
- Source: `spec/requirements/user_stories_auth.md`

### US-AUTH-001: 移动端快速登录

**业务背景**：
销售代表经常在外拜访客户，需要随时随地快速访问系统。传统账号密码登录方式在移动端体验不佳，且容易遗忘密码影响工作效率。

**As a** 销售代表  
**I want** 通过手机验证码/微信扫码快速登录系统  
**So that** 随时随地访问客户信息，无需记忆复杂密码

**INVEST 六维度评估**：
- **Independent（独立）**: 登录功能相对独立，仅依赖用户账号已存在
- **Negotiable（可协商）**: 登录方式（验证码/扫码/生物识别）可灵活调整
- **Valuable（有价值）**: 显著提升移动端使用体验，减少登录阻碍
- **Estimable（可估算）**: 规模 M，1-2周可完成
- **Small（小）**: 单一功能，可在一个Sprint内交付
- **Testable（可测试）**: 通过 AC-AUTH-001~004 验证

**规模**: M  
**依赖**: 无  
**相关 AC**: AC-AUTH-001, AC-AUTH-002, AC-AUTH-003, AC-AUTH-004

## Acceptance Criteria (expanded)
- Source: `spec/requirements/acceptance_criteria_auth.md`

### AC-AUTH-001: 手机号验证码登录

**Given** 销售代表已注册并绑定手机号
**When** 输入手机号并请求验证码，然后输入正确验证码
**Then** 系统验证通过，用户成功登录并进入首页

**And** 异常场景 - 验证码错误:
**Given** 销售代表输入了错误的验证码
**When** 点击登录按钮
**Then** 系统提示"验证码错误或已过期"，允许重新获取验证码

**And** 边界条件 - 验证码过期:
**Given** 销售代表获取验证码后超过5分钟未使用
**When** 输入该验证码并点击登录
**Then** 系统提示"验证码已过期"，要求重新获取

### AC-AUTH-002: 微信扫码登录

**Given** 销售代表已关注企业微信并绑定账号
**When** 使用微信扫描二维码并确认授权
**Then** 系统识别用户身份，成功登录并同步微信头像和昵称

**And** 异常场景 - 未绑定账号:
**Given** 销售代表用未绑定系统的微信扫码
**When** 扫码后确认授权
**Then** 系统提示"账号未绑定，请联系管理员"，并提供绑定指引

### AC-AUTH-003: 生物识别二次验证

**Given** 销售代表已完成首次登录并开启生物识别
**When** 再次打开应用时，使用指纹/人脸识别验证
**Then** 系统验证生物特征匹配，快速进入系统无需重新输入密码

**And** 异常场景 - 生物识别失败:
**Given** 销售代表指纹/人脸识别连续3次失败
**When** 第3次验证失败
**Then** 系统回退到验证码登录方式，并要求重新验证身份

### AC-AUTH-004: 登录状态保持与自动续期

**Given** 销售代表已成功登录且开启了"保持登录"
**When** 连续使用系统7天内每天有活动
**Then** 登录状态自动续期，无需重新登录

**And** 边界条件 - 7天未活动:
**Given** 销售代表超过7天未打开应用
**When** 第8天再次打开应用
**Then** 系统要求重新登录，显示登录页面

## Scenario Collection (expanded)
- Source: `spec/verification/VS-AUTH-001/sc.md`

### Scenario: 手机号验证码登录成功

**Given** 用户已输入有效的手机号  
**And** 用户已请求并收到有效的短信验证码  
**When** 用户提交手机号和正确的验证码  
**Then** 系统应返回 Access Token 和 Refresh Token  
**And** Token 应包含用户ID、角色和权限信息  
**And** 登录状态应记录到 Redis

### Scenario: 手机号验证码登录失败

**Given** 用户已输入手机号  
**When** 用户提交错误的验证码  
**Then** 系统应返回 401 Unauthorized  
**And** 错误码应为 INVALID_SMS_CODE  
**And** 剩余尝试次数应递减

### Scenario: Token自动刷新

**Given** 用户的 Access Token 已过期  
**And** 用户的 Refresh Token 仍然有效  
**When** 用户使用 Refresh Token 请求新的 Access Token  
**Then** 系统应返回新的 Access Token  
**And** Refresh Token 保持不变  
**And** 新旧 Token 在过渡期内都应有效

### Scenario: 权限不足访问

**Given** 已登录用户为普通销售角色  
**When** 用户尝试访问财务报表页面  
**Then** 系统应返回 403 Forbidden  
**And** 应记录审计日志

### Scenario: 微信扫码登录

**Given** 用户在登录页面选择微信扫码登录  
**When** 用户扫描微信登录二维码并授权  
**Then** 系统应跳转微信授权页  
**And** 授权后自动绑定/登录  
**And** 首次登录应创建新账号

### Scenario: 验证码发送频率限制

**Given** 同一手机号在1分钟内已请求过验证码  
**When** 用户再次请求发送验证码  
**Then** 系统应返回 429 Too Many Requests  
**And** 应提示剩余等待时间

### Scenario: Token同时失效

**Given** 用户的 Access Token 和 Refresh Token 都已过期  
**When** 用户尝试使用 Refresh Token 刷新  
**Then** 系统应返回 401 Unauthorized  
**And** 应引导用户重新登录

## Runnable Demo Gate
- Run:
  - 启动后端服务
  - 调用 `/api/v1/auth/login/sms/send` 发送验证码
  - 调用 `/api/v1/auth/login/sms/verify` 验证登录
  - 使用返回的 Token 访问受保护接口
- Observe:
  - 登录成功返回 Token
  - 错误场景返回对应错误码
  - Token 可正常解析出用户身份
- Evidence:
  - API 调用记录
  - Token 解码结果

## SSOT Backfill
- Backfill Facts: 无

## GOAL_COVERAGE + 注释指引
- primary_us: US-AUTH-001
- source_us: US-AUTH-001, US-MOBILE-001
- sc_ref: SC-AUTH-001
- source_vs: VS-AUTH-001

## Code Trace Guidance
- Use `GOAL/TRACE` Canonical Block from below; place in file header (top ~30 lines).
- Tie comments to `primary_us/source_us/sc_ref` and this slice `GOAL`.
- Before Round 1, run DRY guard; if `NO_DELTA`, do not change code (record-only).
- Traceability Contract below is SSOT; markers must be derived from it.

## Code Trace（Session 4）
- Core files:
  - `backend/app/auth/service.py`
  - `backend/app/auth/routes.py`
  - `backend/app/auth/models.py`
  - `backend/tests/test_auth.py`

- Canonical Block (Single-goal):
  - GOAL: GOAL-AUTH-001
  - US: US-AUTH-001
  - SC: SC-AUTH-001

### Traceability Contract (Required)
- SUBPLAN_REF: `_subplans_slices/VS-AUTH-001/exec_spec_sub_plan.md`
- US_LIST: US-AUTH-001
- AC_LIST: AC-AUTH-001, AC-AUTH-002, AC-AUTH-003, AC-AUTH-004
- GOAL_ID: GOAL-AUTH-001
- SC_REF: SC-AUTH-001
- SLICE_ID: VS-AUTH-001
- TARGET_FILES:
  - `backend/app/auth/service.py`
  - `backend/app/auth/routes.py`
  - `backend/app/auth/models.py`
  - `backend/tests/test_auth.py`

## Runtime Variables Binding（Session 4）
- Reference: Dashboard `EFFECTIVE_POLICY`
- Policy Notes (from AICTXT): 
  - 端口范围: Dev/Test 8000-8100
  - JWT_SECRET 用于 Token 签名
- Policy Actions Table:
  | AICTXT Key | Action | Rationale / Evidence Pointer |
  |------------|--------|------------------------------|
  | DATABASE_URL | 用户会话存储 | 登录状态持久化 |
  | REDIS_URL | Token 黑名单/刷新令牌存储 | 支持 Token 失效 |
  | JWT_SECRET | Token 签名/验证 | 安全性核心 |
  | KIMI_API_KEY | N/A (本 slice 不使用) | - |
  | LOG_DIR | 登录审计日志 | 安全审计 |
  | AGENT_ID | N/A | - |
  | NO_DEDICATED_PORTS | 使用系统分配 | 遵循 AICTXT |

## Code Size Gate（Session 4）
- `>600` 评估：YES (service.py 可能超)
- `>800` 必须分拆：NO

## SubPlan 启动协议（Session 4）⭐ SUBPLAN_START_PROTOCOL
- 未提交变更收尾提交（如可提交）：检查并提交
- 既有实现 delta 自检（DRY 守卫）：检查是否已有 auth 实现；记录差值
- Dashboard Start 记录：写入 Progress Snapshot

## Round 计划
- Round 1 (RED - 基础结构与测试失败):
  - 创建 auth 模块结构
  - 定义数据模型 (User, Role)
  - 编写失败的测试 (短信验证码发送/验证)
- Round 2 (GREEN - 实现短信登录):
  - 实现短信验证码发送 (Mock 服务商)
  - 实现验证码验证
  - 实现 JWT Token 生成
  - 测试通过
- Round 3 (GREEN - 微信登录与权限):
  - 实现微信 OAuth 集成 (Mock)
  - 实现 RBAC 权限检查
  - 添加权限相关测试
- Round 4 (REFACTOR - 优化与安全):
  - 频率限制实现
  - 安全加固 (防暴力破解)
  - 代码重构
- Round 5 (Integration - 集成检查):
  - 与其他模块集成测试
  - API 契约测试
  - 覆盖率检查

## 交付工件 × Evidence
- 后端 auth 模块代码 → Git 提交
- 测试代码 → pytest 报告
- API 文档 → OpenAPI/Swagger

## SubPlan 完结协议（Session 4）⭐ SUBPLAN_COMPLETION_PROTOCOL
- DASHBOARD_UPDATE: 更新 GOAL-AUTH-001 为 completed
- TESTS: pytest 通过，覆盖率 ≥ 80%
- EVIDENCE: Token 可正常生成/验证，登录流程完整
- TRACEABILITY: 代码注释包含 GOAL/TRACE 标记
- NEXT: WS02 (CUST SubPlan)
