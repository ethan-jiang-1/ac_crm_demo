import { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, Table, Tag, Button, Space, Progress, message, Spin } from 'antd';
import {
  TeamOutlined,
  ShoppingOutlined,
  DownloadOutlined,
  ReloadOutlined,
  RiseOutlined,
  FallOutlined,
} from '@ant-design/icons';
import { analyticsApi } from '../../services/api';

const statusColors: Record<string, string> = {
  leads: 'blue', followed: 'cyan', quoted: 'geekblue',
  accepted: 'purple', ordered: 'orange', completed: 'green',
};

export default function AnalyticsDashboard() {
  const [dashboard, setDashboard] = useState<any>(null);
  const [funnel, setFunnel] = useState<any[]>([]);
  const [customerDist, setCustomerDist] = useState<any>(null);
  const [productPerf, setProductPerf] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchAll = async () => {
    setLoading(true);
    try {
      const [dashRes, custRes, prodRes] = await Promise.allSettled([
        analyticsApi.getDashboard(),
        analyticsApi.getCustomerDistribution(),
        analyticsApi.getProductPerformance(),
      ]);
      if (dashRes.status === 'fulfilled') {
        const d = dashRes.value.data?.data || dashRes.value.data;
        setDashboard(d);
        setFunnel(d?.funnel || []);
      }
      if (custRes.status === 'fulfilled') setCustomerDist(custRes.value.data?.data || custRes.value.data);
      if (prodRes.status === 'fulfilled') {
        const pd = prodRes.value.data?.data || prodRes.value.data;
        setProductPerf(Array.isArray(pd) ? pd : pd?.items || []);
      }
    } catch { message.error('加载分析数据失败'); }
    finally { setLoading(false); }
  };

  useEffect(() => { fetchAll(); }, []);

  const metrics = dashboard?.key_metrics || {};

  const funnelColumns = [
    {
      title: '阶段',
      dataIndex: 'name',
      key: 'name',
      render: (text: string, record: any) => (
        <Tag color={statusColors[record.stage] || 'default'}>{text}</Tag>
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
          percent={Math.round(rate)} 
          size="small" 
          strokeColor={rate >= 50 ? '#52c41a' : rate >= 20 ? '#faad14' : '#ff4d4f'}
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

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <h1 style={{ margin: 0 }}>数据分析</h1>
        <Space>
          <Button icon={<DownloadOutlined />} onClick={() => window.open('/api/v1/analytics/reports/sales?format=csv')}>导出报表</Button>
          <Button icon={<ReloadOutlined />} onClick={fetchAll}>刷新</Button>
        </Space>
      </div>

      <Spin spinning={loading}>
        {/* Key Metrics */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={6}><Card><Statistic title="总营收" value={metrics.total_revenue || 0} prefix="¥" precision={0} valueStyle={{ color: '#1890ff' }} /></Card></Col>
          <Col span={6}><Card><Statistic title="订单数" value={metrics.total_orders || 0} prefix={<ShoppingOutlined />} valueStyle={{ color: '#52c41a' }} /></Card></Col>
          <Col span={6}><Card><Statistic title="转化率" value={metrics.conversion_rate || 0} suffix="%" precision={2} valueStyle={{ color: '#faad14' }} /></Card></Col>
          <Col span={6}><Card><Statistic title="平均订单" value={metrics.average_deal_size || 0} prefix="¥" precision={0} valueStyle={{ color: '#722ed1' }} /></Card></Col>
        </Row>

        {/* Funnel + Customer Distribution */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={12}>
            <Card title="销售漏斗" size="small">
              <Table columns={funnelColumns} dataSource={funnel} rowKey="stage" pagination={false} size="small" />
            </Card>
          </Col>
          <Col span={12}>
            <Card title="客户分布" size="small" extra={<TeamOutlined />}>
              {customerDist ? (
                <>
                  <Row gutter={16} style={{ marginBottom: 16 }}>
                    {['S', 'A', 'B', 'C'].map(tier => (
                      <Col span={6} key={tier}>
                        <div style={{ textAlign: 'center' }}>
                          <div style={{ fontSize: 28, fontWeight: 700, color: tierColors[tier] }}>
                            {customerDist.by_tier?.[tier] || customerDist[`tier_${tier.toLowerCase()}`] || 0}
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
          <Table columns={productColumns} dataSource={productPerf} rowKey="id" size="small"
            pagination={{ pageSize: 8 }} locale={{ emptyText: '暂无产品销售数据' }} />
        </Card>
      </Spin>
    </div>
  );
}
