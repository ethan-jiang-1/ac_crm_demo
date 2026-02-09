import { useMemo } from 'react';
import { Button, Card, Col, Progress, Row, Space, Spin, Table, Tag, message } from 'antd';
import { CheckCircleOutlined, ReloadOutlined, WarningOutlined } from '@ant-design/icons';
import { useMutation, useQuery } from '@tanstack/react-query';
import StatsRow from '../../components/StatsRow';
import { EmptyState, ErrorAlert } from '../../components/PageStatus';
import { riskApi } from '../../services/api';
import { HEALTH_LEVEL, RISK_ALERT_LEVEL, RISK_ALERT_STATUS, statusTag } from '../../types/constants';
import type {
  RiskAlert,
  RiskAlertDashboard,
  RiskDetectionResult,
  RiskHealthScore,
  RiskHealthSummary,
} from '../../types/models';

// TRACE: FE-MODERN-001

const unwrap = <T,>(payload: any): T => payload?.data?.data ?? payload?.data ?? payload;

const resolveList = <T,>(payload: any): T[] => {
  if (!payload) return [];
  if (Array.isArray(payload)) return payload as T[];
  if (Array.isArray(payload.items)) return payload.items as T[];
  if (Array.isArray(payload.data)) return payload.data as T[];
  return [];
};

