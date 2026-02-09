# 前端现代化改造计划

> 目标：用现代 React 手段重构前端，代码量减少 ~40%，UX 体验质的提升。
> 原则：**简洁、一致、快**，且 **前后端 Schema 严格对齐**。不加新页面，只改造现有架构和交互模式。

---

## 现状数据

> 注：以下为改造前估算值，上线前需按实际代码再复核一次。

| 指标 | 当前值 |
|------|--------|
| 页面组件总行数 | ~2,800 行 |
| 列表页代码重复率 | ~70% (4 个列表页结构几乎相同) |
| useState 总数 | ~60 个 (跨 9 个页面) |
| `any` 类型使用 | ~120 处 |
| 有用户可见错误处理的页面 | 2/9 (Home, CustomerList) |
| 有响应式断点的页面 | 1/9 (AnalyticsDashboard) |
| 数据缓存 | 无 |
| 路由代码分割 | 无 |

---

## Phase 0 — 基础设施 (先行依赖)

### 0.1 安装 TanStack Query

```bash
cd frontend && npm install @tanstack/react-query
```

不需要其他新依赖。React Router 6、Ant Design 5、Zustand 4 已安装。

**文件变更：**
- `src/main.tsx` — 包裹 `<QueryClientProvider>`

```tsx
// src/main.tsx
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 30_000,        // 30s 内认为数据新鲜，不重新请求
      gcTime: 5 * 60_000,       // 5 分钟后清理缓存（原 cacheTime）
      // 避免 4xx 无意义重试；仅对网络错误/5xx 重试
      retry: (failureCount, error: any) => {
        const status = error?.response?.status;
        if (status && status < 500) return false;
        return failureCount < 2;
      },
      // Dashboard 切回 tab 不抖动，必要时在单页覆盖为 true
      refetchOnWindowFocus: false,
    },
  },
});

ReactDOM.createRoot(document.getElementById('root')!).render(
  <QueryClientProvider client={queryClient}>
    <App />
  </QueryClientProvider>
);
```

### 0.2 创建类型系统

新建 `src/types/` 目录，从后端 Pydantic schema 镜像出前端 interface。

**强约束：** 枚举值必须与后端模型/接口一致（禁止“猜测”或自创状态）。若后端变更，前端类型必须同步更新。

**新建文件：`src/types/models.ts`**

