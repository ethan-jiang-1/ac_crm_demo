import { useState, useEffect } from 'react';
import { Card, Table, Tag, Button, Badge, Statistic, Row, Col } from 'antd';
import { 
  CheckCircleOutlined, 
  StopOutlined,
  TagOutlined,
  AppstoreOutlined
} from '@ant-design/icons';
import { productApi } from '../../services/api';



const statusLabels: Record<string, string> = {
  active: '上架',
  inactive: '下架',
  draft: '草稿',
};

const typeIcons: Record<string, string> = {
  software: '💻',
  hardware: '🔧',
  service: '📋',
};

export default function ProductList() {
  const [products, setProducts] = useState<any[]>([]);
  const [categories, setCategories] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState({ total: 0, active: 0, inactive: 0 });

  const loadProducts = async () => {
    setLoading(true);
    try {
      const res = await productApi.list();
      const items = res.data.items || [];
      setProducts(items);
      setStats({
        total: items.length,
        active: items.filter((p: any) => p.status === 'active').length,
        inactive: items.filter((p: any) => p.status === 'inactive').length,
      });
    } catch (err) {
      console.error('加载产品失败', err);
    } finally {
      setLoading(false);
    }
  };

  const loadCategories = async () => {
    try {
      const res = await productApi.getCategories();
      setCategories(res.data.data || []);
    } catch (err) {
      console.error('加载分类失败', err);
    }
  };

  useEffect(() => {
    loadProducts();
    loadCategories();
  }, []);

  const columns = [
    {
      title: '产品',
      dataIndex: 'name',
      key: 'name',
      render: (name: string, record: any) => (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <span style={{ fontSize: 24 }}>{typeIcons[record.product_type] || '📦'}</span>
          <div>
            <div style={{ fontWeight: 500 }}>{name}</div>
            <div style={{ fontSize: 12, color: '#999' }}>{record.code}</div>
          </div>
        </div>
      ),
    },
    {
      title: '类型',
      dataIndex: 'product_type',
      key: 'type',
      render: (type: string) => (
        <Tag>{type === 'software' ? '软件' : type === 'hardware' ? '硬件' : '服务'}</Tag>
      ),
    },
    {
      title: '定价模式',
      dataIndex: 'pricing_model',
      key: 'pricing',
      render: (model: string) => {
        const labels: Record<string, string> = {
          one_time: '一次性',
          subscription: '订阅制',
          usage_based: '按量计费',
        };
        return <Tag color="blue">{labels[model] || model}</Tag>;
      },
    },
    {
      title: '价格',
      dataIndex: 'base_price',
      key: 'price',
      render: (price: number) => (
        <span style={{ fontWeight: 500, color: '#f5222d' }}>
          ¥{price?.toLocaleString()}
        </span>
      ),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Badge 
          status={status === 'active' ? 'success' : 'default'} 
          text={statusLabels[status]}
        />
      ),
    },
    {
      title: '操作',
      key: 'action',
      render: (_: any, record: any) => (
        <Button type="link" size="small">
          {record.status === 'active' ? '下架' : '上架'}
        </Button>
      ),
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <h1 style={{ marginBottom: 24 }}>产品管理</h1>

      {/* Statistics */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic 
              title="产品总数" 
              value={stats.total}
              prefix={<AppstoreOutlined />}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="已上架" 
              value={stats.active}
              valueStyle={{ color: '#52c41a' }}
              prefix={<CheckCircleOutlined />}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="已下架" 
              value={stats.inactive}
              valueStyle={{ color: '#999' }}
              prefix={<StopOutlined />}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="分类数量" 
              value={categories.length}
              prefix={<TagOutlined />}
            />
          </Card>
        </Col>
      </Row>

      {/* Categories */}
      <Card title="产品分类" style={{ marginBottom: 24 }}>
        <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
          {categories.map((cat: any) => (
            <Tag key={cat.id} color="blue" style={{ padding: '4px 12px', fontSize: 14 }}>
              {cat.name}
            </Tag>
          ))}
        </div>
      </Card>

      {/* Products Table */}
      <Card
        title="产品列表"
        extra={<Button type="primary">+ 新建产品</Button>}
      >
        <Table
          dataSource={products}
          columns={columns}
          rowKey="id"
          loading={loading}
          pagination={{ pageSize: 10 }}
        />
      </Card>
    </div>
  );
}
