# CLAUDE.md - Frontend

## Tech Stack

React 18 + TypeScript 5.3 + Vite 5 + Ant Design 5.12 + React Router 6 + Axios + **TanStack Query 5**

Zustand 已安装但未使用（服务端状态由 TanStack Query 管理，暂无客户端全局状态需求）。

## Module Structure

```
src/
├── App.tsx              # 路由定义, ProtectedRoute (检查 localStorage token)
├── main.tsx             # React 入口, QueryClientProvider 配置
│
├── types/               # ★ 类型系统（前后端 schema 对齐）
│   ├── models.ts        # 19 个领域 interface + 泛型 (PaginatedResponse<T>, ApiResponse<T>, ListParams)
│   └── constants.ts     # 状态→标签/颜色映射 (CUSTOMER_STATUS, QUOTE_STATUS, ORDER_STATUS 等) + statusTag() 辅助
│
├── hooks/               # ★ 数据获取层（全部基于 TanStack Query）
│   ├── useQueries.ts    # 16 个 hooks: useCustomers, useQuotes, useOrders, useProducts, useOpportunities 等
│   └── usePagination.ts # URL 驱动分页 (useSearchParams → page/pageSize/apiParams)
│
├── services/
│   ├── api.ts           # Axios instance (baseURL=/api/v1) + 全部 API 定义（泛型返回类型）
│   ├── diagnostic.ts    # 客户端日志、健康检查、请求追踪
│   ├── errorReporter.ts # warn/error 批量上报（sendBeacon → /api/v1/logs/frontend）
│   └── globalErrorHandler.ts # window.onerror + unhandledrejection
│
├── components/          # ★ 通用组件
│   ├── StatsRow.tsx     # 统计卡片行 (响应式 xs={12} md={6}, Skeleton loading)
│   ├── DetailDrawer.tsx # 通用详情抽屉 (Skeleton loading, destroyOnClose)
│   ├── PageStatus.tsx   # ErrorAlert (错误+重试) + EmptyState (空数据)
│   ├── PageHeader.tsx   # 页面标题 + 副标题 + 操作按钮
│   ├── ErrorBoundary.tsx  # React 组件崩溃捕获 + 友好兜底页
│   ├── layout/Layout.tsx  # 导航栏, 用户信息, dev 模式标识
│   └── DiagnosticPanel.tsx  # 诊断面板 (健康检查, 日志查看, 导出)
│
├── pages/
│   ├── auth/Login.tsx                # ✅ SMS 登录 + dev 模式快速登录
│   ├── dashboard/Home.tsx            # ✅ 经营总览：关键指标 + 资产规模 + AI洞察
│   ├── customers/CustomerList.tsx    # ✅ useQuery + StatsRow + DetailDrawer + ErrorAlert + 新建 Modal
│   ├── products/ProductList.tsx      # ✅ useQuery + StatsRow + ErrorAlert + 上下架操作
│   ├── quotes/QuoteList.tsx          # ✅ useQuery + StatsRow + DetailDrawer + 新建/PDF/分享/版本对比
│   ├── quotes/QuoteShare.tsx         # ✅ 公开分享页
│   ├── orders/OrderList.tsx          # ✅ useQuery + StatsRow + DetailDrawer + ErrorAlert
│   ├── analytics/AnalyticsDashboard.tsx  # ✅ useQuery + ErrorAlert + 响应式 + 雷达图
│   ├── risk/RiskDashboard.tsx        # ✅ useQuery + StatsRow + ErrorAlert + 风险检测
│   ├── finance/FinanceDashboard.tsx  # ✅ useQuery + ErrorAlert + 账龄分布 + 催收任务
│   ├── Sales/OpportunityBoard.tsx    # ✅ useQuery + mutation + 阶段推进/丢单
│   ├── Sales/FunnelView.tsx          # ✅ 漏斗分析
│   ├── Sales/PredictionView.tsx      # ✅ 业绩预测
│   ├── mobile/FieldOps.tsx           # ⚠️ 移动外勤 (独立实现, 有 offline 逻辑)
│   └── progress/Progress.tsx         # ✅ 静态展示页, 无 API 调用
│
└── test/
    ├── setup.ts               # 基础 test setup
    └── smoke.test.tsx         # 9 个前端测试（含页面/工具）
```