export default function RiskDashboard() {
  const summaryQuery = useQuery({
    queryKey: ['risk-summary'],
    queryFn: () => riskApi.getHealthSummary().then(unwrap<RiskHealthSummary>),
  });

  const dashboardQuery = useQuery({
    queryKey: ['risk-alert-dashboard'],
    queryFn: () => riskApi.getAlertDashboard().then(unwrap<RiskAlertDashboard>),
  });

  const alertsQuery = useQuery({
    queryKey: ['risk-alerts', 20],
    queryFn: () => riskApi.getAlerts({ limit: 20 }).then(unwrap<RiskAlert[] | { items: RiskAlert[] }>),
  });

  const atRiskQuery = useQuery({
    queryKey: ['risk-at-risk', 10],
    queryFn: () => riskApi.getAtRisk({ limit: 10 }).then(unwrap<RiskHealthScore[] | { items: RiskHealthScore[] }>),
  });

  const runDetectionMutation = useMutation({
    mutationFn: () => riskApi.runDetection().then(unwrap<RiskDetectionResult>),
  });

  const acknowledgeMutation = useMutation({
    mutationFn: (id: string) => riskApi.acknowledgeAlert(id).then(unwrap<RiskAlert>),
  });

  const resolveMutation = useMutation({
    mutationFn: (id: string) => riskApi.resolveAlert(id).then(unwrap<RiskAlert>),
  });

  const queries = [summaryQuery, dashboardQuery, alertsQuery, atRiskQuery];
  const isLoading = queries.some((q) => q.isLoading);
  const isFetching = queries.some((q) => q.isFetching);
  const error = summaryQuery.error || dashboardQuery.error || alertsQuery.error || atRiskQuery.error;
  const errorMessage = error
    ? (error as any)?.response?.data?.detail || (error as Error).message || '加载风控数据失败'
    : '';

  const handleRefresh = async () => {
    await Promise.all(queries.map((q) => q.refetch()));
  };

  const handleRunDetection = async () => {
    try {
      const data = await runDetectionMutation.mutateAsync();
      message.success(`检测完成: 新增 ${data?.total_created || 0} 条预警`);
      await handleRefresh();
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '风险检测失败');
    }
  };

  const handleAcknowledge = async (id: string) => {
    try {
      await acknowledgeMutation.mutateAsync(id);
      message.success('已确认');
      await handleRefresh();
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '操作失败');
    }
  };

  const handleResolve = async (id: string) => {
    try {
      await resolveMutation.mutateAsync(id);
      message.success('已解决');
      await handleRefresh();
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '操作失败');
    }
  };

  const summary = summaryQuery.data;
  const dashboard = dashboardQuery.data;
  const alerts = useMemo(() => resolveList<RiskAlert>(alertsQuery.data), [alertsQuery.data]);
  const atRisk = useMemo(() => resolveList<RiskHealthScore>(atRiskQuery.data), [atRiskQuery.data]);

  const dist = summary?.distribution || {};
  const activeAlerts = dashboard?.by_status?.active || 0;
  const highAlerts = dashboard?.by_level?.high || 0;
  const recent24h = dashboard?.recent_24h || 0;
  const avgScoreValue = typeof summary?.average_score === 'number' ? summary.average_score : null;
  const asOf = dashboard?.as_of || summary?.as_of;

  const stats = [
    {
      title: '活跃预警',
      value: activeAlerts,
      color: activeAlerts > 0 ? '#ff4d4f' : '#52c41a',
    },
    {
      title: '高风险预警',
      value: highAlerts,
      color: highAlerts > 0 ? '#ff4d4f' : undefined,
    },
    {
      title: '近24h新增',
      value: recent24h,
    },
    {
      title: '平均健康分',
      value: avgScoreValue ?? '-',
      suffix: '/ 100',
      precision: avgScoreValue !== null ? 1 : 0,
    },
  ];

  const alertColumns = [
    {
      title: '标题',
      dataIndex: 'title',
      key: 'title',
      ellipsis: true,
      render: (v: string) => v || '-',
    },
    {
      title: '级别',
      dataIndex: 'alert_level',
      key: 'level',
      render: (v?: string) => {
        const meta = v && v in RISK_ALERT_LEVEL
          ? statusTag(RISK_ALERT_LEVEL, v as keyof typeof RISK_ALERT_LEVEL)
          : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (v?: string) => {
        const meta = v && v in RISK_ALERT_STATUS
          ? statusTag(RISK_ALERT_STATUS, v as keyof typeof RISK_ALERT_STATUS)
          : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '客户',
      dataIndex: 'customer_id',
      key: 'customer',
      ellipsis: true,
      render: (v: string) => v || '-',
    },
    {
      title: '时间',
      dataIndex: 'created_at',
      key: 'time',
      render: (v: string) => (v ? new Date(v).toLocaleDateString('zh-CN') : '-'),
    },
    {
      title: '操作',
      key: 'action',
      render: (_: any, r: RiskAlert) => (
        <Space size="small">
          {r.status === 'active' && (
            <Button
              size="small"
              loading={acknowledgeMutation.isPending}
              onClick={() => handleAcknowledge(r.id)}
            >
              确认
            </Button>
          )}
          {(r.status === 'active' || r.status === 'acknowledged') && (
            <Button
              size="small"
              type="primary"
              loading={resolveMutation.isPending}
              onClick={() => handleResolve(r.id)}
            >
              解决
            </Button>
          )}
        </Space>
      ),
    },
  ];

  const riskColumns = [
    {
      title: '客户',
      dataIndex: 'customer_id',
      key: 'customer',
      ellipsis: true,
      render: (v: string) => v || '-',
    },
    {
      title: '综合评分',
      dataIndex: 'overall_score',
      key: 'score',
      render: (v?: number) => {
        if (typeof v !== 'number') return '-';
        const color = v >= 80 ? '#52c41a' : v >= 60 ? '#faad14' : v >= 40 ? '#ff7a45' : '#ff4d4f';
        return <Progress percent={v} size="small" strokeColor={color} />;
      },
    },
    {
      title: '健康等级',
      dataIndex: 'health_level',
      key: 'level',
      render: (v?: string) => {
        const meta = v && v in HEALTH_LEVEL
          ? statusTag(HEALTH_LEVEL, v as keyof typeof HEALTH_LEVEL)
          : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '评分变化',
      dataIndex: 'score_change',
      key: 'change',
      render: (v?: number) => {
        if (typeof v !== 'number') return '-';
        return (
          <span style={{ color: v > 0 ? '#52c41a' : '#ff4d4f' }}>
            {v > 0 ? '+' : ''}{v.toFixed(1)}
          </span>
        );
      },
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0 }}>风险预警</h1>
          {asOf && (
            <div style={{ color: '#999', fontSize: 12, marginTop: 4 }}>
              数据更新: {new Date(asOf).toLocaleString('zh-CN')}
            </div>
          )}
        </div>
        <Space>
          <Button icon={<WarningOutlined />} loading={runDetectionMutation.isPending} onClick={handleRunDetection}>
            运行风险检测
          </Button>
          <Button icon={<ReloadOutlined />} loading={isFetching} onClick={handleRefresh}>
            刷新
          </Button>
        </Space>
      </div>

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={handleRefresh} />
      )}

      <StatsRow items={stats} loading={isLoading} />

      <Spin spinning={isLoading}>
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={24} lg={12}>
            <Card title="健康度分布" size="small">
              <div style={{ display: 'flex', gap: 24 }}>
                {Object.entries(HEALTH_LEVEL).map(([key, meta]) => (
                  <div key={key} style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 24, fontWeight: 600, color: meta.color }}>
                      {dist[key] || 0}
                    </div>
                    <div style={{ fontSize: 12, color: '#666' }}>{meta.label}</div>
                  </div>
                ))}
              </div>
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card title="预警级别分布" size="small">
              <div style={{ display: 'flex', gap: 24 }}>
                {Object.entries(RISK_ALERT_LEVEL).map(([key, meta]) => (
                  <div key={key} style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 24, fontWeight: 600, color: meta.color }}>
                      {dashboard?.by_level?.[key] || 0}
                    </div>
                    <div style={{ fontSize: 12, color: '#666' }}>{meta.label}级</div>
                  </div>
                ))}
              </div>
            </Card>
          </Col>
        </Row>

        <Row gutter={16}>
          <Col xs={24} lg={14}>
            <Card title="预警列表" size="small">
              <Table
                dataSource={alerts}
                columns={alertColumns}
                rowKey="id"
                size="small"
                pagination={{ pageSize: 8 }}
                locale={{ emptyText: <EmptyState description="暂无预警" /> }}
              />
            </Card>
          </Col>
          <Col xs={24} lg={10}>
            <Card title="风险客户" size="small" extra={<CheckCircleOutlined />}>
              <Table
                dataSource={atRisk}
                columns={riskColumns}
                rowKey="id"
                size="small"
                pagination={{ pageSize: 8 }}
                locale={{ emptyText: <EmptyState description="暂无风险客户" /> }}
              />
            </Card>
          </Col>
        </Row>
      </Spin>
    </div>
  );
}
