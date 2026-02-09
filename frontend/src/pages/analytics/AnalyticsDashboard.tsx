// GOAL/TRACE: GOAL-REPT-001 | VS-REPT-001 | US-REPT-001,US-REPT-002 | SC-REPT-001
import { useMemo } from 'react';
import { Card, Row, Col, Statistic, Table, Tag, Button, Space, Progress, Spin, List } from 'antd';
import {
  TeamOutlined,
  DownloadOutlined,
  ReloadOutlined,
  RiseOutlined,
  FallOutlined,
} from '@ant-design/icons';
import { useQuery } from '@tanstack/react-query';
import { analyticsApi } from '@/services/api';
import { EmptyState, ErrorAlert } from '@/components/PageStatus';
import PageHeader from '@/components/PageHeader';

// TRACE: FE-MODERN-001

const statusColors: Record<string, string> = {
  leads: 'blue', followed: 'cyan', quoted: 'geekblue',
  accepted: 'purple', ordered: 'orange', completed: 'green',
};

interface ExecutiveMetric {
  current?: number;
  mom_change?: number;
  yoy_change?: number;
}

interface ExecutiveKpis {
  signed_amount?: ExecutiveMetric;
  collected_amount?: ExecutiveMetric;
  gross_margin?: ExecutiveMetric;
  new_customers?: ExecutiveMetric;
}

interface InsightItem {
  type?: string;
  title?: string;
  summary?: string;
  level?: string;
}

interface FunnelStage {
  name?: string;
  stage?: string;
  count?: number;
  conversion_rate?: number;
}

interface ProductPerformance {
  id?: string;
  name?: string;
  revenue?: number;
  order_count?: number;
  trend?: number;
}

interface LeaderboardEntry {
  sales_id?: string;
  sales_name?: string;
  signed_amount?: number;
  collected_amount?: number;
  yoy_growth_rate?: number;
}

interface SalesLeaderboard {
  signed_rank?: LeaderboardEntry[];
  collected_rank?: LeaderboardEntry[];
  improvement_rank?: LeaderboardEntry[];
}

interface AbilityDimension {
  label: string;
  value: number;
}

interface SalesAbility {
  dimensions?: AbilityDimension[];
}

interface CustomerDistribution {
  total?: number;
  active?: number;
  new_this_month?: number;
  by_tier?: Record<string, number>;
  tier_s?: number;
  tier_a?: number;
  tier_b?: number;
  tier_c?: number;
}

interface DashboardResponse {
  funnel?: FunnelStage[];
  executive_kpis?: ExecutiveKpis;
  insights?: InsightItem[];
}

const unwrap = <T,>(payload: any): T => payload?.data?.data ?? payload?.data ?? payload;

