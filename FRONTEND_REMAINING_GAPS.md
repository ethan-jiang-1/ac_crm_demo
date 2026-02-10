# 前端现代化改造 — 剩余缺口清单

> 基于 `FRONTEND_MODERNIZATION_PLAN.md` 逐项核查，记录尚未完成的事项。
> 审查时间：2026-02-10 (收敛确认)
> 结论：以下缺口已全部覆盖，保留清单作回溯记录。

---

## 总体进度

| Phase | 名称 | 完成度 | 说明 |
|:---:|------|:---:|------|
| 0 | 基础设施 | **100%** | `formatCurrency` 已补齐 |
| 1 | Hooks 层 | **100%** | 全部完成，额外实现了商机相关 hooks |
| 2 | 通用组件 | **100%** | 全部完成，额外实现了 PageHeader |
| 3 | 路由改造 | **100%** | lazy/Suspense 与路由保护已完成 |
| 4 | 逐页改造 | **100%** | Dashboard 与 `any` 清理已完成 |
| 5 | 全局体验 | **100%** | ConfigProvider + Layout 响应式已完成 |

---

## 缺口明细

### GAP-01：`formatCurrency` 工具函数缺失

**文件：** `src/types/constants.ts`

**现状：** 计划中要求在 constants.ts 里提供 `formatCurrency` 辅助函数，当前不存在。各页面各自内联写 `` `¥${value?.toLocaleString()}` ``，格式不统一（有的带 precision，有的不带）。

**建议：** 在 constants.ts 末尾添加：

```typescript
export const formatCurrency = (value?: number | null, precision = 0) =>
  value == null ? '-' : `¥${Number(value).toLocaleString(undefined, {
    minimumFractionDigits: precision,
    maximumFractionDigits: precision,
  })}`;
```

然后各页面金额渲染处统一改用此函数。

✅ 已完成：constants.ts 已补齐 formatCurrency，并完成金额渲染统一替换。

---

### GAP-02：React.lazy + Suspense 代码分割未实现

**文件：** `src/App.tsx`

**现状：** 全部 15 个页面组件在 App.tsx 顶部静态 import，首屏加载包含所有页面 JS。

**建议：** 将页面 import 改为 lazy 形式，Routes 外包 Suspense：

```tsx
import { lazy, Suspense } from 'react';
import { Skeleton } from 'antd';

const CustomerList = lazy(() => import('./pages/customers/CustomerList'));
const QuoteList = lazy(() => import('./pages/quotes/QuoteList'));
// ...其余页面同理

function PageSkeleton() {
  return <div style={{ padding: 24 }}><Skeleton active paragraph={{ rows: 12 }} /></div>;
}

// Routes 外层
<Suspense fallback={<PageSkeleton />}>
  <Routes>
    {/* 路由定义不变 */}
  </Routes>
</Suspense>
```

✅ 已完成：App.tsx 已改为 lazy + Suspense，并增加 PageSkeleton 占位。

---

### GAP-03：`/` 路由未受保护

**文件：** `src/App.tsx`

**现状：** `<Route path="/" element={<Home />} />` 无 `ProtectedRoute` 包裹，但 Home 页直接调 API 加载 dashboard 数据。`/dashboard` 有保护。两个路径渲染同一组件，保护级别不一致。

**建议：**

```tsx
<Route path="/" element={<Navigate to="/dashboard" replace />} />
<Route path="/dashboard" element={<ProtectedRoute><Home /></ProtectedRoute>} />
```

✅ 已完成：`/` 已重定向到 `/dashboard`，并统一通过 ProtectedRoute。

---

### GAP-04：AnalyticsDashboard 未使用 StatsRow

**文件：** `src/pages/analytics/AnalyticsDashboard.tsx`

**现状：** 顶部 Executive KPIs 区域手写 `Row > Col > Card > Statistic`（已有 `xs={12} md={6}` 响应式），但未使用 StatsRow 组件。同时该文件内仍有局部 `statusColors` 硬编码（第 18-21 行，漏斗阶段颜色映射）。

**建议：**
1. 将 KPI 卡片区改为 `<StatsRow items={kpiItems} loading={isLoading} />`
2. 将局部 `statusColors` 提取到 `src/types/constants.ts`（可命名为 `FUNNEL_STAGE` 或复用 `OPPORTUNITY_STAGE`）

✅ 已完成：KPI 改为 StatsRow，漏斗阶段色表已从 constants 引用。

---

### GAP-05：FinanceDashboard 未使用 StatsRow

**文件：** `src/pages/finance/FinanceDashboard.tsx`

**现状：** 顶部 4 个 KPI 卡片手写 `Row > Col > Card > Statistic`，未使用 StatsRow。

**建议：** 将 KPI 区改为 `<StatsRow items={financeStats} loading={isLoading} />`

✅ 已完成：FinanceDashboard 顶部 KPI 已改为 StatsRow。

---

### GAP-06：OpportunityBoard 缺少统计卡片

**文件：** `src/pages/Sales/OpportunityBoard.tsx`

**现状：** 页面只有表格和提醒列表，没有顶部汇总统计（如商机总数、各阶段分布、预计总金额等）。

**建议：** 从 `opps` 数据派生统计项，用 `<StatsRow>` 渲染：

```tsx
const stats = useMemo(() => [
  { title: '商机总数', value: opps.length, suffix: '个' },
  { title: '谈判中', value: opps.filter(o => o.stage === 'negotiation').length, color: '#faad14' },
  { title: '已签约', value: opps.filter(o => o.stage === 'won').length, color: '#52c41a' },
  { title: '预计总额', value: opps.reduce((s, o) => s + (o.expected_amount || 0), 0), prefix: '¥', color: '#1890ff' },
], [opps]);
```

