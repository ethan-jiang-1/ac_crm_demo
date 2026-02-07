# CLAUDE.md - Frontend

## Tech Stack

React 18 + TypeScript 5.3 + Vite 5 + Ant Design 5.12 + React Router 6 + Axios

Zustand 已安装但未使用。ESLint 有依赖但无配置文件。

## Module Structure

```
src/
├── App.tsx              # 路由定义, ProtectedRoute (仅检查 localStorage token)
├── main.tsx             # React 入口
├── services/
│   ├── api.ts           # Axios instance (baseURL=/api/v1) + 所有 API 定义
│   └── diagnostic.ts    # 客户端日志、健康检查、请求追踪
├── pages/
│   ├── auth/Login.tsx         # ✅ 完善 - SMS 登录 + dev 模式快速登录
│   ├── dashboard/Home.tsx     # ✅ 基本完善 - 并行数据加载, 有错误重试
│   ├── customers/CustomerList.tsx  # ⚠️ 无编辑/删除, 无分页, 无搜索
│   ├── products/ProductList.tsx    # ⚠️ 新建/上下架按钮无功能, 无错误提示
│   ├── quotes/QuoteList.tsx        # ⚠️ 新建/查看按钮无功能, 有分页
│   ├── orders/OrderList.tsx        # ⚠️ 新建/查看按钮无功能, 有分页
│   ├── analytics/AnalyticsDashboard.tsx  # ⚠️ 无错误提示, 无 loading state
│   └── progress/Progress.tsx       # ✅ 静态展示页, 无 API 调用
├── components/
│   ├── layout/Layout.tsx      # 导航栏, 用户信息, dev 模式标识
│   └── DiagnosticPanel.tsx    # 诊断面板 (健康检查, 日志查看, 导出)
├── utils/                     # 空目录
└── test/
    ├── setup.ts               # 基础 test setup
    └── smoke.test.tsx         # 仅 2 个 trivial test (1+1=2)
```

## Remaining Issues

### 1. 非功能按钮
以下按钮/链接有 UI 但无实际功能：
- `CustomerList.tsx` - "查看详情" 无 handler
- `ProductList.tsx` - "新建产品"、"上架/下架" 无 handler
- `QuoteList.tsx` - "新建报价" 链接到不存在的 `/quotes/create`
- `QuoteList.tsx` - "查看" 无 handler
- `OrderList.tsx` - "新建订单" 链接到不存在的 `/orders/create`
- `OrderList.tsx` - "查看" 无 handler

### 2. 路由保护不一致
`/` (Home) 未受保护但显示 dashboard 数据，`/dashboard` 受保护。应统一。

### 3. 缺失页面
无 finance/collections、risk alerts、sales pipeline 页面（后端 API 已有）。

## API Client (api.ts)

Axios instance 配置：
- `baseURL: '/api/v1'` — 所有请求自动加此前缀，endpoint 路径不要再写 `/api/v1`
- Request interceptor: 从 localStorage 读 token 加到 Authorization header
- Response interceptor: 错误日志记录

API 分组：`authApi`, `customerApi`, `productApi`, `quoteApi`, `orderApi`, `analyticsApi`

## 错误处理现状

| 页面 | 用户可见错误提示 | Diagnostic 日志 |
|------|-----------------|----------------|
| Home.tsx | ✅ Alert + 重试 | ✅ |
| Login.tsx | ✅ message.error | ✅ |
| CustomerList.tsx | ✅ Alert + 重试 | ✅ |
| ProductList.tsx | ❌ 仅 console.error | ❌ |
| QuoteList.tsx | ❌ 仅 console.error | ❌ |
| OrderList.tsx | ❌ 仅 console.error | ❌ |
| AnalyticsDashboard.tsx | ❌ 仅 console.error | ❌ |

## TypeScript 类型现状

几乎所有页面组件使用 `any` 类型。无共享的 TypeScript interface 定义。`src/utils/` 为空，缺少：
- 数据模型 interface（Customer, Product, Quote, Order 等）
- 常量定义（status 映射、颜色映射）
- 通用工具函数（日期格式化、金额格式化）

## Vite Config

- 默认端口 3000，`strictPort: false` 端口占用会自动递增
- Proxy: `/api` → `http://localhost:${BACKEND_PORT || 8000}`
- Path alias: `@/` → `src/`