## Data Fetching Pattern

**所有数据页面使用 TanStack Query，不要在页面里手写 useState + useEffect + try/catch。**

```typescript
// ✅ 正确做法：使用 hooks/useQueries.ts
import { useCustomers, useCreateCustomer } from '@/hooks/useQueries';

const { data, isLoading, error, refetch } = useCustomers(params);
const createMut = useCreateCustomer();

// ❌ 不要这样做
const [customers, setCustomers] = useState([]);
const [loading, setLoading] = useState(false);
useEffect(() => { loadCustomers(); }, []);
```

QueryClient 配置（main.tsx）：
- `staleTime: 30_000` — 30s 内认为数据新鲜
- `gcTime: 5 * 60_000` — 5 分钟后清理缓存
- `retry` — 仅对 5xx 和网络错误重试，4xx 不重试
- `refetchOnWindowFocus: false`

## API Client (api.ts)

Axios instance 配置：
- `baseURL: '/api/v1'` — 所有请求自动加此前缀，endpoint 路径不要再写 `/api/v1`
- Request interceptor: 生成 X-Request-ID + 注入 token + diagnostic 日志
- Response interceptor: 计算延迟 + diagnostic 日志
- **全部 API 函数有泛型返回类型**，如 `api.get<PaginatedResponse<Customer>>(...)`

API 分组：`authApi`, `customerApi`, `productApi`, `quoteApi`, `orderApi`, `opportunityApi`, `funnelApi`, `analyticsApi`, `riskApi`, `financeApi`

## Type System

**前端类型必须与后端模型/接口对齐，禁止自创状态值。**

- `src/types/models.ts` — 19 个领域 interface，枚举值来自后端 ORM model
- `src/types/constants.ts` — 状态映射 + `statusTag()` 辅助函数

使用方式：
```typescript
import type { Customer, Quote } from '@/types/models';
import { CUSTOMER_STATUS, statusTag } from '@/types/constants';

const { label, color } = statusTag(CUSTOMER_STATUS, customer.status);
```

## Common Components

| 组件 | 用途 | 使用方式 |
|------|------|---------|
| `StatsRow` | 顶部统计卡片行 | `<StatsRow items={[{title, value, color}]} loading={isLoading} />` |
| `DetailDrawer` | 详情抽屉 (Skeleton loading) | `<DetailDrawer title="..." open={!!id} loading={loading}>...</DetailDrawer>` |
| `ErrorAlert` | 错误提示 + 重试按钮 | `{error && <ErrorAlert message={...} onRetry={refetch} />}` |
| `EmptyState` | 空数据占位 | `<Table locale={{ emptyText: <EmptyState /> }} />` |
| `PageHeader` | 页面标题栏 | `<PageHeader title="..." actions={<Button>...</Button>} />` |

## Error Handling

**所有 9 个数据页面都有 ErrorAlert + 重试按钮**，不再有 console.error 静默失败。

错误流向：API 失败 → axios interceptor 记录 diagnostic 日志 → TanStack Query 自动管理 error 状态 → 页面渲染 ErrorAlert。

前端日志会同时写 localStorage 并在 warn/error 时通过 sendBeacon 上报后端 `/api/v1/logs/frontend`，落地 `logs/frontend.log`。

## Remaining Issues

1. **移动外勤 (FieldOps)** — 仍是原型实现，离线冲突解决需完善。
2. **ESLint 配置** — 依赖已存在但缺少项目级配置。

## Vite Config

- 默认端口 3000，`strictPort: false` 端口占用会自动递增
- Proxy: `/api` → `http://localhost:${BACKEND_PORT || 8000}`
- Path alias: `@/` → `src/`
