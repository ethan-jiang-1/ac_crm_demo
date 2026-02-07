import { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, Button, Alert } from 'antd';
import {
  UserOutlined,
  ShoppingOutlined,
  FileTextOutlined,
  DollarOutlined,
  BarChartOutlined,
} from '@ant-design/icons';
import { Link } from 'react-router-dom';
import { customerApi, productApi, orderApi } from '../../services/api';
import { diagnostic } from '../../services/diagnostic';
import DiagnosticPanel from '../../components/DiagnosticPanel';

export default function Home() {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [stats, setStats] = useState({
    customers: 0,
    products: 0,
    orders: 0,
    revenue: 0
  });

  const loadStats = async () => {
    setLoading(true);
    setError(null);
    
    diagnostic.log('Home', 'Loading dashboard stats...', 'debug');
    
    try {
      // Parallel data fetching
      const [customersRes, productsRes, ordersRes] = await Promise.all([
        customerApi.list().catch(err => {
          diagnostic.log('Home', 'Failed to load customers', 'error', err);
          return { data: { items: [], total: 0 } };
        }),
        productApi.list().catch(err => {
          diagnostic.log('Home', 'Failed to load products', 'error', err);
          return { data: { items: [], total: 0 } };
        }),
        orderApi.list().catch(err => {
          diagnostic.log('Home', 'Failed to load orders', 'error', err);
          return { data: { items: [], total: 0 } };
        })
      ]);

      const customers = customersRes.data?.items || [];
      const products = productsRes.data?.items || [];
      const orders = ordersRes.data?.items || [];
      
      // Calculate total revenue
      const revenue = orders.reduce((sum: number, order: any) => sum + (order.paid_amount || 0), 0);
      
      setStats({
        customers: customers.length,
        products: products.length,
        orders: orders.length,
        revenue
      });
      
      diagnostic.log('Home', 'Dashboard stats loaded', 'info', {
        data: {
          customers: customers.length,
          products: products.length,
          orders: orders.length,
          revenue
        }
      });
      
    } catch (err: any) {
      const message = err.message || 'Unknown error';
      setError(message);
      diagnostic.log('Home', 'Failed to load dashboard', 'error', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadStats();
  }, []);

  return (
    <div style={{ padding: 24 }}>
      {/* Diagnostic Panel */}
      <DiagnosticPanel />
      
      {/* Error Alert */}
      {error && (
        <Alert
          message="数据加载失败"
          description={error}
          type="error"
          showIcon
          style={{ marginBottom: 16 }}
          action={
            <Button size="small" type="primary" onClick={loadStats}>
              重试
            </Button>
          }
        />
      )}
      
      {/* 顶部欢迎 */}
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        alignItems: 'center',
        marginBottom: 24 
      }}>
        <div>
          <h1 style={{ margin: 0 }}>欢迎使用 CRM 系统</h1>
          <p style={{ color: '#666', margin: '8px 0 0 0' }}>
            智能客户关系管理平台
          </p>
        </div>
        <Link to="/progress">
          <Button icon={<BarChartOutlined />}>
            查看项目进度
          </Button>
        </Link>
      </div>
      
      {/* 核心指标 */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="客户总数"
              value={stats.customers}
              prefix={<UserOutlined />}
              valueStyle={{ color: '#1890ff' }}
              loading={loading}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="产品数量"
              value={stats.products}
              prefix={<ShoppingOutlined />}
              valueStyle={{ color: '#52c41a' }}
              loading={loading}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="订单数量"
              value={stats.orders}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#faad14' }}
              loading={loading}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="已收金额"
              value={stats.revenue}
              prefix={<DollarOutlined />}
              valueStyle={{ color: '#722ed1' }}
              precision={2}
              loading={loading}
            />
          </Card>
        </Col>
      </Row>

      {/* 快捷入口 */}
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