export default function AnalyticsDashboard() {
  const dashboardQuery = useQuery({
    queryKey: ['analytics-dashboard'],
    queryFn: () => analyticsApi.getDashboard().then(unwrap<DashboardResponse>),
  });

  const customerDistQuery = useQuery({
    queryKey: ['analytics-customer-dist'],
    queryFn: () => analyticsApi.getCustomerDistribution().then(unwrap<CustomerDistribution>),
  });

  const productPerfQuery = useQuery({
    queryKey: ['analytics-product-performance'],
    queryFn: () => analyticsApi.getProductPerformance().then(unwrap<any>),
  });

  const leaderboardQuery = useQuery({
    queryKey: ['analytics-sales-leaderboard'],
    queryFn: () => analyticsApi.getSalesLeaderboard().then(unwrap<SalesLeaderboard>),
  });

  const abilityQuery = useQuery({
    queryKey: ['analytics-sales-ability'],
    queryFn: () => analyticsApi.getSalesAbility().then(unwrap<SalesAbility>),
  });

  const isLoading = [dashboardQuery, customerDistQuery, productPerfQuery, leaderboardQuery, abilityQuery]
    .some(query => query.isLoading);
  const isFetching = [dashboardQuery, customerDistQuery, productPerfQuery, leaderboardQuery, abilityQuery]
    .some(query => query.isFetching);

  const error = dashboardQuery.error || customerDistQuery.error || productPerfQuery.error || leaderboardQuery.error || abilityQuery.error;
  const errorMessage = error
    ? (error as any)?.response?.data?.detail || (error as Error).message || '加载分析数据失败'
    : '';

  const dashboard = dashboardQuery.data || {};
  const funnel = dashboard.funnel || [];
  const executive = dashboard.executive_kpis || {};
  const insights = Array.isArray(dashboard.insights) ? dashboard.insights : [];
  const insightList = insights.length ? insights : [
    { type: 'info', title: 'AI洞察', summary: '暂无洞察数据', level: 'info' },
  ];

  const customerDist = customerDistQuery.data || null;

  const productPerf = useMemo(() => {
    const data = productPerfQuery.data;
    if (!data) return [] as ProductPerformance[];
    if (Array.isArray(data)) return data as ProductPerformance[];
    if (Array.isArray(data?.items)) return data.items as ProductPerformance[];
    return [] as ProductPerformance[];
  }, [productPerfQuery.data]);

  const leaderboard = leaderboardQuery.data || {};
  const signedRank = leaderboard.signed_rank || [];
  const collectedRank = leaderboard.collected_rank || [];
  const improvementRank = leaderboard.improvement_rank || [];

  const abilityDimensions = abilityQuery.data?.dimensions || [];

  const handleRefresh = async () => {
    await Promise.all([
      dashboardQuery.refetch(),
      customerDistQuery.refetch(),
      productPerfQuery.refetch(),
      leaderboardQuery.refetch(),
      abilityQuery.refetch(),
    ]);
  };

  const funnelColumns = [
    {
      title: '阶段',
      dataIndex: 'name',
      key: 'name',
      render: (text: string, record: FunnelStage) => (
        <Tag color={statusColors[record.stage || ''] || 'default'}>{text}</Tag>
      ),
    },
    {
      title: '数量',
      dataIndex: 'count',
      key: 'count',
    },
    {
      title: '转化率',
      dataIndex: 'conversion_rate',
      key: 'conversion_rate',
      render: (rate: number) => (
        <Progress
          percent={Math.round(rate || 0)}
          size="small"
          strokeColor={(rate || 0) >= 50 ? '#52c41a' : (rate || 0) >= 20 ? '#faad14' : '#ff4d4f'}
        />
      ),
    },
  ];

  const tierColors: Record<string, string> = { S: '#ff5722', A: '#ff9800', B: '#2196f3', C: '#9e9e9e' };

  const productColumns = [
    { title: '产品', dataIndex: 'name', key: 'name', ellipsis: true },
    { title: '销售额', dataIndex: 'revenue', key: 'revenue',
      render: (v: number) => v ? `¥${v.toLocaleString()}` : '-' },
    { title: '订单数', dataIndex: 'order_count', key: 'orders' },
    { title: '趋势', dataIndex: 'trend', key: 'trend',
      render: (v: number) => v ? (
        <span style={{ color: v > 0 ? '#52c41a' : '#ff4d4f' }}>
          {v > 0 ? <RiseOutlined /> : <FallOutlined />} {Math.abs(v)}%
        </span>
      ) : '-' },
  ];

  const insightColors: Record<string, string> = {
    anomaly: 'red',
    opportunity: 'green',
    risk: 'orange',
    info: 'blue',
  };

  const renderDelta = (label: string, value?: number) => {
    const numeric = Number(value || 0);
    const up = numeric >= 0;
    const color = up ? '#52c41a' : '#ff4d4f';
    return (
      <span style={{ color, fontSize: 12 }}>
        {up ? <RiseOutlined /> : <FallOutlined />} {label} {Math.abs(numeric)}%
      </span>
    );
  };

  const leaderboardColumns = [
    {
      title: '排名',
      key: 'rank',
      width: 60,
      render: (_: any, __: any, index: number) => index + 1,
    },
    {
      title: '销售',
      dataIndex: 'sales_name',
      key: 'sales_name',
      ellipsis: true,
    },
    {
      title: '签约额',
      dataIndex: 'signed_amount',
      key: 'signed_amount',
      render: (v: number) => `¥${(v || 0).toLocaleString()}`,
    },
    {
      title: '同比',
      dataIndex: 'yoy_growth_rate',
      key: 'yoy_growth_rate',
      render: (v: number) => renderDelta('同比', v),
    },
  ];

  const collectionColumns = [
    {
      title: '排名',
      key: 'rank',
      width: 60,
      render: (_: any, __: any, index: number) => index + 1,
    },
    {
      title: '销售',
      dataIndex: 'sales_name',
      key: 'sales_name',
      ellipsis: true,
    },
    {
      title: '回款额',
      dataIndex: 'collected_amount',
      key: 'collected_amount',
      render: (v: number) => `¥${(v || 0).toLocaleString()}`,
    },
    {
      title: '同比',
      dataIndex: 'yoy_growth_rate',
      key: 'yoy_growth_rate',
      render: (v: number) => renderDelta('同比', v),
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <PageHeader
        title="数据分析"
        subtitle="销售漏斗、客户分布与业绩洞察"
        actions={(
          <Space>
            <Button icon={<DownloadOutlined />} onClick={() => window.open('/api/v1/analytics/reports/sales?format=csv')}>
              导出报表
            </Button>
            <Button icon={<ReloadOutlined />} loading={isFetching} onClick={handleRefresh}>
              刷新
            </Button>
          </Space>
        )}
      />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={handleRefresh} />
      )}

      <Spin spinning={isLoading}>
        {/* Executive KPIs */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={12} sm={12} md={6}>
            <Card size="small">
              <Statistic
                title="本月签约额"
                value={executive?.signed_amount?.current || 0}
                prefix="¥"
                precision={0}
                valueStyle={{ color: '#1890ff' }}
              />
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                {renderDelta('环比', executive?.signed_amount?.mom_change)}
                {renderDelta('同比', executive?.signed_amount?.yoy_change)}
              </div>
            </Card>
          </Col>
          <Col xs={12} sm={12} md={6}>
            <Card size="small">
              <Statistic
                title="本月回款额"
                value={executive?.collected_amount?.current || 0}
                prefix="¥"
                precision={0}
                valueStyle={{ color: '#52c41a' }}
              />
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                {renderDelta('环比', executive?.collected_amount?.mom_change)}
                {renderDelta('同比', executive?.collected_amount?.yoy_change)}
              </div>
            </Card>
          </Col>
          <Col xs={12} sm={12} md={6}>
            <Card size="small">
              <Statistic
                title="本月毛利"
                value={executive?.gross_margin?.current || 0}
                prefix="¥"
                precision={0}
                valueStyle={{ color: '#faad14' }}
              />
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                {renderDelta('环比', executive?.gross_margin?.mom_change)}
                {renderDelta('同比', executive?.gross_margin?.yoy_change)}
              </div>
            </Card>
          </Col>
          <Col xs={12} sm={12} md={6}>
            <Card size="small">
              <Statistic
                title="新增客户数"
                value={executive?.new_customers?.current || 0}
                valueStyle={{ color: '#722ed1' }}
              />
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                {renderDelta('环比', executive?.new_customers?.mom_change)}
                {renderDelta('同比', executive?.new_customers?.yoy_change)}
              </div>
            </Card>
          </Col>
        </Row>

        {/* AI Insights + Leaderboard */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={24} lg={12}>
            <Card title="AI业务洞察" size="small">
              <List
                dataSource={insightList}
                renderItem={(item: InsightItem) => (
                  <List.Item>
                    <div style={{ width: '100%' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                        <span style={{ fontWeight: 600 }}>{item.title}</span>
                        <Tag color={insightColors[item.type || 'info'] || 'default'}>
                          {item.type}
                        </Tag>
                      </div>
                      <div style={{ color: '#666', fontSize: 13 }}>{item.summary}</div>
                    </div>
                  </List.Item>
                )}
              />
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card title="销售业绩排行榜" size="small">
              <Table
                columns={leaderboardColumns}
                dataSource={signedRank}
                rowKey="sales_id"
                pagination={{ pageSize: 5 }}
                size="small"
                scroll={{ x: 600 }}
                locale={{ emptyText: <EmptyState description="暂无排行" /> }}
              />
            </Card>
          </Col>
        </Row>

        {/* Collections + Ability */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={24} lg={12}>
            <Card title="回款排行" size="small">
              <Table
                columns={collectionColumns}
                dataSource={collectedRank}
                rowKey="sales_id"
                pagination={{ pageSize: 5 }}
                size="small"
                scroll={{ x: 600 }}
                locale={{ emptyText: <EmptyState description="暂无排行" /> }}
              />
            </Card>
            <Card title="同比进步榜" size="small" style={{ marginTop: 16 }}>
              <Table
                columns={leaderboardColumns}
                dataSource={improvementRank}
                rowKey="sales_id"
                pagination={{ pageSize: 5 }}
                size="small"
                scroll={{ x: 600 }}
                locale={{ emptyText: <EmptyState description="暂无排行" /> }}
              />
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card title="销售能力雷达图" size="small">
              <RadarChart data={abilityDimensions} />
              <div style={{ marginTop: 8 }}>
                {abilityDimensions.length ? abilityDimensions.map((item) => (
                  <div key={item.label} style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12 }}>
                    <span>{item.label}</span>
                    <span>{item.value}%</span>
                  </div>
                )) : (
                  <div style={{ color: '#999' }}>暂无数据</div>
                )}
              </div>
            </Card>
          </Col>
        </Row>

        {/* Funnel + Customer Distribution */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={24} lg={12}>
            <Card title="销售漏斗" size="small">
              <Table
                columns={funnelColumns}
                dataSource={funnel}
                rowKey="stage"
                pagination={false}
                size="small"
                locale={{ emptyText: <EmptyState description="暂无漏斗数据" /> }}
              />
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card title="客户分布" size="small" extra={<TeamOutlined />}>
              {customerDist ? (
                <>
                  <Row gutter={16} style={{ marginBottom: 16 }}>
                    {['S', 'A', 'B', 'C'].map(tier => (
                      <Col xs={12} sm={6} key={tier}>
                        <div style={{ textAlign: 'center' }}>
                          <div style={{ fontSize: 28, fontWeight: 700, color: tierColors[tier] }}>
                            {customerDist.by_tier?.[tier]
                              || customerDist[`tier_${tier.toLowerCase()}` as 'tier_s' | 'tier_a' | 'tier_b' | 'tier_c']
                              || 0}
                          </div>
                          <div style={{ fontSize: 12, color: '#666' }}>{tier}级客户</div>
                        </div>
                      </Col>
                    ))}
                  </Row>
                  <div style={{ fontSize: 13, color: '#666' }}>
                    总客户: {customerDist.total || '-'} |
                    活跃: {customerDist.active || '-'} |
                    新增(本月): {customerDist.new_this_month || '-'}
                  </div>
                </>
              ) : <div style={{ textAlign: 'center', color: '#999', padding: 40 }}>暂无数据</div>}
            </Card>
          </Col>
        </Row>

        {/* Product Performance */}
        <Card title="产品销售表现" size="small">
          <Table
            columns={productColumns}
            dataSource={productPerf}
            rowKey="id"
            size="small"
            pagination={{ pageSize: 8 }}
            locale={{ emptyText: <EmptyState description="暂无产品销售数据" /> }}
          />
        </Card>
      </Spin>
    </div>
  );
}

function RadarChart({ data }: { data: Array<{ label: string; value: number }> }) {
  const size = 220;
  const center = size / 2;
  const radius = size / 2 - 30;
  const safeData = data.length ? data : [
    { label: '拓客能力', value: 0 },
    { label: '转化率', value: 0 },
    { label: '客单价', value: 0 },
    { label: '回款率', value: 0 },
  ];

  const angleStep = (Math.PI * 2) / safeData.length;

  const axisPoints = safeData.map((_, index) => {
    const angle = -Math.PI / 2 + angleStep * index;
    return [
      center + radius * Math.cos(angle),
      center + radius * Math.sin(angle),
    ];
  });

  const scorePoints = safeData.map((item, index) => {
    const angle = -Math.PI / 2 + angleStep * index;
    const r = radius * (Math.min(100, Math.max(0, item.value)) / 100);
    return [
      center + r * Math.cos(angle),
      center + r * Math.sin(angle),
    ];
  });

  const polygonPoints = scorePoints.map(point => point.join(',')).join(' ');

  return (
    <svg viewBox={`0 0 ${size} ${size}`} style={{ width: '100%', maxWidth: size }}>
      <polygon
        points={axisPoints.map(point => point.join(',')).join(' ')}
        fill="none"
        stroke="#d9d9d9"
      />
      {axisPoints.map((point, index) => (
        <line
          key={`axis-${index}`}
          x1={center}
          y1={center}
          x2={point[0]}
          y2={point[1]}
          stroke="#d9d9d9"
        />
      ))}
      <polygon points={polygonPoints} fill="rgba(24, 144, 255, 0.2)" stroke="#1890ff" />
      {safeData.map((item, index) => {
        const angle = -Math.PI / 2 + angleStep * index;
        const labelRadius = radius + 12;
        const x = center + labelRadius * Math.cos(angle);
        const y = center + labelRadius * Math.sin(angle);
        return (
          <text
            key={item.label}
            x={x}
            y={y}
            textAnchor="middle"
            dominantBaseline="central"
            style={{ fontSize: 12, fill: '#666' }}
          >
            {item.label}
          </text>
        );
      })}
    </svg>
  );
}
