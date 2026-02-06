---
id: VS-AUTH-001
sn: AUTH
source_us: US-AUTH-001
---

## VS-AUTH-001: 认证授权垂直切片

> **Visual UI**: yes  
> **可交付结果**: 销售代表通过手机号/微信/生物识别完成登录，获得系统访问权限

---

### 价值主张 (Value Proposition)
**作为** 销售代表，**我希望** 快速安全地登录系统，**以便** 随时随地访问客户信息。

---

### Value Path 四向度

#### D1 - 前端交互 (Frontend Interaction)
- **登录入口**: 登录页面提供手机号+验证码、微信扫码两种方式
- **交互流程**: 
  - 输入手机号 → 获取验证码 → 输入验证码 → 登录成功
  - 或点击微信登录 → 展示二维码 → 扫码授权 → 登录成功
- **生物识别**: 登录成功后可选开启指纹/人脸二次验证
- **UI组件**: 登录表单、验证码倒计时、二维码展示、生物识别弹窗

#### D2 - 数据流转 (Data Flow)
- **输入**: 手机号、验证码、微信授权码、生物特征
- **处理**: 
  - 手机号 → 验证格式 → 查询用户 → 校验验证码
  - 微信码 → 调用微信OAuth → 获取openid → 关联用户
- **输出**: JWT Token (Access + Refresh)、用户信息、权限列表

#### D3 - 后端处理 (Backend Processing)
- **认证服务**: 验证用户凭证、生成Token、管理会话状态
- **微信集成**: OAuth授权流程、用户信息同步
- **生物识别**: 设备绑定、特征验证
- **权限加载**: 根据角色加载对应权限

#### D4 - 结果反馈 (Result Feedback)
- **成功**: 跳转首页、显示欢迎消息、Token本地存储
- **失败**: 显示错误提示（验证码错误/过期、账号未绑定等）
- **状态**: 登录状态保持7天，自动续期

---

### 设计输入索引 (Design Inputs Index)

| 输入类型 | 文档 | 说明 |
|---------|------|------|
| **SD** | `system_design_architecture.md` | 认证服务架构、BFF层设计 |
| **DM** | `data_model_core.md#DM-TABLE-001` | 用户表结构 |
| **UID** | `ui_design_guidelines.md` | 登录页UI规范 |
| **CONTRACT** | `contract_api.md#CONTRACT-API-001` | 登录接口契约 |

---

### Entry Points
| 入口 | 类型 | 业务描述 |
|------|------|---------|
| 登录页面 | Web/Mobile | 用户认证入口 |
| 自动续期 | Background | Token刷新机制 |

---

### KISS 架构组件
- **Frontend**: 登录页面组件
- **BFF**: API Gateway (统一认证入口)
- **Backend**: auth-service (认证微服务)
- **Data**: Redis (会话存储) + PostgreSQL (用户数据)