```typescript
// ---- 通用 ----
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
}

export interface ListParams {
  limit?: number;
  offset?: number;
  search?: string;
  status?: string;
  [key: string]: any;
}

// ---- 客户 ----
export type CustomerStatus = 'potential' | 'following' | 'quoted' | 'negotiating' | 'signed' | 'lost';
export type CustomerTier = 'S' | 'A' | 'B' | 'C';

export interface Customer {
  id: string;
  name: string;
  contact_name: string;
  phone: string;
  email?: string;
  status: CustomerStatus;
  tier: CustomerTier;
  industry?: string;
  region?: string;
  score?: number;
  source?: string;
  address?: string;
  tags?: string[];
  follow_ups?: FollowUp[];
  created_at: string;
  updated_at?: string;
}

export interface FollowUp {
  id: string;
  follow_up_type: string;
  content: string;
  created_at: string;
  next_follow_up_at?: string;
}

// ---- 产品 ----
export type ProductStatus = 'active' | 'inactive' | 'draft';
export type PricingModel = 'one_time' | 'subscription' | 'usage_based';

export interface Product {
  id: string;
  name: string;
  code: string;
  product_type: string;
  pricing_model: PricingModel;
  base_price: number;
  status: ProductStatus;
  description?: string;
  category_id?: string;
  created_at: string;
}

export interface ProductCategory {
  id: string;
  name: string;
  path: string;
  parent_id?: string;
}

// ---- 报价 ----
export type QuoteStatus = 'draft' | 'pending' | 'approved' | 'rejected' | 'sent' | 'accepted' | 'declined' | 'expired' | 'converted';

export interface Quote {
  id: string;
  quote_number: string;
  customer_id: string;
  customer_name: string;
  customer_contact?: string;
  customer_phone?: string;
  title: string;
  description?: string;
  status: QuoteStatus;
  version: number;
  subtotal: number;
  discount_amount?: number;
  tax_rate: number;
  tax_amount: number;
  total_amount: number;
  valid_until?: string;
  items?: QuoteItem[];
  created_at: string;
}

export interface QuoteItem {
  id: string;
  name: string;
  quantity: number;
  unit?: string;
  unit_price: number;
  total: number;
}

// ---- 订单 ----
export type OrderStatus = 'draft' | 'pending' | 'confirmed' | 'processing' | 'shipped' | 'delivered' | 'completed' | 'cancelled' | 'refunded';
export type PaymentStatus = 'pending' | 'partial' | 'paid' | 'overdue' | 'refunded';

export interface Order {
  id: string;
  order_number: string;
  customer_name: string;
  title: string;
  total_amount: number;
  paid_amount?: number;
  status: OrderStatus;
  payment_status: PaymentStatus;
  items?: OrderItem[];
  created_at: string;
}

export interface OrderItem {
  id: string;
  product_name: string;
  quantity: number;
  unit_price: number;
  delivered_quantity?: number;
}

// ---- 商机 ----
export type OpportunityStage = 'lead' | 'needs_confirmation' | 'proposal' | 'quote' | 'negotiation' | 'won' | 'lost';

export interface Opportunity {
  id: string;
  opportunity_number: string;
  customer_name: string;
  title: string;
  stage: OpportunityStage;
  expected_amount: number;
  probability: number;
  lost_reason?: string;
  created_at: string;
}

// ---- 风控 ----
// 注意：与 backend/app/models/risk/models.py 对齐
export type AlertLevel = 'low' | 'medium' | 'high';
export type AlertStatus = 'active' | 'acknowledged' | 'resolved' | 'ignored';
export type HealthLevel = 'healthy' | 'attention' | 'risk' | 'high_risk';

export interface RiskAlert {
  id: string;
  title: string;
  alert_level: AlertLevel;
  status: AlertStatus;
  customer_id: string;
  created_at: string;
}

export interface HealthScore {
  customer_id: string;
  overall_score: number;
  health_level: HealthLevel;
  score_change?: number;
}

// ---- 财务 ----
export type TaskStatus = 'pending' | 'in_progress' | 'promised' | 'disputed' | 'refused' | 'completed' | 'escalated';
export type Priority = 'low' | 'medium' | 'high' | 'urgent';

export interface CollectionTask {
  id: string;
  customer_name: string;
  amount: number;
  priority: Priority;
  status: TaskStatus;
  due_date?: string;
  assigned_to_name?: string;
}
```

**新建文件：`src/types/constants.ts`**

将散落在各页面的 statusColors、statusLabels 等硬编码映射集中管理。

```typescript
// 集中所有状态→颜色/标签映射，消除 8 个文件里的重复定义

export const CUSTOMER_STATUS = {
  potential: { label: '潜在客户', color: 'default' },
  following: { label: '跟进中', color: 'processing' },
  quoted:    { label: '已报价', color: 'warning' },
  negotiating: { label: '谈判中', color: 'blue' },
  signed:    { label: '已签约', color: 'success' },
  lost:      { label: '已流失', color: 'error' },
} as const;

export const CUSTOMER_TIER_COLORS: Record<string, string> = {
  S: '#ff5722', A: '#ff9800', B: '#2196f3', C: '#9e9e9e',
};

export const QUOTE_STATUS = {
  draft: { label: '草稿', color: 'default' },
  pending: { label: '待审批', color: 'processing' },
  approved: { label: '已批准', color: 'success' },
  rejected: { label: '已拒绝', color: 'error' },
  sent: { label: '已发送', color: 'blue' },
  accepted: { label: '已接受', color: 'green' },
  declined: { label: '已拒绝', color: 'orange' },
  expired: { label: '已过期', color: 'default' },
  converted: { label: '已转订单', color: 'purple' },
} as const;

export const ORDER_STATUS = {
  draft: { label: '草稿', color: 'default' },
  pending: { label: '待确认', color: 'processing' },
  confirmed: { label: '已确认', color: 'blue' },
  processing: { label: '处理中', color: 'orange' },
  shipped: { label: '已发货', color: 'cyan' },
  delivered: { label: '已交付', color: 'geekblue' },
  completed: { label: '已完成', color: 'success' },
  cancelled: { label: '已取消', color: 'error' },
  refunded: { label: '已退款', color: 'purple' },
} as const;

export const PAYMENT_STATUS = {
  pending: { label: '待支付', color: 'default' },
  partial: { label: '部分支付', color: 'warning' },
  paid: { label: '已付清', color: 'success' },
  overdue: { label: '已逾期', color: 'error' },
  refunded: { label: '已退款', color: 'purple' },
} as const;

export const OPPORTUNITY_STAGE = {
  lead: { label: '线索', color: 'blue' },
  needs_confirmation: { label: '需求确认', color: 'cyan' },
  proposal: { label: '方案', color: 'geekblue' },
  quote: { label: '报价', color: 'purple' },
  negotiation: { label: '谈判', color: 'orange' },
  won: { label: '签约', color: 'green' },
  lost: { label: '丢单', color: 'red' },
} as const;

export const HEALTH_LEVEL = {
  healthy:   { label: '健康', color: '#52c41a' },
  attention: { label: '关注', color: '#faad14' },
  risk:      { label: '风险', color: '#ff7a45' },
  high_risk: { label: '高风险', color: '#ff4d4f' },
} as const;

export const COLLECTION_TASK_STATUS = {
  pending:     { label: '待处理', color: 'default' },
  in_progress: { label: '进行中', color: 'processing' },
  promised:    { label: '已承诺', color: 'blue' },
  disputed:    { label: '有争议', color: 'orange' },
  refused:     { label: '已拒绝', color: 'red' },
  completed:   { label: '已完成', color: 'green' },
  escalated:   { label: '已升级', color: 'volcano' },
} as const;

export const PRIORITY = {
  low: { label: '低', color: 'default' },
  medium: { label: '中', color: 'blue' },
  high: { label: '高', color: 'orange' },
  urgent: { label: '紧急', color: 'red' },
} as const;

// 通用渲染辅助
export function statusTag<T extends string>(
  map: Record<T, { label: string; color: string }>,
  value: T
) {
  const entry = map[value];
  return entry || { label: value, color: 'default' };
}

// 金额格式化
export const formatCurrency = (value?: number | null) =>
  value == null ? '-' : `¥${Number(value).toLocaleString()}`;
```

