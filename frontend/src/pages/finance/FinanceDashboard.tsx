import { useMemo } from 'react';
import { Card, Table, Tag, Button, Spin, Row, Col } from 'antd';
import { DollarOutlined, ReloadOutlined } from '@ant-design/icons';
import { useQuery } from '@tanstack/react-query';
import { financeApi } from '../../services/api';
import { EmptyState, ErrorAlert } from '../../components/PageStatus';
import PageHeader from '../../components/PageHeader';
import StatsRow from '../../components/StatsRow';
import { COLLECTION_PRIORITY, COLLECTION_TASK_STATUS, formatCurrency, statusTag } from '../../types/constants';
import type {
  CollectionDashboard,
  CollectionTask,
  PaymentPlanComparison,
  ReceivableAgingBucket,
  ReceivableAgingResponse,
} from '../../types/models';
import { unwrapApi } from '../../utils/api';
import { getErrorMessage } from '../../utils/errors';

// TRACE: FE-MODERN-001

export default function FinanceDashboard() {
  const agingQuery = useQuery({
    queryKey: ['finance-aging'],
    queryFn: () => financeApi.getReceivablesAging().then(unwrapApi<ReceivableAgingResponse>),
  });

  const tasksQuery = useQuery({
    queryKey: ['finance-collection-tasks'],
    queryFn: () => financeApi.getCollectionTasks({ limit: 20 }).then(unwrapApi<CollectionTask[] | { items: CollectionTask[] }>),
  });

  const dashboardQuery = useQuery({
    queryKey: ['finance-collection-dashboard'],
    queryFn: () => financeApi.getCollectionDashboard().then(unwrapApi<CollectionDashboard>),
  });

  const planQuery = useQuery({
    queryKey: ['finance-plan-vs-actual'],
    queryFn: () => financeApi.getPlanVsActual().then(unwrapApi<PaymentPlanComparison>),
  });

  const isLoading = [agingQuery, tasksQuery, dashboardQuery, planQuery].some((q) => q.isLoading);
  const isFetching = [agingQuery, tasksQuery, dashboardQuery, planQuery].some((q) => q.isFetching);
  const error = agingQuery.error || tasksQuery.error || dashboardQuery.error || planQuery.error;
  const errorMessage = error ? getErrorMessage(error, '加载财务数据失败') : '';

  const handleRefresh = async () => {
    await Promise.all([
      agingQuery.refetch(),
      tasksQuery.refetch(),
      dashboardQuery.refetch(),
      planQuery.refetch(),
    ]);
  };

  const aging = agingQuery.data;
  const tasksPayload = tasksQuery.data;
  const tasks = useMemo(() => {
    if (!tasksPayload) return [] as CollectionTask[];
    if (Array.isArray(tasksPayload)) return tasksPayload as CollectionTask[];
    if (Array.isArray(tasksPayload.items)) return tasksPayload.items as CollectionTask[];
    return [] as CollectionTask[];
  }, [tasksPayload]);

  const collDash = dashboardQuery.data;
  const planVsActual = planQuery.data;

  const agingBuckets = useMemo<ReceivableAgingBucket[]>(() => {
    if (Array.isArray(aging?.buckets)) return aging.buckets;
    if (aging?.aging_buckets) {
      return Object.entries(aging.aging_buckets).map(([label, amount]) => ({
        label,
        amount,
      }));
    }
    return [];
  }, [aging]);
  const totalReceivable = aging?.total_receivable ?? aging?.summary?.total_outstanding ?? 0;
  const overdueAmount = aging?.overdue_amount ?? aging?.summary?.total_overdue ?? 0;
  const taskCount = collDash?.total_tasks ?? tasks.length;
  const collectionRate = planVsActual?.collection_rate ?? planVsActual?.rate ?? collDash?.collection_rate ?? 0;

  const taskColumns = [
    {
      title: '客户',
      dataIndex: 'customer_name',
      key: 'customer',
      ellipsis: true,
      render: (v: string) => v || '-',
    },
    {
      title: '金额',
      dataIndex: 'amount',
      key: 'amount',
      render: (v: number) => formatCurrency(v),
    },
    {
      title: '优先级',
      dataIndex: 'priority',
      key: 'priority',
      render: (v: string) => {
        const meta = statusTag(COLLECTION_PRIORITY, v as keyof typeof COLLECTION_PRIORITY);
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (v: string) => {
        const meta = statusTag(COLLECTION_TASK_STATUS, v as keyof typeof COLLECTION_TASK_STATUS);
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '到期日',
      dataIndex: 'due_date',
      key: 'due',
      render: (v: string) => v ? new Date(v).toLocaleDateString('zh-CN') : '-',
    },
    {
      title: '负责人',
      dataIndex: 'assigned_to_name',
      key: 'assigned',
      render: (v: string) => v || '-',
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <PageHeader
        title="财务应收"
        subtitle="账龄分析、催收任务与回款进度"
        actions={(
          <Button icon={<ReloadOutlined />} loading={isFetching} onClick={handleRefresh}>
            刷新
          </Button>
        )}
      />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={handleRefresh} />
      )}

      <Spin spinning={isLoading}>
        <StatsRow
          loading={isLoading}
          items={[
            { title: '应收总额', value: totalReceivable, prefix: '¥', precision: 2 },
            {
              title: '逾期金额',
              value: overdueAmount,
              prefix: '¥',
              precision: 2,
              color: overdueAmount > 0 ? '#ff4d4f' : '#52c41a',
            },
            { title: '催收任务', value: taskCount, suffix: '项' },
            { title: '回款率', value: collectionRate || 0, suffix: '%' },
          ]}
        />

        {Array.isArray(agingBuckets) && agingBuckets.length > 0 && (
          <Card title="账龄分析" size="small" style={{ marginBottom: 24 }}>
            <Row gutter={[16, 16]}>
              {agingBuckets.map((b, i) => (
                <Col key={i} xs={12} sm={8} md={4}>
                  <div style={{ textAlign: 'center', padding: '8px 0' }}>
                    <div style={{ fontSize: 18, fontWeight: 600, color: i >= 3 ? '#ff4d4f' : i >= 2 ? '#faad14' : '#333' }}>
                      {formatCurrency(b.amount || 0)}
                    </div>
                    <div style={{ fontSize: 12, color: '#666' }}>{b.label || b.bucket || `${b.range}`}</div>
                    <div style={{ fontSize: 12, color: '#999' }}>{b.count || 0} 笔</div>
                  </div>
                </Col>
              ))}
            </Row>
          </Card>
        )}

        <Card title="催收任务" size="small" extra={<DollarOutlined />}>
          <Table
            dataSource={tasks}
            columns={taskColumns}
            rowKey="id"
            size="small"
            pagination={{ pageSize: 10 }}
            locale={{ emptyText: <EmptyState description="暂无催收任务" /> }}
          />
        </Card>
      </Spin>
    </div>
  );
}
