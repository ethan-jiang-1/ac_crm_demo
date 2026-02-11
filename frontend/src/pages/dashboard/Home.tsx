import { useMemo } from 'react';
import { Card, Row, Col, List, Tag } from 'antd';
import {
  DollarOutlined,
  FileTextOutlined,
  ShoppingOutlined,
  UserOutlined,
} from '@ant-design/icons';
import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import StatsRow from '@/components/StatsRow';
import PageHeader from '@/components/PageHeader';
import { ErrorAlert } from '@/components/PageStatus';
import { analyticsApi, customerApi, orderApi, productApi } from '@/services/api';
import DiagnosticPanel from '@/components/DiagnosticPanel';
import { DASHBOARD_KPI_COLORS } from '@/types/constants';
import { getErrorMessage } from '@/utils/errors';
import { unwrapApi } from '@/utils/api';

// TRACE: FE-MODERN-001

interface KeyMetrics {
  total_revenue?: number;
  total_orders?: number;
  conversion_rate?: number;
  average_deal_size?: number;
  pipeline_value?: number;
}

interface InsightItem {
  type?: string;
  title?: string;
  summary?: string;
  level?: string;
}

interface DashboardSummaryResponse {
  period?: {
    start_date?: string;
    end_date?: string;
  };
  key_metrics?: KeyMetrics;
  insights?: InsightItem[];
}

interface DashboardSummary {
  counts: {
    customers: number;
    products: number;
    orders: number;
  };
  metrics: KeyMetrics;
  insights: InsightItem[];
  period?: DashboardSummaryResponse['period'];
  errors: string[];
}

const emptySummary: DashboardSummary = {
  counts: {
    customers: 0,
    products: 0,
    orders: 0,
  },
  metrics: {},
  insights: [],
  period: undefined,
  errors: [],
};

const resolveTotal = (payload?: { data?: { total?: number; items?: unknown[] } }) => {
  if (!payload?.data) return 0;
  if (typeof payload.data.total === 'number') return payload.data.total;
  if (Array.isArray(payload.data.items)) return payload.data.items.length;
  return 0;
};

const toNumber = (value: unknown) =>
  typeof value === 'number' && !Number.isNaN(value) ? value : undefined;

const formatDate = (value?: string) => {
  if (!value) return '';
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return '';
  return date.toLocaleDateString('zh-CN');
};

const insightColors: Record<string, string> = {
  anomaly: 'red',
  opportunity: 'green',
  risk: 'orange',
  info: 'blue',
};