### 0.3 给 API 层加类型

**修改文件：`src/services/api.ts`**

不改结构，只给现有函数加返回类型：

```typescript
import type { Customer, Product, Quote, Order, PaginatedResponse, ListParams } from '@/types/models';

export const customerApi = {
  list: (params?: ListParams) =>
    api.get<PaginatedResponse<Customer>>('/customers', { params }),
  get: (id: string) =>
    api.get<{ data: Customer }>(`/customers/${id}`),
  create: (data: Partial<Customer>) =>
    api.post<Customer>('/customers', data),
  // ...其余同理
};
```

**预期效果：** 所有页面 `res.data.items` 自动推断为 `Customer[]`，消灭 80% 的 `any`。

---

## Phase 1 — 自定义 Hooks 层 (消灭 useState 地狱)

### 1.1 数据查询 Hooks

**新建文件：`src/hooks/useQueries.ts`**

用 TanStack Query 封装每个领域的数据获取，替代各页面里手写的 useState + useEffect + try/catch。

```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { customerApi, productApi, quoteApi, orderApi } from '@/services/api';
import type { ListParams } from '@/types/models';

// ---- 客户 ----
export function useCustomers(params?: ListParams) {
  const paramsKey = [
    params?.limit ?? null,
    params?.offset ?? null,
    params?.search ?? null,
    params?.status ?? null,
  ];
  return useQuery({
    queryKey: ['customers', ...paramsKey],
    queryFn: () => customerApi.list(params).then(r => r.data),
  });
}

export function useCustomer(id: string | null) {
  return useQuery({
    queryKey: ['customer', id],
    queryFn: () => customerApi.get(id!).then(r => r.data.data ?? r.data),
    enabled: !!id,  // id 为空时不发请求
  });
}

export function useCreateCustomer() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: any) => customerApi.create(data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['customers'] }),
    // 创建成功后自动刷新列表缓存
  });
}

// ---- 产品 ----
export function useProducts(params?: ListParams) {
  const paramsKey = [
    params?.limit ?? null,
    params?.offset ?? null,
    params?.search ?? null,
    params?.status ?? null,
  ];
  return useQuery({
    queryKey: ['products', ...paramsKey],
    queryFn: () => productApi.list(params).then(r => r.data),
  });
}

// ---- 报价 ----
export function useQuotes(params?: ListParams) {
  const paramsKey = [
    params?.limit ?? null,
    params?.offset ?? null,
    params?.search ?? null,
    params?.status ?? null,
  ];
  return useQuery({
    queryKey: ['quotes', ...paramsKey],
    queryFn: () => quoteApi.list(params).then(r => r.data),
  });
}

export function useQuote(id: string | null) {
  return useQuery({
    queryKey: ['quote', id],
    queryFn: () => quoteApi.get(id!).then(r => r.data.data ?? r.data),
    enabled: !!id,
  });
}

export function useQuoteVersions(id: string | null) {
  return useQuery({
    queryKey: ['quote-versions', id],
    queryFn: () => quoteApi.getVersions(id!).then(r => {
      const d = r.data.data ?? r.data;
      return Array.isArray(d) ? d : [];
    }),
    enabled: !!id,
  });
}

// ---- 订单 ----
export function useOrders(params?: ListParams) {
  const paramsKey = [
    params?.limit ?? null,
    params?.offset ?? null,
    params?.search ?? null,
    params?.status ?? null,
  ];
  return useQuery({
    queryKey: ['orders', ...paramsKey],
    queryFn: () => orderApi.list(params).then(r => r.data),
  });
}

export function useOrder(id: string | null) {
  return useQuery({
    queryKey: ['order', id],
    queryFn: () => orderApi.get(id!).then(r => r.data.data ?? r.data),
    enabled: !!id,
  });
}

// 其他领域 (analytics, risk, finance, opportunity) 同理
```

