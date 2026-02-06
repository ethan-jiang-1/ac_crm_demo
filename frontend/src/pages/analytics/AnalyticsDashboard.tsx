import { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, Table, Tag, Button, Space, Progress } from 'antd';
import { 
  TeamOutlined, 
  ShoppingOutlined, 
  FileTextOutlined,
  DownloadOutlined,
  BarChartOutlined
} from '@ant-design/icons';
import { analyticsApi } from '../../services/api';

const statusColors: Record<string, string> = {
  leads: 'blue',
  followed: 'cyan',
  quoted: 'geekblue',
  accepted: 'purple',
  ordered: 'orange',
  completed: 'green',
};



export default function AnalyticsDashboard() {
  const [dashboard, setDashboard] = useState<any>(null);
  const [funnel, setFunnel] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchDashboard = async () => {
    setLoading(true);
    try {
      const res = await analyticsApi.getDashboard();
      setDashboard(res.data.data);
      setFunnel(res.data.data.funnel || []);
    } catch (err) {
      console.error('Failed to fetch dashboard:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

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

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0 }}>📊 数据分析 (WS06)</h1>
          <p style={{ color: '#666', marginTop: 8 }}>销售漏斗、客户分析、产品表现</p>
        </div>
        <Space>
          <Button icon={<DownloadOutlined />} onClick={() => window.open('/api/v1/analytics/reports/sales?format=csv')}>
            导出报表
          </Button>
        </Space>
      </div>

      {/* Key Metrics */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="总营收"
              value={metrics.total_revenue || 0}
              prefix="¥"
              precision={0}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="订单数"
              value={metrics.total_orders || 0}
              prefix={<ShoppingOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="转化率"
              value={metrics.conversion_rate || 0}
              suffix="%"
              precision={2}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="平均订单"
              value={metrics.average_deal_size || 0}
              prefix="¥"
              precision={0}
              valueStyle={{ color: '#722ed1' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Sales Funnel */}
      <Row gutter={16}>
        <Col span={12}>
          <Card title="🎯 销售漏斗" loading={loading}>
            <Table
              columns={funnelColumns}
              dataSource={funnel}
              rowKey="stage"
              pagination={false}
              size="small"
            />
          </Card>
        </Col>
        <Col span={12}>
          <Card title="📈 快速链接" loading={loading}>
            <Space direction="vertical" style={{ width: '100%' }}>
              <Button 
                block 
                icon={<TeamOutlined />}
                onClick={() => window.location.href = '/customers'}
              >
                查看客户列表
              </Button>
              <Button 
                block 
                icon={<FileTextOutlined />}
                onClick={() => window.location.href = '/quotes'}
              >
                查看报价列表
              </Button>
              <Button 
                block 
                icon={<ShoppingOutlined />}
                onClick={() => window.location.href = '/orders'}
              >
                查看订单列表
              </Button>
              <Button 
                block 
                icon={<BarChartOutlined />}
                onClick={() => window.open('/api/v1/analytics/dashboard', '_blank')}
              >
                API 数据
              </Button>
            </Space>
          </Card>
        </Col>
      </Row>

      {/* Summary Info */}
      <Card style={{ marginTop: 24 }}>
        <h3>📊 分析维度</h3>
        <Row gutter={16}>
          <Col span={8}>
            <h4>销售漏斗分析</h4>
            <ul style={{ color: '#666' }}>
              <li>潜在客户转化率</li>
              <li>报价接受率</li>
              <li>订单完成率</li>
              <li>平均成单周期</li>
            </ul>
          </Col>
          <Col span={8}>
            <h4>客户分析</h4>
            <ul style={{ color: '#666' }}>
              <li>客户分层（S/A/B/C）</li>
              <li>RFM 客户细分</li>
              <li>客户生命周期价值</li>
              <li>客户获取渠道</li>
            </ul>
          </Col>
          <Col span={8}>
            <h4>产品分析</h4>
            <ul style={{ color: '#666' }}>
              <li>产品销售排行</li>
              <li>分类销售占比</li>
              <li>产品趋势分析</li>
              <li>库存状态监控</li>
            </ul>
          </Col>
        </Row>
      </Card>
    </div>
  );
}
