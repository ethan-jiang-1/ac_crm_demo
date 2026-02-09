import { useMemo, useState } from 'react';
import {
  Avatar,
  Badge,
  Button,
  Card,
  Col,
  Descriptions,
  Divider,
  Form,
  Input,
  Modal,
  Row,
  Select,
  Table,
  Tag,
  Timeline,
  message,
} from 'antd';
import {
  ClockCircleOutlined,
  EnvironmentOutlined,
  PhoneOutlined,
  PlusOutlined,
  UserOutlined,
} from '@ant-design/icons';
import DetailDrawer from '@/components/DetailDrawer';
import PageHeader from '@/components/PageHeader';
import { EmptyState, ErrorAlert } from '@/components/PageStatus';
import StatsRow from '@/components/StatsRow';
import { useCreateCustomer, useCustomer, useCustomers } from '@/hooks/useQueries';
import { usePagination } from '@/hooks/usePagination';
import { CUSTOMER_STATUS, CUSTOMER_TIER_COLORS, statusTag } from '@/types/constants';
import type { Customer, CustomerStatus } from '@/types/models';

// TRACE: FE-MODERN-001

const { Option } = Select;

export default function CustomerList() {
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [selectedCustomerId, setSelectedCustomerId] = useState<string | null>(null);
  const [form] = Form.useForm();

  const { page, pageSize, apiParams, onChange } = usePagination(10);
  const { data, isLoading, error, refetch } = useCustomers(apiParams);
  const createMutation = useCreateCustomer();
  const { data: customerDetail, isLoading: detailLoading } = useCustomer(selectedCustomerId);

  const customers = data?.items ?? [];
  const total = data?.total ?? customers.length;

  const stats = useMemo(() => {
    const byStatus: Record<string, number> = {};
    const byTier: Record<string, number> = {};
    customers.forEach((customer) => {
      if (customer.status) {
        byStatus[customer.status] = (byStatus[customer.status] || 0) + 1;
      }
      if (customer.tier) {
        byTier[customer.tier] = (byTier[customer.tier] || 0) + 1;
      }
    });
    return { total, byStatus, byTier };
  }, [customers, total]);

  const statItems = [
    { title: '客户总数', value: stats.total, suffix: '家' },
    { title: '已签约', value: stats.byStatus.signed || 0, color: '#52c41a' },
    {
      title: '跟进中',
      value: (stats.byStatus.following || 0) + (stats.byStatus.negotiating || 0),
      color: '#1890ff',
    },
    { title: '战略客户 (S级)', value: stats.byTier.S || 0, color: '#ff5722' },
  ];

  const errorMessage = error
    ? (error as any)?.response?.data?.detail || (error as Error).message || '加载失败'
    : '';

  const handleCreate = async (values: Partial<Customer>) => {
    try {
      await createMutation.mutateAsync(values);
      message.success('客户创建成功');
      setIsModalOpen(false);
      form.resetFields();
    } catch (err: any) {
      const errorMsg = err?.response?.data?.detail || err?.message || '创建失败';
      message.error('创建失败: ' + errorMsg);
    }
  };

  const columns = [
    {
      title: '客户名称',
      dataIndex: 'name',
      key: 'name',
      render: (name: string, record: Customer) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Avatar
            style={{
              background: CUSTOMER_TIER_COLORS[record.tier || ''] || '#999',
              fontSize: 14,
            }}
          >
            {record.tier || '-'}
          </Avatar>
          <div>
            <div style={{ fontWeight: 500 }}>{name}</div>
            <div style={{ fontSize: 12, color: '#999' }}>{record.industry || '-'}</div>
          </div>
        </div>
      ),
    },
    {
      title: '联系人',
      dataIndex: 'contact_name',
      key: 'contact',
      render: (name: string, record: Customer) => (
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
      render: (status: CustomerStatus) => {
        const meta = statusTag(CUSTOMER_STATUS, status);
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '评分',
      dataIndex: 'score',
      key: 'score',
      render: (score: number) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <span style={{ fontWeight: 500 }}>{score || 0}</span>
          <div
            style={{
              width: 60,
              height: 6,
              background: '#eee',
              borderRadius: 3,
              overflow: 'hidden',
            }}
          >
            <div
              style={{
                width: `${score || 0}%`,
                height: '100%',
                background: score >= 80 ? '#52c41a' : score >= 60 ? '#faad14' : '#ff4d4f',
                borderRadius: 3,
              }}
            />
          </div>
        </div>
      ),
    },
    {
      title: '操作',
      key: 'action',
      render: (_: any, record: Customer) => (
        <Button type="link" size="small" onClick={() => setSelectedCustomerId(record.id)}>
          查看详情
        </Button>
      ),
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <PageHeader
        title="客户管理"
        subtitle="客户画像、跟进记录与分层标签"
        actions={(
          <Button type="primary" icon={<PlusOutlined />} onClick={() => setIsModalOpen(true)}>
            新建客户
          </Button>
        )}
      />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <StatsRow items={statItems} loading={isLoading} />

      <Card style={{ marginBottom: 24 }}>
        <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
          {Object.entries(CUSTOMER_STATUS).map(([key, meta]) => (
            <Badge
              key={key}
              count={stats.byStatus[key] || 0}
              style={{ backgroundColor: meta.color === 'default' ? '#999' : undefined }}
            >
              <Tag color={meta.color}>{meta.label}</Tag>
            </Badge>
          ))}
        </div>
      </Card>

      <Card title="客户列表">
        <Table
          dataSource={customers}
          columns={columns}
          rowKey="id"
          loading={isLoading}
          pagination={{
            current: page,
            pageSize,
            total,
            onChange,
          }}
          locale={{ emptyText: <EmptyState description="暂无数据，请添加客户或检查登录状态" /> }}
        />
      </Card>

      <Modal
        title="新建客户"
        open={isModalOpen}
        onOk={() => form.submit()}
        onCancel={() => {
          setIsModalOpen(false);
          form.resetFields();
        }}
        confirmLoading={createMutation.isPending}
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

      <DetailDrawer
        title={customerDetail?.name || '客户详情'}
        open={!!selectedCustomerId}
        onClose={() => setSelectedCustomerId(null)}
        loading={detailLoading}
      >
        {customerDetail ? (
          <>
            <Descriptions column={2} bordered size="small">
              <Descriptions.Item label="客户名称" span={2}>{customerDetail.name}</Descriptions.Item>
              <Descriptions.Item label="联系人">{customerDetail.contact_name || '-'}</Descriptions.Item>
              <Descriptions.Item label="电话">{customerDetail.phone || '-'}</Descriptions.Item>
              <Descriptions.Item label="邮箱" span={2}>{customerDetail.email || '-'}</Descriptions.Item>
              <Descriptions.Item label="状态">
                <Tag color={statusTag(CUSTOMER_STATUS, customerDetail.status).color}>
                  {statusTag(CUSTOMER_STATUS, customerDetail.status).label}
                </Tag>
              </Descriptions.Item>
              <Descriptions.Item label="等级">
                <Avatar size="small" style={{ background: CUSTOMER_TIER_COLORS[customerDetail.tier || ''] || '#999' }}>
                  {customerDetail.tier || '-'}
                </Avatar>
              </Descriptions.Item>
              <Descriptions.Item label="行业">{customerDetail.industry || '-'}</Descriptions.Item>
              <Descriptions.Item label="地区">{customerDetail.region || '-'}</Descriptions.Item>
              <Descriptions.Item label="评分">{customerDetail.score || 0}</Descriptions.Item>
              <Descriptions.Item label="来源">{customerDetail.source || '-'}</Descriptions.Item>
              <Descriptions.Item label="地址" span={2}>{customerDetail.address || '-'}</Descriptions.Item>
            </Descriptions>

            {customerDetail.follow_ups?.length ? (
              <>
                <Divider />
                <h4>跟进记录</h4>
                <Timeline
                  items={customerDetail.follow_ups.map((followUp) => ({
                    dot: <ClockCircleOutlined />,
                    children: (
                      <div>
                        <div style={{ fontWeight: 500 }}>
                          {followUp.follow_up_type || '跟进'} — {followUp.created_at ? new Date(followUp.created_at).toLocaleDateString('zh-CN') : ''}
                        </div>
                        <div style={{ color: '#666', fontSize: 13 }}>{followUp.content || '-'}</div>
                      </div>
                    ),
                  }))}
                />
              </>
            ) : (
              <Divider />
            )}
          </>
        ) : (
          <EmptyState description="暂无详情" />
        )}
      </DetailDrawer>
    </div>
  );
}