✅ 已完成：已补充商机汇总 StatsRow。

---

### GAP-07：QuoteShare.tsx 硬编码状态映射

**文件：** `src/pages/quotes/QuoteShare.tsx`（第 8-28 行）

**现状：** 文件内部自行定义了 `statusColors` 和 `statusLabels`，未导入 `src/types/constants.ts` 的 `QUOTE_STATUS`。

**建议：** 删除局部定义，改为：

```tsx
import { QUOTE_STATUS, statusTag } from '@/types/constants';

// 渲染处
const { label, color } = statusTag(QUOTE_STATUS, quote.status);
```

✅ 已完成：QuoteShare 已使用 QUOTE_STATUS + statusTag。

---

### GAP-08：`any` 类型残留 (~39 处)

各页面 `any` 计数：

| 文件 | `any` 数 | 主要位置 |
|------|:---:|------|
| QuoteList.tsx | 8 | 表单 values、record render |
| RiskDashboard.tsx | 7 | mutation 回调、response 解包 |
| OpportunityBoard.tsx | 6 | 提醒列表、modal 回调 |
| AnalyticsDashboard.tsx | 5 | 图表数据、response 解包 |
| ProductList.tsx | 3 | 表单 values |
| CustomerList.tsx | 3 | 表单 values |
| OrderList.tsx | 3 | record render |
| FinanceDashboard.tsx | 3 | response 解包 |
| Home.tsx | 1 | error catch |

**建议：** 按文件逐一替换：
- 表单 `onFinish(values: any)` → 定义 `CreateXxxForm` interface
- `record: any` → 使用 model interface（如 `record: Customer`）
- `err: any` → `err: unknown`（或 `AxiosError`）
- response 解包 → 利用已有的泛型 API 类型自动推断

✅ 已完成：页面与核心组件内 `any` 已清理完毕。

---

### GAP-09：ConfigProvider + zhCN 国际化未配置

**文件：** `src/main.tsx`

**现状：** 仅有 `QueryClientProvider`，Ant Design 默认英文 locale（Table 分页 "Total X items" 等文案为英文）。主色 `#1976d2` 散落在 Layout.tsx 内联样式中。

**建议：** 在 main.tsx 的 QueryClientProvider 内层添加：

```tsx
import { ConfigProvider } from 'antd';
import zhCN from 'antd/locale/zh_CN';

<QueryClientProvider client={queryClient}>
  <ConfigProvider
    locale={zhCN}
    theme={{
      token: {
        colorPrimary: '#1976d2',
        borderRadius: 6,
      },
    }}
  >
    <App />
  </ConfigProvider>
</QueryClientProvider>
```

✅ 已完成：main.tsx 已配置 ConfigProvider + zhCN + 主题 token。

---

### GAP-10：Layout 未改为 Ant Design Sider 响应式

**文件：** `src/components/layout/Layout.tsx`

**现状：** 纯 div 布局，sidebar 固定 220px 宽度，内联样式硬编码颜色（#1976d2、#f5f5f5、#e3f2fd 等）。无折叠、无断点响应。

**建议：** 改用 Ant Design `Layout.Sider`：

```tsx
import { Layout as AntLayout, Menu } from 'antd';
const { Header, Sider, Content } = AntLayout;

<Sider
  collapsible
  breakpoint="lg"           // < 992px 自动折叠
  collapsedWidth={64}       // 折叠后只显示 icon
  theme="light"
>
  <Menu
    mode="inline"
    selectedKeys={[location.pathname]}
    items={menuItems}       // 从当前 navLinks 数组转换
  />
</Sider>
```

颜色应由 GAP-09 的 ConfigProvider theme 统一控制。

✅ 已完成：Layout 已改为 Ant Design Sider，支持折叠与断点响应。

---

### GAP-11：Home.tsx 未使用 constants.ts

**文件：** `src/pages/dashboard/Home.tsx`

**现状：** 统计卡片颜色直接内联写死（`#1890ff`、`#52c41a`、`#faad14`、`#722ed1`），未从 constants 导入。

**建议：** 虽然 Home 的颜色不是状态映射，但可以在 constants.ts 增加 dashboard 色板常量，或至少与 ConfigProvider theme token 对齐。优先级较低。

✅ 已完成：Home 已使用 DASHBOARD_KPI_COLORS。

---

## 按优先级排序的执行建议

### 高优先级（影响一致性和可维护性）

| # | 缺口 | 影响范围 |
|:---:|------|------|
| GAP-09 | ConfigProvider + zhCN | 全局：Ant Design 组件中文化 + 主色统一 |
| GAP-03 | `/` 路由保护 | 安全：未登录可访问 dashboard 数据 |
| GAP-08 | `any` 类型清理 | 全局：39 处类型安全漏洞 |
| GAP-01 | formatCurrency | 全局：金额格式统一 |

### 中优先级（UX 提升）

| # | 缺口 | 影响范围 |
|:---:|------|------|
| GAP-02 | React.lazy + Suspense | 性能：首屏加载减 30-50% |
| GAP-10 | Layout Sider 响应式 | 移动端：侧边栏可折叠 |
| GAP-04 | AnalyticsDashboard StatsRow | 代码统一 |
| GAP-05 | FinanceDashboard StatsRow | 代码统一 |
| GAP-06 | OpportunityBoard 统计卡片 | UX：缺少数据概览 |

### 低优先级（锦上添花）

| # | 缺口 | 影响范围 |
|:---:|------|------|
| GAP-07 | QuoteShare 硬编码映射 | 单文件 |
| GAP-11 | Home 颜色常量化 | 单文件 |