**注意：** `params` 应来自 `usePagination` 或 `useMemo` 产生的稳定对象，避免每次 render 造成 queryKey 变化与重复请求。

**效果对比 — CustomerList 数据获取：**

```
当前:   8 个 useState + 1 个 useEffect + 30 行 loadCustomers 函数
改造后: const { data, isLoading, error, refetch } = useCustomers();
        1 行。loading/error/retry/cache/dedup 全自动。
```

### 1.2 URL 分页 Hook

**新建文件：`src/hooks/usePagination.ts`**

```typescript
import { useSearchParams } from 'react-router-dom';
import { useMemo } from 'react';

export function usePagination(defaultPageSize = 10) {
  const [searchParams, setSearchParams] = useSearchParams();

  const page = Number(searchParams.get('page')) || 1;
  const pageSize = Number(searchParams.get('pageSize')) || defaultPageSize;

  const apiParams = useMemo(() => ({
    limit: pageSize,
    offset: (page - 1) * pageSize,
  }), [page, pageSize]);

  const onChange = (p: number, ps: number) => {
    setSearchParams(prev => {
      const next = new URLSearchParams(prev);
      next.set('page', String(p));
      next.set('pageSize', String(ps));
      return next;
    });
  };

  return { page, pageSize, apiParams, onChange };
}
```

**UX 收益：**
- 分页状态存在 URL 里：`/quotes?page=2&pageSize=20`
- 刷新不丢页码
- 浏览器后退回到上一页
- 可以把分页链接发给同事

---

## Phase 2 — 通用列表页组件 (消灭代码重复)

### 2.1 统计卡片组件

**新建文件：`src/components/StatsRow.tsx`**

当前 4 个列表页和 3 个 Dashboard 都有顶部统计卡片行，结构完全一样但各自重写。

```tsx
import { Row, Col, Card, Statistic, Skeleton } from 'antd';
import type { ReactNode } from 'react';

interface StatCard {
  title: string;
  value: number | string;
  prefix?: ReactNode;
  suffix?: string;
  precision?: number;
  color?: string;
}

interface StatsRowProps {
  items: StatCard[];
  loading?: boolean;
}

export default function StatsRow({ items, loading }: StatsRowProps) {
  return (
    <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
      {items.map((item, i) => (
        <Col xs={12} sm={12} md={6} key={i}>
          {loading ? (
            <Card><Skeleton active paragraph={false} /></Card>
          ) : (
            <Card>
              <Statistic
                title={item.title}
                value={item.value}
                prefix={item.prefix}
                suffix={item.suffix}
                precision={item.precision}
                valueStyle={item.color ? { color: item.color } : undefined}
              />
            </Card>
          )}
        </Col>
      ))}
    </Row>
  );
}
```

**注意 `xs={12} sm={12} md={6}`：**
- 手机：每行 2 个卡片
- 平板：每行 2 个
- 桌面：每行 4 个

替代当前所有 `<Col span={6}>` 的硬编码。

### 2.2 统一错误/空状态组件

**新建文件：`src/components/PageStatus.tsx`**

