import { useMemo, useState } from 'react';
import {
  Badge,
  Button,
  Card,
  Descriptions,
  Divider,
  Space,
  Table,
  Tag,
} from 'antd';
import { EyeOutlined, PlusOutlined, ShoppingOutlined } from '@ant-design/icons';
import DetailDrawer from '@/components/DetailDrawer';
import { EmptyState, ErrorAlert } from '@/components/PageStatus';
import StatsRow from '@/components/StatsRow';
import { useOrder, useOrders } from '@/hooks/useQueries';
import { usePagination } from '@/hooks/usePagination';
import { ORDER_STATUS, PAYMENT_STATUS, statusTag } from '@/types/constants';
import type { Order, OrderStatus, PaymentStatus } from '@/types/models';

// TRACE: FE-MODERN-001

const formatCurrency = (value?: number | null) =>
  value === null || value === undefined ? '-' : `¥${Number(value).toLocaleString()}`;

export default function OrderList() {
  const [detailOrderId, setDetailOrderId] = useState<string | null>(null);

  const { page, pageSize, apiParams, onChange } = usePagination(10);
  const { data, isLoading, error, refetch } = useOrders(apiParams);
  const { data: orderDetail, isLoading: detailLoading } = useOrder(detailOrderId);

  const orders = data?.items ?? [];
  const total = data?.total ?? orders.length;

  const stats = useMemo(() => {
    const draftCount = orders.filter(o => o.status === 'draft').length;
    const processingCount = orders.filter(o => ['confirmed', 'processing', 'shipped'].includes(o.status || '')).length;
    const completedCount = orders.filter(o => o.status === 'completed').length;
    const totalAmount = orders.reduce((sum, o) => sum + (o.total_amount || 0), 0);
    return { draftCount, processingCount, completedCount, totalAmount };
  }, [orders]);

  const errorMessage = error
    ? (error as any)?.response?.data?.detail || (error as Error).message || '加载失败'
    : '';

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
      render: (amount: number) => formatCurrency(amount),
    },
    {
      title: '订单状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: OrderStatus) => {
        const meta = status ? statusTag(ORDER_STATUS, status) : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '支付状态',
      dataIndex: 'payment_status',
      key: 'payment_status',
      render: (status: PaymentStatus) => {
        const meta = status ? statusTag(PAYMENT_STATUS, status) : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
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
      render: (_: any, record: Order) => (
        <Space>
          <Button type="link" icon={<EyeOutlined />} size="small" onClick={() => setDetailOrderId(record.id)}>
            查看
          </Button>
        </Space>
      ),
    },
  ];

  const statItems = [
    { title: '草稿订单', value: stats.draftCount, prefix: <ShoppingOutlined />, color: '#999' },
    { title: '进行中', value: stats.processingCount, prefix: <Badge status="processing" />, color: '#faad14' },
    { title: '已完成', value: stats.completedCount, prefix: <Badge status="success" />, color: '#52c41a' },
    { title: '订单总额', value: stats.totalAmount, prefix: '¥', precision: 0, color: '#1890ff' },
  ];

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0 }}>🛒 订单管理</h1>
          <p style={{ color: '#666', marginTop: 8 }}>管理客户订单、支付和交付流程</p>
        </div>
        <Button type="primary" icon={<PlusOutlined />} disabled>
          新建订单
        </Button>
      </div>

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <StatsRow items={statItems} loading={isLoading} />

      <Card>
        <Table
          columns={columns}
          dataSource={orders}
          rowKey="id"
          loading={isLoading}
          pagination={{
            current: page,
            pageSize,
            total,
            showSizeChanger: true,
            showTotal: (totalCount) => `共 ${totalCount} 条`,
            onChange,
          }}
          locale={{ emptyText: <EmptyState description="暂无订单数据" /> }}
        />
      </Card>

      <DetailDrawer
        title={orderDetail?.title || '订单详情'}
        open={!!detailOrderId}
        onClose={() => setDetailOrderId(null)}
        loading={detailLoading}
        width={600}
      >
        {orderDetail ? (
          <>
            <Descriptions column={2} bordered size="small">
              <Descriptions.Item label="订单号" span={2}>{orderDetail.order_number}</Descriptions.Item>
              <Descriptions.Item label="客户">{orderDetail.customer_name}</Descriptions.Item>
              <Descriptions.Item label="联系人">{orderDetail.customer_contact}</Descriptions.Item>
              <Descriptions.Item label="订单状态">
                <Tag color={statusTag(ORDER_STATUS, orderDetail.status || 'draft').color}>
                  {statusTag(ORDER_STATUS, orderDetail.status || 'draft').label}
                </Tag>
              </Descriptions.Item>
              <Descriptions.Item label="支付状态">
                <Tag color={statusTag(PAYMENT_STATUS, orderDetail.payment_status || 'pending').color}>
                  {statusTag(PAYMENT_STATUS, orderDetail.payment_status || 'pending').label}
                </Tag>
              </Descriptions.Item>
              <Descriptions.Item label="总金额">
                <strong style={{ color: '#1890ff' }}>{formatCurrency(orderDetail.total_amount)}</strong>
              </Descriptions.Item>
              <Descriptions.Item label="已付">{formatCurrency(orderDetail.paid_amount)}</Descriptions.Item>
              <Descriptions.Item label="待付">{formatCurrency(orderDetail.remaining_amount)}</Descriptions.Item>
              <Descriptions.Item label="税率">{orderDetail.tax_rate ?? '-'}%</Descriptions.Item>
              <Descriptions.Item label="说明" span={2}>{orderDetail.description || '-'}</Descriptions.Item>
            </Descriptions>
            {orderDetail.items?.length ? (
              <>
                <Divider />
                <h4>订单明细</h4>
                <Table
                  dataSource={orderDetail.items}
                  rowKey="id"
                  size="small"
                  pagination={false}
                  columns={[
                    { title: '名称', dataIndex: 'name', key: 'name' },
                    { title: '数量', dataIndex: 'quantity', key: 'qty', render: (v: number, r: any) => `${v} ${r.unit || ''}` },
                    { title: '单价', dataIndex: 'unit_price', key: 'price', render: (v: number) => formatCurrency(v) },
                    { title: '小计', dataIndex: 'total', key: 'total', render: (v: number) => formatCurrency(v) },
                  ]}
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
