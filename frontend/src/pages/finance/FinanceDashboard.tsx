import { useState, useEffect } from 'react';
import { Card, Table, Tag, Button, Row, Col, Statistic, message, Spin } from 'antd';
import { DollarOutlined, ReloadOutlined } from '@ant-design/icons';
import { financeApi } from '../../services/api';

const taskStatusLabels: Record<string, string> = {
  pending: '待处理', in_progress: '进行中', promised: '已承诺',
  disputed: '有争议', refused: '已拒绝', completed: '已完成', escalated: '已升级',
};
const taskStatusColors: Record<string, string> = {
  pending: 'default', in_progress: 'processing', promised: 'blue',
  disputed: 'orange', refused: 'red', completed: 'green', escalated: 'volcano',
};
const priorityColors: Record<string, string> = {
  low: 'default', medium: 'blue', high: 'orange', urgent: 'red',
};

export default function FinanceDashboard() {
  const [loading, setLoading] = useState(false);
  const [aging, setAging] = useState<any>(null);
  const [tasks, setTasks] = useState<any[]>([]);
  const [collDash, setCollDash] = useState<any>(null);
  const [planVsActual, setPlanVsActual] = useState<any>(null);

  const loadData = async () => {
    setLoading(true);
    try {
      const [agingRes, tasksRes, dashRes, pvaRes] = await Promise.allSettled([
        financeApi.getReceivablesAging(),
        financeApi.getCollectionTasks({ limit: 20 }),
        financeApi.getCollectionDashboard(),
        financeApi.getPlanVsActual(),
      ]);
      if (agingRes.status === 'fulfilled') setAging(agingRes.value.data);
      if (tasksRes.status === 'fulfilled') setTasks(tasksRes.value.data?.items || tasksRes.value.data || []);
      if (dashRes.status === 'fulfilled') setCollDash(dashRes.value.data);
      if (pvaRes.status === 'fulfilled') setPlanVsActual(pvaRes.value.data);
    } catch (err) {
      message.error('加载财务数据失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadData(); }, []);

  const taskColumns = [
    { title: '客户', dataIndex: 'customer_name', key: 'customer', ellipsis: true,
      render: (v: string) => v || '-' },
    { title: '金额', dataIndex: 'amount', key: 'amount',
      render: (v: number) => v ? `¥${v.toLocaleString()}` : '-' },
    { title: '优先级', dataIndex: 'priority', key: 'priority',
      render: (v: string) => <Tag color={priorityColors[v]}>{v === 'urgent' ? '紧急' : v === 'high' ? '高' : v === 'medium' ? '中' : '低'}</Tag> },
    { title: '状态', dataIndex: 'status', key: 'status',
      render: (v: string) => <Tag color={taskStatusColors[v]}>{taskStatusLabels[v] || v}</Tag> },
    { title: '到期日', dataIndex: 'due_date', key: 'due',
      render: (v: string) => v ? new Date(v).toLocaleDateString('zh-CN') : '-' },
    { title: '负责人', dataIndex: 'assigned_to_name', key: 'assigned',
      render: (v: string) => v || '-' },
  ];

  const agingBuckets = aging?.buckets || aging?.aging_buckets || [];
  const totalReceivable = aging?.total_receivable || aging?.total || 0;
  const overdueAmount = aging?.overdue_amount || aging?.total_overdue || 0;
  const taskCount = collDash?.total_tasks || collDash?.by_status?.pending || 0;

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <h1 style={{ margin: 0 }}>财务应收</h1>
        <Button icon={<ReloadOutlined />} onClick={loadData}>刷新</Button>
      </div>

      <Spin spinning={loading}>
        {/* KPI Cards */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={6}><Card><Statistic title="应收总额" value={totalReceivable} prefix="¥" precision={2} /></Card></Col>
          <Col span={6}><Card><Statistic title="逾期金额" value={overdueAmount} prefix="¥" precision={2} valueStyle={{ color: overdueAmount > 0 ? '#ff4d4f' : '#52c41a' }} /></Card></Col>
          <Col span={6}><Card><Statistic title="催收任务" value={taskCount} suffix="项" /></Card></Col>
          <Col span={6}><Card><Statistic title="回款率" value={planVsActual?.collection_rate || planVsActual?.rate || '-'} suffix="%" /></Card></Col>
        </Row>

        {/* Aging Buckets */}
        {agingBuckets.length > 0 && (
          <Card title="账龄分析" size="small" style={{ marginBottom: 24 }}>
            <Row gutter={16}>
              {agingBuckets.map((b: any, i: number) => (
                <Col key={i} span={4}>
                  <div style={{ textAlign: 'center', padding: '8px 0' }}>
                    <div style={{ fontSize: 18, fontWeight: 600, color: i >= 3 ? '#ff4d4f' : i >= 2 ? '#faad14' : '#333' }}>
                      ¥{(b.amount || 0).toLocaleString()}
                    </div>
                    <div style={{ fontSize: 12, color: '#666' }}>{b.label || b.bucket || `${b.range}`}</div>
                    <div style={{ fontSize: 12, color: '#999' }}>{b.count || 0} 笔</div>
                  </div>
                </Col>
              ))}
            </Row>
          </Card>
        )}

        {/* Collection Tasks */}
        <Card title="催收任务" size="small" extra={<DollarOutlined />}>
          <Table dataSource={tasks} columns={taskColumns} rowKey="id" size="small" pagination={{ pageSize: 10 }} />
        </Card>
      </Spin>
    </div>
  );
}