```tsx
import { Alert, Button, Empty } from 'antd';
import { ReloadOutlined } from '@ant-design/icons';

// 错误状态 — 带重试按钮
export function ErrorAlert({ message, onRetry }: { message: string; onRetry: () => void }) {
  return (
    <Alert
      message="加载失败"
      description={message}
      type="error"
      showIcon
      style={{ marginBottom: 16 }}
      action={<Button size="small" icon={<ReloadOutlined />} onClick={onRetry}>重试</Button>}
    />
  );
}

// 空数据状态
export function EmptyState({ description = '暂无数据' }: { description?: string }) {
  return <Empty description={description} style={{ padding: 48 }} />;
}
```

当前只有 Home 和 CustomerList 有错误重试。改造后所有页面自动统一。

### 2.3 通用详情 Drawer

**新建文件：`src/components/DetailDrawer.tsx`**

```tsx
import { Drawer, Skeleton } from 'antd';
import type { ReactNode } from 'react';

interface DetailDrawerProps {
  title: string;
  open: boolean;
  onClose: () => void;
  loading: boolean;
  width?: number;
  children: ReactNode;
}

export default function DetailDrawer({ title, open, onClose, loading, width = 560, children }: DetailDrawerProps) {
  return (
    <Drawer title={title} open={open} onClose={onClose} width={width} destroyOnClose>
      {loading ? (
        <Skeleton active paragraph={{ rows: 10 }} />
      ) : (
        children
      )}
    </Drawer>
  );
}
```

**UX 变化：** 详情加载时显示骨架屏（内容形状占位），而非当前的空白 + 转圈。

### 2.4 通用列表页骨架

不做成强耦合的 `<ListPage>` 万能组件（过度抽象会失去灵活性），而是提供 **composable 的积木**，让每个页面用 3-5 个积木拼装：

```tsx
// 改造后的 CustomerList.tsx — 从 463 行 → ~120 行
import { useState } from 'react';
import { Card, Table, Tag, Button, Avatar, Form, Modal, message } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import { useCustomers, useCustomer, useCreateCustomer } from '@/hooks/useQueries';
import { usePagination } from '@/hooks/usePagination';
import StatsRow from '@/components/StatsRow';
import DetailDrawer from '@/components/DetailDrawer';
import { ErrorAlert } from '@/components/PageStatus';
import { CUSTOMER_STATUS, CUSTOMER_TIER_COLORS, statusTag } from '@/types/constants';
import type { Customer } from '@/types/models';

export default function CustomerList() {
  // 数据：1 行替代原来的 8 个 useState + 30 行 loadCustomers
  const { data, isLoading, error, refetch } = useCustomers();
  const items = data?.items ?? [];

  // 详情 Drawer
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const { data: detail, isLoading: detailLoading } = useCustomer(selectedId);

  // 新建
  const [createOpen, setCreateOpen] = useState(false);
  const [form] = Form.useForm();
  const createMut = useCreateCustomer();

  const handleCreate = async (values: any) => {
    try {
      await createMut.mutateAsync(values);
      message.success('客户创建成功');
      setCreateOpen(false);
      form.resetFields();
    } catch (err: any) {
      message.error('创建失败: ' + (err.response?.data?.detail || err.message));
    }
  };

  // 统计：直接从 items 派生，不需要额外 state
  const stats = [
    { title: '客户总数', value: items.length, suffix: '家' },
    { title: '已签约', value: items.filter(c => c.status === 'signed').length, color: '#52c41a' },
    { title: '跟进中', value: items.filter(c => ['following', 'negotiating'].includes(c.status)).length, color: '#1890ff' },
    { title: '战略客户 (S级)', value: items.filter(c => c.tier === 'S').length, color: '#ff5722' },
  ];

  const columns = [/* ...列定义，用 statusTag(CUSTOMER_STATUS, record.status) 替代硬编码 */];

  return (
    <div style={{ padding: 24 }}>
      <h1>客户管理</h1>
      {error && <ErrorAlert message={(error as Error).message} onRetry={refetch} />}
      <StatsRow items={stats} loading={isLoading} />
      <Card title="客户列表" extra={<Button type="primary" icon={<PlusOutlined />} onClick={() => setCreateOpen(true)}>新建客户</Button>}>
        <Table dataSource={items} columns={columns} rowKey="id" loading={isLoading}
          pagination={{ pageSize: 10 }} />
      </Card>
      <DetailDrawer title={detail?.name || '客户详情'} open={!!selectedId}
        onClose={() => setSelectedId(null)} loading={detailLoading}>
        {/* detail 内容 */}
      </DetailDrawer>
      <Modal title="新建客户" open={createOpen} onOk={() => form.submit()}
        onCancel={() => { setCreateOpen(false); form.resetFields(); }}
        confirmLoading={createMut.isPending}>
        <Form form={form} layout="vertical" onFinish={handleCreate}>
          {/* 表单字段 */}
        </Form>
      </Modal>
    </div>
  );
}
```

