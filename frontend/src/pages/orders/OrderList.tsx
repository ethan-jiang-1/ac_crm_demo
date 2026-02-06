import { useState, useEffect } from 'react';
import { Card, Table, Tag, Button, Space, Badge, Statistic, Row, Col } from 'antd';
import { ShoppingOutlined, PlusOutlined, EyeOutlined } from '@ant-design/icons';
import { Link } from 'react-router-dom';
import { orderApi } from '../../services/api';

const statusColors: Record<string, string> = {
  draft: 'default',
  pending: 'processing',
  confirmed: 'blue',
  processing: 'orange',
  shipped: 'cyan',
  delivered: 'geekblue',
  completed: 'success',
  cancelled: 'error',
  refunded: 'purple',
};

const statusLabels: Record<string, string> = {
  draft: '草稿',
  pending: '待确认',
  confirmed: '已确认',
  processing: '处理中',
  shipped: '已发货',
  delivered: '已交付',
  completed: '已完成',
  cancelled: '已取消',
  refunded: '已退款',
};

const paymentStatusColors: Record<string, string> = {
  pending: 'default',
  partial: 'warning',
  paid: 'success',
  overdue: 'error',
  refunded: 'purple',
};

const paymentStatusLabels: Record<string, string> = {
  pending: '待支付',
  partial: '部分支付',
  paid: '已付清',
  overdue: '已逾期',
  refunded: '已退款',
};

export default function OrderList() {
  const [orders, setOrders] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 10, total: 0 });

  const fetchOrders = async (page = 1, pageSize = 10) => {
    setLoading(true);
    try {
      const res = await orderApi.list({ limit: pageSize, offset: (page - 1) * pageSize });
      setOrders(res.data.items || []);
      setPagination({ ...pagination, current: page, total: res.data.total });
    } catch (err) {
      console.error('Failed to fetch orders:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchOrders();
  }, []);

  const columns = [
    {
      title: '订单号',
      dataIndex: 'order_number',
      key: 'order_number',
      render: (text: string) => <strong>{text}</strong>,
    },
    {
      title: '客户',
      dataIndex: 'customer_name',
      key: 'customer_name',
    },
    {
      title: '标题',
      dataIndex: 'title',
      key: 'title',
      ellipsis: true,
    },
    {
      title: '金额',
      dataIndex: 'total_amount',
      key: 'total_amount',
      render: (amount: number) => `¥${amount?.toLocaleString() || 0}`,
    },
    {
      title: '订单状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Tag color={statusColors[status] || 'default'}>
          {statusLabels[status] || status}
        </Tag>
      ),
    },
    {
      title: '支付状态',
      dataIndex: 'payment_status',
      key: 'payment_status',
      render: (status: string) => (
        <Tag color={paymentStatusColors[status] || 'default'}>
          {paymentStatusLabels[status] || status}
        </Tag>
      ),
    },
    {
      title: '创建时间',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => date ? new Date(date).toLocaleDateString() : '-',
    },
    {
      title: '操作',
      key: 'action',
      render: () => (
        <Space>
          <Button type="link" icon={<EyeOutlined />} size="small">
            查看
          </Button>
        </Space>
      ),
    },
  ];

  // Calculate statistics
  const draftCount = orders.filter(o => o.status === 'draft').length;
  const processingCount = orders.filter(o => ['confirmed', 'processing', 'shipped'].includes(o.status)).length;
  const completedCount = orders.filter(o => o.status === 'completed').length;
  const totalAmount = orders.reduce((sum, o) => sum + (o.total_amount || 0), 0);

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0 }}>🛒 订单管理 (WS05)</h1>
          <p style={{ color: '#666', marginTop: 8 }}>管理客户订单、支付和交付流程</p>
        </div>
        <Link to="/orders/create">
          <Button type="primary" icon={<PlusOutlined />}>
            新建订单
          </Button>
        </Link>
      </div>

      {/* Statistics */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="草稿订单"
              value={draftCount}
              prefix={<ShoppingOutlined />}
              valueStyle={{ color: '#999' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="进行中"
              value={processingCount}
              prefix={<Badge status="processing" />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="已完成"
              value={completedCount}
              prefix={<Badge status="success" />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="订单总额"
              value={totalAmount}
              prefix="¥"
              precision={0}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Order List */}
      <Card>
        <Table
          columns={columns}
          dataSource={orders}
          rowKey="id"
          loading={loading}
          pagination={{
            ...pagination,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 条`,
          }}
          onChange={(page) => fetchOrders(page.current, page.pageSize)}
        />
      </Card>
    </div>
  );
}
