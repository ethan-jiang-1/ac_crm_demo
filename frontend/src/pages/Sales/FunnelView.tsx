// GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
import { useEffect, useState } from 'react';
import { Card, Table, Progress, Row, Col, Statistic, Spin, message } from 'antd';
import { funnelApi } from '../../services/api';

export default function FunnelView() {
  const [loading, setLoading] = useState(false);
  const [funnel, setFunnel] = useState<any[]>([]);
  const [summary, setSummary] = useState<any>({});

  const fetchOverview = async () => {
    setLoading(true);
    try {
      const res = await funnelApi.overview();
      const data = res.data?.data || res.data;
      setFunnel(data?.funnel || []);
      setSummary(data?.summary || {});
    } catch {
      message.error('加载漏斗数据失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchOverview(); }, []);

  const columns = [
    { title: '阶段', dataIndex: 'name', key: 'name' },
    { title: '商机数量', dataIndex: 'count', key: 'count' },
    { title: '金额', dataIndex: 'amount', key: 'amount', render: (v: number) => `¥${(v || 0).toLocaleString()}` },
    {
      title: '转化率',
      dataIndex: 'conversion_rate',
      key: 'conversion_rate',
      render: (rate: number) => (
        <Progress
          percent={Math.round(rate || 0)}
          size="small"
          strokeColor={rate >= 50 ? '#52c41a' : rate >= 20 ? '#faad14' : '#ff4d4f'}
        />
      ),
    },
    {
      title: '平均停留天数',
      dataIndex: 'avg_days_in_stage',
      key: 'avg_days_in_stage',
      render: (v: number) => `${v || 0} 天`,
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <div style={{ marginBottom: 24 }}>
        <h1 style={{ margin: 0 }}>销售漏斗</h1>
        <p style={{ color: '#666', marginTop: 8 }}>阶段转化率与停留时长分析</p>
      </div>

      <Spin spinning={loading}>
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={6}><Card><Statistic title="总商机" value={summary.total_opportunities || 0} /></Card></Col>
          <Col span={6}><Card><Statistic title="进行中" value={summary.open_opportunities || 0} /></Card></Col>
          <Col span={6}><Card><Statistic title="漏斗金额" value={summary.total_amount || 0} prefix="¥" precision={0} /></Card></Col>
          <Col span={6}><Card><Statistic title="在跟金额" value={summary.open_amount || 0} prefix="¥" precision={0} /></Card></Col>
        </Row>

        <Card title="漏斗阶段统计" size="small">
          <Table
            columns={columns}
            dataSource={funnel}
            rowKey="stage"
            pagination={false}
            size="small"
          />
        </Card>
      </Spin>
    </div>
  );
}