**变化总结：**

| 项目 | 改造前 | 改造后 |
|------|--------|--------|
| useState 数量 | 8 | 2 (selectedId, createOpen) |
| 手动 loading/error 管理 | 3 套 (list/detail/submit) | 0 (Query 自动管理) |
| 错误处理 | 自写 Alert | `<ErrorAlert>` 统一组件 |
| 统计卡片 | 自写 Row/Col/Card/Statistic | `<StatsRow>` |
| 详情 Drawer | 自写 Drawer + Spin | `<DetailDrawer>` 骨架屏 |
| 缓存 | 无 | 30s stale-while-revalidate |
| 响应式 | `span={6}` 固定 | `xs={12} md={6}` 自适应 |

---

## Phase 3 — 路由与导航改造

### 3.1 路由代码分割 (React.lazy)

**修改文件：`src/App.tsx`**

```tsx
import { lazy, Suspense } from 'react';
import { Skeleton } from 'antd';

// 按路由分割打包，首屏只加载当前页面 JS
const Home = lazy(() => import('./pages/dashboard/Home'));
const CustomerList = lazy(() => import('./pages/customers/CustomerList'));
const ProductList = lazy(() => import('./pages/products/ProductList'));
const QuoteList = lazy(() => import('./pages/quotes/QuoteList'));
const OrderList = lazy(() => import('./pages/orders/OrderList'));
const AnalyticsDashboard = lazy(() => import('./pages/analytics/AnalyticsDashboard'));
const RiskDashboard = lazy(() => import('./pages/risk/RiskDashboard'));
const FinanceDashboard = lazy(() => import('./pages/finance/FinanceDashboard'));
const OpportunityBoard = lazy(() => import('./pages/Sales/OpportunityBoard'));
const FunnelView = lazy(() => import('./pages/Sales/FunnelView'));
const PredictionView = lazy(() => import('./pages/Sales/PredictionView'));
const FieldOps = lazy(() => import('./pages/mobile/FieldOps'));

function PageSkeleton() {
  return <div style={{ padding: 24 }}><Skeleton active paragraph={{ rows: 12 }} /></div>;
}

// 路由定义外层包 Suspense
<Suspense fallback={<PageSkeleton />}>
  <Routes>
    {/* ...所有 Route 保持不变 */}
  </Routes>
</Suspense>
```

### 3.2 统一路由保护

当前 `<ProtectedRoute>` 只检查 localStorage token。`/` 路径未保护但显示 dashboard 数据。

**改造：**

```tsx
// 统一：/ 重定向到 /dashboard，/dashboard 受保护
<Route path="/" element={<Navigate to="/dashboard" replace />} />
<Route path="/dashboard" element={<ProtectedRoute><Home /></ProtectedRoute>} />
```

### 3.3 URL 驱动的筛选状态

在列表页利用 `useSearchParams` 将筛选条件同步到 URL。

**示例 — QuoteList 状态筛选：**

```tsx
const [searchParams, setSearchParams] = useSearchParams();
const statusFilter = searchParams.get('status') || undefined;

// 传给 API
const { data } = useQuotes({ ...apiParams, status: statusFilter });

// 筛选 UI
<Select
  value={statusFilter || 'all'}
  onChange={(v) => setSearchParams(prev => {
    const next = new URLSearchParams(prev);
    v === 'all' ? next.delete('status') : next.set('status', v);
    next.set('page', '1'); // 切筛选回第一页
    return next;
  })}
  style={{ width: 120 }}
>
  <Option value="all">全部</Option>
  {Object.entries(QUOTE_STATUS).map(([k, v]) => (
    <Option key={k} value={k}>{v.label}</Option>
  ))}
</Select>
```

**UX 结果：** `/quotes?status=pending&page=2` — 可分享、可收藏、后退恢复。

---

## Phase 4 — 各页面改造 (逐页执行)

### 改造优先级