export default function Home() {
  const { data, isLoading, error, refetch } = useQuery({
    queryKey: ['dashboard-summary'],
    queryFn: async (): Promise<DashboardSummary> => {
      const results = await Promise.allSettled([
        customerApi.list({ limit: 1, offset: 0 }),
        productApi.list({ limit: 1, offset: 0 }),
        orderApi.list({ limit: 1, offset: 0 }),
        analyticsApi.getDashboard(),
      ]);

      const errors: string[] = [];

      const customersRes = results[0];
      const productsRes = results[1];
      const ordersRes = results[2];
      const analyticsRes = results[3];

      const counts = {
        customers: customersRes.status === 'fulfilled' ? resolveTotal(customersRes.value) : 0,
        products: productsRes.status === 'fulfilled' ? resolveTotal(productsRes.value) : 0,
        orders: ordersRes.status === 'fulfilled' ? resolveTotal(ordersRes.value) : 0,
      };

      if (customersRes.status === 'rejected') errors.push('客户');
      if (productsRes.status === 'rejected') errors.push('产品');
      if (ordersRes.status === 'rejected') errors.push('订单');

      let analytics: DashboardSummaryResponse | null = null;
      if (analyticsRes.status === 'fulfilled') {
        analytics = unwrapApi<DashboardSummaryResponse>(analyticsRes.value);
      } else {
        errors.push('经营指标');
      }

      return {
        counts,
        metrics: analytics?.key_metrics ?? {},
        insights: Array.isArray(analytics?.insights) ? analytics?.insights : [],
        period: analytics?.period,
        errors,
      };
    },
  });

  const summary = data || emptySummary;
  const metrics = summary.metrics;

  const businessItems = useMemo(() => {
    const revenue = toNumber(metrics.total_revenue);
    const pipeline = toNumber(metrics.pipeline_value);
    const conversion = toNumber(metrics.conversion_rate);
    const avgDeal = toNumber(metrics.average_deal_size);

    return [
      {
        title: '近30天签约额',
        value: revenue ?? '-',
        prefix: revenue !== undefined ? '¥' : undefined,
        precision: 0,
        color: DASHBOARD_KPI_COLORS.primary,
      },
      {
        title: '当前漏斗金额',
        value: pipeline ?? '-',
        prefix: pipeline !== undefined ? '¥' : undefined,
        precision: 0,
        color: DASHBOARD_KPI_COLORS.purple,
      },
      {
        title: '整体转化率',
        value: conversion ?? '-',
        suffix: conversion !== undefined ? '%' : undefined,
        precision: 2,
        color: DASHBOARD_KPI_COLORS.success,
      },
      {
        title: '平均客单价',
        value: avgDeal ?? '-',
        prefix: avgDeal !== undefined ? '¥' : undefined,
        precision: 0,
        color: DASHBOARD_KPI_COLORS.warning,
      },
    ];
  }, [metrics]);

  const scaleItems = useMemo(() => {
    const recentOrders = toNumber(metrics.total_orders);
    return [
      {
        title: '客户总数',
        value: summary.counts.customers,
        suffix: summary.counts.customers ? '家' : undefined,
        prefix: <UserOutlined />,
        color: DASHBOARD_KPI_COLORS.primary,
      },
      {
        title: '产品数量',
        value: summary.counts.products,
        suffix: summary.counts.products ? '项' : undefined,
        prefix: <ShoppingOutlined />,
        color: DASHBOARD_KPI_COLORS.success,
      },
      {
        title: '累计订单',
        value: summary.counts.orders,
        suffix: summary.counts.orders ? '单' : undefined,
        prefix: <FileTextOutlined />,
        color: DASHBOARD_KPI_COLORS.warning,
      },
      {
        title: '近30天订单',
        value: recentOrders ?? '-',
        suffix: recentOrders !== undefined ? '单' : undefined,
        prefix: <DollarOutlined />,
        color: DASHBOARD_KPI_COLORS.purple,
      },
    ];
  }, [metrics.total_orders, summary.counts]);

  const errorMessage = useMemo(() => {
    const messages: string[] = [];
    if (error) {
      messages.push(getErrorMessage(error, '加载失败'));
    }
    if (summary.errors.length) {
      messages.push(`部分指标加载失败：${summary.errors.join('、')}`);
    }
    return messages.join('，');
  }, [error, summary.errors]);

  const periodStart = formatDate(summary.period?.start_date);
  const periodEnd = formatDate(summary.period?.end_date);
  const periodText = periodStart && periodEnd ? `${periodStart} ~ ${periodEnd}` : '近30天';
  const insightList = summary.insights.length
    ? summary.insights
    : [{ type: 'info', title: '暂无洞察', summary: '当前周期未生成洞察', level: 'info' }];

  return (
    <div style={{ padding: 24 }}>
      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <PageHeader
        title="经营总览"
        subtitle="核心经营指标与资产规模实时对齐"
        meta={`统计周期: ${periodText}`}
      />

      <DiagnosticPanel />

      <StatsRow items={businessItems} loading={isLoading} />
      <StatsRow items={scaleItems} loading={isLoading} />

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col xs={24} lg={12}>
          <Card title="AI洞察" size="small">
            <List
              dataSource={insightList}
              renderItem={(item: InsightItem) => (
                <List.Item>
                  <div style={{ width: '100%' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <span style={{ fontWeight: 600 }}>{item.title || '洞察'}</span>
                      <Tag color={insightColors[item.type || 'info'] || 'default'}>
                        {item.type || 'info'}
                      </Tag>
                    </div>
                    <div style={{ color: '#666', fontSize: 13, marginTop: 4 }}>
                      {item.summary || '暂无详细描述'}
                    </div>
                  </div>
                </List.Item>
              )}
            />
          </Card>
        </Col>
        <Col xs={24} lg={12}>
          <Card title="指标口径" size="small">
            <ul style={{ margin: 0, paddingLeft: 18, color: '#555' }}>
              <li>近30天签约额：统计周期内已完成订单总额。</li>
              <li>当前漏斗金额：进行中报价 + 进行中订单的总金额。</li>
              <li>整体转化率：统计周期内完成订单数 / 新增客户数。</li>
              <li>平均客单价：统计周期内订单平均金额。</li>
            </ul>
          </Card>
        </Col>
      </Row>

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col xs={24} md={8}>
          <Link to="/customers">
            <Card hoverable>
              <h3>客户管理</h3>
              <p style={{ color: '#666' }}>查看客户列表、客户画像、跟进记录</p>
            </Card>
          </Link>
        </Col>
        <Col xs={24} md={8}>
          <Link to="/products">
            <Card hoverable>
              <h3>产品管理</h3>
              <p style={{ color: '#666' }}>管理产品目录、分类、定价</p>
            </Card>
          </Link>
        </Col>
        <Col xs={24} md={8}>
          <Link to="/analytics">
            <Card hoverable>
              <h3>数据分析</h3>
              <p style={{ color: '#666' }}>销售漏斗、客户分析、报表导出</p>
            </Card>
          </Link>
        </Col>
      </Row>
    </div>
  );
}
