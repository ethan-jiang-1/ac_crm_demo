import { useState, useEffect } from 'react';
import {
  Card, Table, Tag, Button, Badge, Statistic, Row, Col, Avatar,
  Modal, Form, Input, Select, message, Spin, Alert, Drawer, Descriptions, Timeline, Divider
} from 'antd';
import { UserOutlined, PhoneOutlined, EnvironmentOutlined, PlusOutlined, ReloadOutlined, ClockCircleOutlined } from '@ant-design/icons';
import { customerApi } from '../../services/api';
import { diagnostic } from '../../services/diagnostic';

const { Option } = Select;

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
  const [error, setError] = useState<string | null>(null);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [form] = Form.useForm();
  const [submitting, setSubmitting] = useState(false);
  const [detailVisible, setDetailVisible] = useState(false);
  const [selectedCustomer, setSelectedCustomer] = useState<any>(null);
  const [detailLoading, setDetailLoading] = useState(false);
  
  const [stats, setStats] = useState<{ 
    total: number; 
    byStatus: Record<string, number>; 
    byTier: Record<string, number> 
  }>({ total: 0, byStatus: {}, byTier: {} });

  const loadCustomers = async () => {
    setLoading(true);
    setError(null);
    
    diagnostic.log('CustomerList', 'Loading customers...', 'debug');
    
    try {
      const res = await customerApi.list();
      diagnostic.log('CustomerList', `Loaded ${res.data?.items?.length || 0} customers`, 'info');
      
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
    } catch (err: any) {
      const errorMsg = err.response?.data?.detail || err.message || '加载失败';
      setError(errorMsg);
      diagnostic.log('CustomerList', 'Failed to load customers', 'error', { message: errorMsg });
      message.error('加载客户失败: ' + errorMsg);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadCustomers();
  }, []);

  const handleCreate = async (values: any) => {
    setSubmitting(true);
    diagnostic.log('CustomerList', 'Creating customer...', 'debug', values);
    
    try {
      await customerApi.create(values);
      message.success('客户创建成功');
      setIsModalOpen(false);
      form.resetFields();
      loadCustomers();
    } catch (err: any) {
      const errorMsg = err.response?.data?.detail || err.message || '创建失败';
      diagnostic.log('CustomerList', 'Failed to create customer', 'error', { message: errorMsg });
      message.error('创建失败: ' + errorMsg);
    } finally {
      setSubmitting(false);
    }
  };

  const loadCustomerDetail = async (id: string) => {
    setDetailVisible(true);
    setDetailLoading(true);
    try {
      const res = await customerApi.get(id);
      setSelectedCustomer(res.data.data || res.data);
    } catch (err: any) {
      message.error('加载客户详情失败');
    } finally {
      setDetailLoading(false);
    }
  };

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
          <div><UserOutlined /> {name || '-'}</div>
          <div style={{ fontSize: 12, color: '#666' }}>
            <PhoneOutlined /> {record.phone || '-'}
          </div>
        </div>
      ),
    },
    {
      title: '地区',
      dataIndex: 'region',
      key: 'region',
      render: (region: string) => (
        <span><EnvironmentOutlined /> {region || '-'}</span>
      ),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Tag color={statusColors[status]}>
          {statusLabels[status] || status}
        </Tag>
      ),
    },
    {
      title: '评分',
      dataIndex: 'score',
      key: 'score',
      render: (score: number) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <span style={{ fontWeight: 500 }}>{score || 0}</span>
          <div style={{ 
            width: 60, 
            height: 6, 
            background: '#eee',
            borderRadius: 3,
            overflow: 'hidden'
          }}>
            <div style={{
              width: `${score || 0}%`,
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
      render: (_: any, record: any) => (
        <Button type="link" size="small" onClick={() => loadCustomerDetail(record.id)}>查看详情</Button>
      ),
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <h1 style={{ marginBottom: 24 }}>客户管理</h1>

      {error && (
        <Alert
          message="加载错误"
          description={error}
          type="error"
          showIcon
          style={{ marginBottom: 16 }}
          action={
            <Button size="small" onClick={loadCustomers} icon={<ReloadOutlined />}>
              重试
            </Button>
          }
        />
      )}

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
        extra={
          <Button 
            type="primary" 
            icon={<PlusOutlined />}
            onClick={() => setIsModalOpen(true)}
          >
            新建客户
          </Button>
        }
      >
        <Spin spinning={loading}>
          <Table 
            dataSource={customers}
            columns={columns}
            rowKey="id"
            pagination={{ pageSize: 10 }}
            locale={{ emptyText: '暂无数据，请添加客户或检查登录状态' }}
          />
        </Spin>
      </Card>

      {/* Create Customer Modal */}
      <Modal
        title="新建客户"
        open={isModalOpen}
        onOk={() => form.submit()}
        onCancel={() => {
          setIsModalOpen(false);
          form.resetFields();
        }}
        confirmLoading={submitting}
        width={600}
      >
        <Form
          form={form}
          layout="vertical"
          onFinish={handleCreate}
          style={{ marginTop: 24 }}
        >
          <Form.Item
            name="name"
            label="客户名称"
            rules={[{ required: true, message: '请输入客户名称' }]}
          >
            <Input placeholder="请输入客户名称" />
          </Form.Item>

          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="contact_name"
                label="联系人"
                rules={[{ required: true, message: '请输入联系人' }]}
              >
                <Input placeholder="联系人姓名" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="phone"
                label="联系电话"
                rules={[{ required: true, message: '请输入电话' }]}
              >
                <Input placeholder="联系电话" />
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="status"
                label="客户状态"
                initialValue="potential"
              >
                <Select>
                  <Option value="potential">潜在客户</Option>
                  <Option value="following">跟进中</Option>
                  <Option value="quoted">已报价</Option>
                  <Option value="negotiating">谈判中</Option>
                  <Option value="signed">已签约</Option>
                </Select>
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="tier"
                label="客户等级"
                initialValue="B"
              >
                <Select>
                  <Option value="S">S级 - 战略客户</Option>
                  <Option value="A">A级 - 重要客户</Option>
                  <Option value="B">B级 - 普通客户</Option>
                  <Option value="C">C级 - 小客户</Option>
                </Select>
              </Form.Item>
            </Col>
          </Row>

          <Row gutter={16}>
            <Col span={12}>
              <Form.Item
                name="industry"
                label="行业"
              >
                <Input placeholder="如：互联网、金融等" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item
                name="region"
                label="地区"
              >
                <Input placeholder="如：华北、华东等" />
              </Form.Item>
            </Col>
          </Row>

          <Form.Item
            name="address"
            label="详细地址"
          >
            <Input.TextArea rows={2} placeholder="详细地址" />
          </Form.Item>
        </Form>
      </Modal>

      {/* Customer Detail Drawer */}
      <Drawer
        title={selectedCustomer?.name || '客户详情'}
        open={detailVisible}
        onClose={() => { setDetailVisible(false); setSelectedCustomer(null); }}
        width={560}
      >
        <Spin spinning={detailLoading}>
          {selectedCustomer && (
            <>
              <Descriptions column={2} bordered size="small">
                <Descriptions.Item label="客户名称" span={2}>{selectedCustomer.name}</Descriptions.Item>
                <Descriptions.Item label="联系人">{selectedCustomer.contact_name || '-'}</Descriptions.Item>
                <Descriptions.Item label="电话">{selectedCustomer.phone || '-'}</Descriptions.Item>
                <Descriptions.Item label="邮箱" span={2}>{selectedCustomer.email || '-'}</Descriptions.Item>
                <Descriptions.Item label="状态">
                  <Tag color={statusColors[selectedCustomer.status]}>{statusLabels[selectedCustomer.status] || selectedCustomer.status}</Tag>
                </Descriptions.Item>
                <Descriptions.Item label="等级">
                  <Avatar size="small" style={{ background: tierColors[selectedCustomer.tier] || '#999' }}>{selectedCustomer.tier}</Avatar>
                </Descriptions.Item>
                <Descriptions.Item label="行业">{selectedCustomer.industry || '-'}</Descriptions.Item>
                <Descriptions.Item label="地区">{selectedCustomer.region || '-'}</Descriptions.Item>
                <Descriptions.Item label="评分">{selectedCustomer.score || 0}</Descriptions.Item>
                <Descriptions.Item label="来源">{selectedCustomer.source || '-'}</Descriptions.Item>
                <Descriptions.Item label="地址" span={2}>{selectedCustomer.address || '-'}</Descriptions.Item>
              </Descriptions>

              {selectedCustomer.follow_ups?.length > 0 && (
                <>
                  <Divider />
                  <h4>跟进记录</h4>
                  <Timeline
                    items={selectedCustomer.follow_ups.map((f: any) => ({
                      dot: <ClockCircleOutlined />,
                      children: (
                        <div>
                          <div style={{ fontWeight: 500 }}>{f.follow_up_type || '跟进'} — {f.created_at ? new Date(f.created_at).toLocaleDateString('zh-CN') : ''}</div>
                          <div style={{ color: '#666', fontSize: 13 }}>{f.content || '-'}</div>
                        </div>
                      ),
                    }))}
                  />
                </>
              )}
            </>
          )}
        </Spin>
      </Drawer>
    </div>
  );
}