按照用户使用频率和改造收益排序：

| 优先级 | 页面 | 行数 | 改造重点 |
|:---:|------|:---:|------|
| P0 | CustomerList | 463 | 完整模板：Query + StatsRow + DetailDrawer + ErrorAlert + 响应式 |
| P0 | QuoteList | 473 | 同上 + 版本对比保留 + PDF/分享保留 |
| P1 | OrderList | 264 | 同 CustomerList 模式 |
| P1 | ProductList | 204 | 同上 + 修复非功能按钮 |
| P1 | Home | 198 | Query 替代手动并行请求 + Skeleton |
| P2 | AnalyticsDashboard | 453 | 已有响应式，加 Query + ErrorAlert |
| P2 | OpportunityBoard | 208 | Query + mutation + 丢单 modal 保留 |
| P3 | RiskDashboard | 172 | Query + ErrorAlert |
| P3 | FinanceDashboard | 110 | Query + ErrorAlert |

### 每页改造 Checklist

对每个页面执行以下检查清单：

- [ ] 确保 queryKey 稳定（参数来自 useMemo/usePagination，避免重复请求）
- [ ] 枚举/状态值与后端模型一致（不新增前端自造值）
- [ ] 替换 `useState + useEffect + try/catch` → `useQuery` / `useMutation`
- [ ] 替换手写统计卡片 → `<StatsRow>`
- [ ] 替换手写 Drawer + Spin → `<DetailDrawer>` (骨架屏)
- [ ] 添加 `<ErrorAlert>` (当前只有 2/9 页面有)
- [ ] 所有 `<Col span={6}>` → `<Col xs={12} sm={12} md={6}>`
- [ ] 所有 `any` 类型 → 导入 `@/types/models` 的 interface
- [ ] 所有硬编码 statusColors/Labels → 导入 `@/types/constants`
- [ ] Table 添加 `locale={{ emptyText: <EmptyState /> }}`
- [ ] 移除 `diagnostic.log()` 调用（Query 的 devtools 替代）

### 各页面预估行数变化

| 页面 | 改造前 | 改造后 (预估) | 减少 |
|------|:---:|:---:|:---:|
| CustomerList | 463 | ~140 | -70% |
| QuoteList | 473 | ~180 | -62% |
| OrderList | 264 | ~100 | -62% |
| ProductList | 204 | ~90 | -56% |
| Home | 198 | ~80 | -60% |
| AnalyticsDashboard | 453 | ~350 | -23% |
| OpportunityBoard | 208 | ~130 | -37% |
| RiskDashboard | 172 | ~100 | -42% |
| FinanceDashboard | 110 | ~70 | -36% |
| **合计** | **2,545** | **~1,240** | **-51%** |

---

## Phase 5 — Layout 与全局体验

### 5.1 Ant Design ConfigProvider 主题

**修改文件：`src/App.tsx` 或 `src/main.tsx`**

当前全局主色 `#1976d2` 散落在 Layout.tsx 的内联样式里。改为主题配置：

```tsx
import { ConfigProvider } from 'antd';
import zhCN from 'antd/locale/zh_CN';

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
```

### 5.2 Layout 响应式

当前 sidebar 固定 220px，无折叠。在小屏幕上侧边栏占太多空间。

**改造方向：**
- 桌面 (>1024px)：显示完整 sidebar
- 平板 (768-1024px)：sidebar 折叠为 icon-only (64px)
- 手机 (<768px)：sidebar 变成 Drawer，点汉堡菜单展开

使用 Ant Design 的 `Layout.Sider` 组件 `collapsible` + `breakpoint` 替代当前手写的 div 布局：

```tsx
import { Layout as AntLayout } from 'antd';
const { Sider, Content } = AntLayout;

<Sider
  collapsible
  breakpoint="lg"
  collapsedWidth={64}
  onBreakpoint={(broken) => { /* 手机时用 Drawer */ }}
>
  <Menu items={menuItems} />
</Sider>
```

---

## 文件变更汇总

### 新增文件 (7 个)

| 文件 | 用途 | 预估行数 |
|------|------|:---:|
| `src/types/models.ts` | TypeScript 领域接口 | ~180 |
| `src/types/constants.ts` | 状态映射 + 格式化工具 | ~120 |
| `src/hooks/useQueries.ts` | TanStack Query 封装 | ~120 |
| `src/hooks/usePagination.ts` | URL 分页 hook | ~30 |
| `src/components/StatsRow.tsx` | 统计卡片行 | ~35 |
| `src/components/PageStatus.tsx` | 错误/空状态 | ~25 |
| `src/components/DetailDrawer.tsx` | 通用详情抽屉 | ~25 |

