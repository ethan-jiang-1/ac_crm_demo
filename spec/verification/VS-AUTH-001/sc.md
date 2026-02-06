---
id: SC-AUTH-001
sn: AUTH
slice_id: VS-AUTH-001
primary_us: US-AUTH-001
source_us:
  - US-AUTH-001
  - US-MOBILE-001
---

# Scenario Collection - 用户认证场景

> 📝 **文档状态**: INITIAL_DRAFT  
> **对应 GOAL**: [GOAL-AUTH-001](./goal.md)  
> **主 US**: US-AUTH-001  
> **来源 US**: US-AUTH-001, US-MOBILE-001

---

## Scenarios

### Scenario: 手机号验证码登录成功

**Given** 用户已输入有效的手机号  
**And** 用户已请求并收到有效的短信验证码  
**When** 用户提交手机号和正确的验证码  
**Then** 系统应返回 Access Token 和 Refresh Token  
**And** Token 应包含用户ID、角色和权限信息  
**And** 登录状态应记录到 Redis  

---

### Scenario: 手机号验证码登录失败

**Given** 用户已输入手机号  
**When** 用户提交错误的验证码  
**Then** 系统应返回 401 Unauthorized  
**And** 错误码应为 INVALID_SMS_CODE  
**And** 剩余尝试次数应递减

---

### Scenario: Token自动刷新

**Given** 用户的 Access Token 已过期  
**And** 用户的 Refresh Token 仍然有效  
**When** 用户使用 Refresh Token 请求新的 Access Token  
**Then** 系统应返回新的 Access Token  
**And** Refresh Token 保持不变  
**And** 新旧 Token 在过渡期内都应有效

---

### Scenario: 权限不足访问

**Given** 已登录用户为普通销售角色  
**When** 用户尝试访问财务报表页面  
**Then** 系统应返回 403 Forbidden  
**And** 应记录审计日志

---

### Scenario: 微信扫码登录

**Given** 用户在登录页面选择微信扫码登录  
**When** 用户扫描微信登录二维码并授权  
**Then** 系统应跳转微信授权页  
**And** 授权后自动绑定/登录  
**And** 首次登录应创建新账号

---

## Exception Scenarios

### Scenario: 验证码发送频率限制

**Given** 同一手机号在1分钟内已请求过验证码  
**When** 用户再次请求发送验证码  
**Then** 系统应返回 429 Too Many Requests  
**And** 应提示剩余等待时间

---

### Scenario: Token同时失效

**Given** 用户的 Access Token 和 Refresh Token 都已过期  
**When** 用户尝试使用 Refresh Token 刷新  
**Then** 系统应返回 401 Unauthorized  
**And** 应引导用户重新登录

---

## Coverage (AC/DoD → Scenario)

| AC/DoD 条目 | 覆盖场景 |
|-------------|----------|
| 支持手机号+验证码登录 | 手机号验证码登录成功 |
| 支持微信扫码登录 | 微信扫码登录 |
| 支持生物识别二次验证 | (L2/L3 扩展) |
| 登录状态保持7天自动续期 | Token自动刷新 |

---

*最后更新: 2026-02-05*
