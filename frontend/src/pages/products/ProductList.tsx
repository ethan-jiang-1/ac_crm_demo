import { useMemo } from 'react';
import { Badge, Button, Card, Table, Tag, message } from 'antd';
import {
  AppstoreOutlined,
  CheckCircleOutlined,
  StopOutlined,
  TagOutlined,
} from '@ant-design/icons';
import StatsRow from '@/components/StatsRow';
import PageHeader from '@/components/PageHeader';
import { EmptyState, ErrorAlert } from '@/components/PageStatus';
import { usePagination } from '@/hooks/usePagination';
import { useProductCategories, useProducts, useUpdateProductStatus } from '@/hooks/useQueries';
import {
  PRICING_MODEL_LABELS,
  PRODUCT_STATUS,
  PRODUCT_TYPE_ICONS,
  PRODUCT_TYPE_LABELS,
  statusTag,
} from '@/types/constants';
import type { Product, ProductStatus } from '@/types/models';

// TRACE: FE-MODERN-001

export default function ProductList() {
  const { page, pageSize, apiParams, onChange } = usePagination(10);
  const { data, isLoading, error, refetch } = useProducts(apiParams);
  const { data: categories = [] } = useProductCategories();
  const updateStatus = useUpdateProductStatus();

  const products = data?.items ?? [];
  const total = data?.total ?? products.length;

  const stats = useMemo(() => {
    const activeCount = products.filter((p) => p.status === 'active').length;
    const inactiveCount = products.filter((p) => p.status === 'inactive').length;
    return {
      total: products.length,
      active: activeCount,
      inactive: inactiveCount,
      categories: categories.length,
    };
  }, [products, categories]);

  const errorMessage = error
    ? (error as any)?.response?.data?.detail || (error as Error).message || '加载失败'
    : '';

  const handleToggleStatus = async (record: Product) => {
    if (!record?.id) return;
    const nextStatus: ProductStatus = record.status === 'active' ? 'inactive' : 'active';
    try {
      await updateStatus.mutateAsync({ id: record.id, status: nextStatus });
      message.success(nextStatus === 'active' ? '产品已上架' : '产品已下架');
    } catch (err: any) {
      message.error(err?.response?.data?.detail || err?.message || '状态更新失败');
    }
  };

  const columns = [
    {
      title: '产品',
      dataIndex: 'name',
      key: 'name',
      render: (name: string, record: Product) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <span style={{ fontSize: 24 }}>{PRODUCT_TYPE_ICONS[record.product_type || ''] || '📦'}</span>
          <div>
            <div style={{ fontWeight: 500 }}>{name}</div>
            <div style={{ fontSize: 12, color: '#999' }}>{record.code || '-'}</div>
          </div>
        </div>
      ),
    },
    {
      title: '类型',
      dataIndex: 'product_type',
      key: 'type',
      render: (type: string) => (
        <Tag>{PRODUCT_TYPE_LABELS[type] || type || '-'}</Tag>
      ),
    },
    {
      title: '定价模式',
      dataIndex: 'pricing_model',
      key: 'pricing',
      render: (model: string) => (
        <Tag color="blue">{PRICING_MODEL_LABELS[model] || model || '-'}</Tag>
      ),
    },
    {
      title: '版本',
      dataIndex: 'version',
      key: 'version',
      render: (version: string) => (
        <Tag color="geekblue">{version || '-'}</Tag>
      ),
    },
    {
      title: '价格',
      dataIndex: 'base_price',
      key: 'price',
      render: (price: number) => (
        <span style={{ fontWeight: 500, color: '#f5222d' }}>
          ¥{price?.toLocaleString() || 0}
        </span>
      ),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: ProductStatus) => {
        const meta = status ? statusTag(PRODUCT_STATUS, status) : { label: '-', color: 'default' };
        return <Badge status={status === 'active' ? 'success' : 'default'} text={meta.label} />;
      },
    },
    {
      title: '操作',
      key: 'action',
      render: (_: any, record: Product) => (
        <Button
          type="link"
          size="small"
          loading={updateStatus.isPending}
          onClick={() => handleToggleStatus(record)}
        >
          {record.status === 'active' ? '下架' : '上架'}
        </Button>
      ),
    },
  ];

  const statItems = [
    { title: '产品总数', value: stats.total, prefix: <AppstoreOutlined /> },
    { title: '已上架', value: stats.active, color: '#52c41a', prefix: <CheckCircleOutlined /> },
    { title: '已下架', value: stats.inactive, color: '#999', prefix: <StopOutlined /> },
    { title: '分类数量', value: stats.categories, prefix: <TagOutlined /> },
  ];

  return (
    <div style={{ padding: 24 }}>
      <PageHeader
        title="产品管理"
        subtitle="维护产品目录、分类与定价策略"
        actions={(
          <Button type="primary">+ 新建产品</Button>
        )}
      />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <StatsRow items={statItems} loading={isLoading} />

      <Card title="产品分类" style={{ marginBottom: 24 }}>
        <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
          {categories.length ? (
            categories.map((cat) => (
              <Tag key={cat.id} color="blue" style={{ padding: '4px 12px', fontSize: 14 }}>
                {cat.name}
              </Tag>
            ))
          ) : (
            <span style={{ color: '#999' }}>暂无分类</span>
          )}
        </div>
      </Card>

      <Card title="产品列表">
        <Table
          dataSource={products}
          columns={columns}
          rowKey="id"
          loading={isLoading}
          pagination={{
            current: page,
            pageSize,
            total,
            onChange,
          }}
          locale={{ emptyText: <EmptyState description="暂无产品数据" /> }}
        />
      </Card>
    </div>
  );
}