**新增合计：~535 行**

### 修改文件 (12 个)

| 文件 | 变更内容 |
|------|---------|
| `src/main.tsx` | 添加 QueryClientProvider + ConfigProvider |
| `src/App.tsx` | lazy import + Suspense + 路由整理 |
| `src/services/api.ts` | 给 API 函数添加泛型返回类型 |
| `src/components/layout/Layout.tsx` | 改用 Ant Layout.Sider + 响应式 |
| `src/pages/customers/CustomerList.tsx` | 全面改造 |
| `src/pages/products/ProductList.tsx` | 全面改造 |
| `src/pages/quotes/QuoteList.tsx` | 全面改造 |
| `src/pages/orders/OrderList.tsx` | 全面改造 |
| `src/pages/dashboard/Home.tsx` | Query 替代手动请求 |
| `src/pages/analytics/AnalyticsDashboard.tsx` | Query + ErrorAlert |
| `src/pages/risk/RiskDashboard.tsx` | Query + ErrorAlert |
| `src/pages/finance/FinanceDashboard.tsx` | Query + ErrorAlert |

### 不修改的文件

| 文件 | 原因 |
|------|------|
| `pages/auth/Login.tsx` | 已完善，无需改造 |
| `pages/quotes/QuoteShare.tsx` | 独立公开页，逻辑简单 |
| `pages/progress/Progress.tsx` | 静态页面，无 API 调用 |
| `pages/mobile/FieldOps.tsx` | 独立移动端页面，有 offline 逻辑，单独处理 |
| `pages/Sales/FunnelView.tsx` | 78 行，轻量，收益低 |
| `pages/Sales/PredictionView.tsx` | 73 行，轻量，收益低 |

---

## 执行顺序与依赖关系

```
Phase 0 (基础设施)
  ├── 0.1 安装 TanStack Query
  ├── 0.2 创建 types/models.ts + types/constants.ts
  └── 0.3 给 api.ts 加类型
         │
Phase 1 (Hooks 层)        ← 依赖 Phase 0
  ├── 1.1 hooks/useQueries.ts
  └── 1.2 hooks/usePagination.ts
         │
Phase 2 (通用组件)         ← 依赖 Phase 0
  ├── 2.1 components/StatsRow.tsx
  ├── 2.2 components/PageStatus.tsx
  └── 2.3 components/DetailDrawer.tsx
         │
Phase 3 (路由改造)         ← 可与 Phase 1-2 并行
  ├── 3.1 App.tsx lazy + Suspense
  ├── 3.2 路由保护统一
  └── 3.3 URL 驱动筛选
         │
Phase 4 (逐页改造)         ← 依赖 Phase 1 + 2
  ├── P0: CustomerList, QuoteList
  ├── P1: OrderList, ProductList, Home
  ├── P2: AnalyticsDashboard, OpportunityBoard
  └── P3: RiskDashboard, FinanceDashboard
         │
Phase 5 (全局体验)         ← 可独立执行
  ├── 5.1 ConfigProvider 主题
  └── 5.2 Layout 响应式
```

**Phase 0-2 无破坏性：** 只新增文件，不改现有代码，可以渐进式应用。

**Phase 4 是逐页替换：** 每改一个页面就可以验证，不需要一次性全改。

---

## 验收标准

改造完成后应满足：

- [ ] 所有 9 个数据页面都有用户可见的错误提示和重试按钮
- [ ] 页面间切换时已访问过的数据秒显（缓存命中），后台静默刷新
- [ ] 所有统计卡片在手机端（<768px）显示为每行 2 个
- [ ] 分页和筛选状态在 URL 中，刷新不丢失
- [ ] 前端枚举与后端 schema 全对齐（无 `critical`/`dismissed` 等虚构值）
- [ ] 列表页 queryKey 稳定，切换不产生重复请求抖动
- [ ] `any` 类型使用 < 10 处（目前 ~120 处）
- [ ] 无硬编码颜色/标签映射散落在页面组件中
- [ ] 加载中显示骨架屏而非空白 + 转圈
- [ ] `npm run type-check` 零错误
- [ ] 新增依赖仅 `@tanstack/react-query` 一个
