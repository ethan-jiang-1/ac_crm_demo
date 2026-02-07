import { useState, useEffect } from 'react';
import { Card, Table, Tag, Button, Badge, Statistic, Row, Col, Avatar } from 'antd';
import { UserOutlined, PhoneOutlined, EnvironmentOutlined } from '@ant-design/icons';
import { customerApi } from '../../services/api';

const statusColors: Record<string, string> = {
  potential: 'default',
  following: 'processing',
  quoted: 'warning',
  negotiating: 'blue',
  signed: 'success',
  lost: 'error',
};

const statusLabels: Record<string, string> = {
  potential: '潜在客户',
  following: '跟进中',
  quoted: '已报价',
  negotiating: '谈判中',
  signed: '已签约',
  lost: '已流失',
};

const tierColors: Record<string, string> = {
  S: '#ff5722',
  A: '#ff9800',
  B: '#2196f3',
  C: '#9e9e9e',
};

export default function CustomerList() {
  const [customers, setCustomers] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState<{ total: number; byStatus: Record<string, number>; byTier: Record<string, number> }>({ total: 0, byStatus: {}, byTier: {} });

  const loadCustomers = async () => {
    setLoading(true);
    try {
      const res = await customerApi.list();
      const items = res.data.items || [];
      setCustomers(items);
      
      // Calculate stats
      const byStatus: Record<string, number> = {};
      const byTier: Record<string, number> = {};
      items.forEach((c: any) => {
        byStatus[c.status] = (byStatus[c.status] || 0) + 1;
        byTier[c.tier] = (byTier[c.tier] || 0) + 1;
      });
      setStats({ total: items.length, byStatus, byTier });
    } catch (err) {
      console.error('加载客户失败', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadCustomers();
  }, []);

  const columns = [
    {
      title: '客户名称',
      dataIndex: 'name',
      key: 'name',
      render: (name: string, record: any) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Avatar 
            style={{ 
              background: tierColors[record.tier] || '#999',
              fontSize: 14 
            }}
          >
            {record.tier}
          </Avatar>
          <div>
            <div style={{ fontWeight: 500 }}>{name}</div>
            <div style={{ fontSize: 12, color: '#999' }}>{record.industry}</div>
          </div>
        </div>
      ),
    },
    {
      title: '联系人',
      dataIndex: 'contact_name',
      key: 'contact',
      render: (name: string, record: any) => (
        <div>
          <div><UserOutlined /> {name}</div>
          <div style={{ fontSize: 12, color: '#666' }}>
            <PhoneOutlined /> {record.phone}
          </div>
        </div>
      ),
    },
    {
      title: '地区',
      dataIndex: 'region',
      key: 'region',
      render: (region: string) => (
        <span><EnvironmentOutlined /> {region}</span>
      ),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Tag color={statusColors[status]}>{statusLabels[status]}</Tag>
      ),
    },
    {
      title: '评分',
      dataIndex: 'score',
      key: 'score',
      render: (score: number) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <span style={{ fontWeight: 500 }}>{score}</span>
          <div style={{ 
            width: 60, 
            height: 6, 
            background: '#eee',
            borderRadius: 3,
            overflow: 'hidden'
          }}>
            <div style={{
              width: `${score}%`,
              height: '100%',
              background: score >= 80 ? '#52c41a' : score >= 60 ? '#faad14' : '#ff4d4f',
              borderRadius: 3
            }} />
          </div>
        </div>
      ),
    },
    {
      title: '操作',
      key: 'action',
      render: () => (
        <Button type="link" size="small">查看详情</Button>
      ),
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <h1 style={{ marginBottom: 24 }}>客户管理</h1>

      {/* Statistics Cards */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic 
              title="客户总数" 
              value={stats.total} 
              suffix="家"
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="已签约" 
              value={stats.byStatus.signed || 0}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="跟进中" 
              value={(stats.byStatus.following || 0) + (stats.byStatus.negotiating || 0)}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="战略客户 (S级)" 
              value={stats.byTier.S || 0}
              valueStyle={{ color: '#ff5722' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Status Distribution */}
      <Card style={{ marginBottom: 24 }}>
        <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
          {Object.entries(statusLabels).map(([key, label]) => (
            <Badge 
              key={key}
              count={stats.byStatus[key] || 0} 
              style={{ backgroundColor: statusColors[key] === 'default' ? '#999' : undefined }}
            >
              <Tag color={statusColors[key]}>{label}</Tag>
            </Badge>
          ))}
        </div>
      </Card>

      {/* Customer Table */}
      <Card 
        title="客户列表" 
        extra={<Button type="primary">+ 新建客户</Button>}
      >
        <Table 
          dataSource={customers}
          columns={columns}
          rowKey="id"
          loading={loading}
          pagination={{ pageSize: 10 }}
        />
      </Card>
    </div>
  );
}
