import { useMemo } from 'react';
import { Card, Row, Col } from 'antd';
import {
  DollarOutlined,
  FileTextOutlined,
  ShoppingOutlined,
  UserOutlined,
} from '@ant-design/icons';
import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import StatsRow from '@/components/StatsRow';
import { ErrorAlert } from '@/components/PageStatus';
import { customerApi, orderApi, productApi } from '@/services/api';
import DiagnosticPanel from '@/components/DiagnosticPanel';
import type { Order } from '@/types/models';

// TRACE: FE-MODERN-001

interface DashboardStats {
  customers: number;
  products: number;
  orders: number;
  revenue: number;
}

const emptyStats: DashboardStats = {
  customers: 0,
  products: 0,
  orders: 0,
  revenue: 0,
};

export default function Home() {
  const { data, isLoading, error, refetch } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: async (): Promise<DashboardStats> => {
      const [customersRes, productsRes, ordersRes] = await Promise.allSettled([
        customerApi.list(),
        productApi.list(),
        orderApi.list(),
      ]);

      const customers = customersRes.status === 'fulfilled' ? (customersRes.value.data.items || []) : [];
      const products = productsRes.status === 'fulfilled' ? (productsRes.value.data.items || []) : [];
      const orders = ordersRes.status === 'fulfilled' ? (ordersRes.value.data.items || []) : [];

      const revenue = orders.reduce((sum: number, order: Order) => sum + (order.paid_amount || 0), 0);

      return {
        customers: customers.length,
        products: products.length,
        orders: orders.length,
        revenue,
      };
    },
  });

  const stats = data || emptyStats;

  const statItems = useMemo(() => ([
    { title: '客户总数', value: stats.customers, prefix: <UserOutlined />, color: '#1890ff' },
    { title: '产品数量', value: stats.products, prefix: <ShoppingOutlined />, color: '#52c41a' },
    { title: '订单数量', value: stats.orders, prefix: <FileTextOutlined />, color: '#faad14' },
    { title: '已收金额', value: stats.revenue, prefix: <DollarOutlined />, precision: 2, color: '#722ed1' },
  ]), [stats]);

  const errorMessage = error
    ? (error as any)?.response?.data?.detail || (error as Error).message || '加载失败'
    : '';

  return (
    <div style={{ padding: 24 }}>
      <DiagnosticPanel />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: 24,
      }}>
        <div>
          <h1 style={{ margin: 0 }}>欢迎使用 CRM 系统</h1>
          <p style={{ color: '#666', margin: '8px 0 0 0' }}>
            智能客户关系管理平台
          </p>
        </div>
      </div>

      <StatsRow items={statItems} loading={isLoading} />

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={8}>
          <Link to="/customers">
            <Card hoverable>
              <h3>客户管理</h3>
              <p style={{ color: '#666' }}>查看客户列表、客户画像、跟进记录</p>
            </Card>
          </Link>
        </Col>
        <Col span={8}>
          <Link to="/products">
            <Card hoverable>
              <h3>产品管理</h3>
              <p style={{ color: '#666' }}>管理产品目录、分类、定价</p>
            </Card>
          </Link>
        </Col>
        <Col span={8}>
          <Link to="/analytics">
            <Card hoverable>
              <h3>数据分析</h3>
              <p style={{ color: '#666' }}>销售漏斗、客户分析、报表导出</p>
            </Card>
          </Link>
        </Col>
      </Row>
    </div>
  );
}
