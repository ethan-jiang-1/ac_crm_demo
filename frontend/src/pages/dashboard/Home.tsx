import { Card, Row, Col, Statistic, Button } from 'antd';
import {
  UserOutlined,
  ShoppingOutlined,
  FileTextOutlined,
  DollarOutlined,
  BarChartOutlined,
} from '@ant-design/icons';
import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div style={{ padding: 24 }}>
      {/* 顶部欢迎 + 进度链接 */}
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        alignItems: 'center',
        marginBottom: 24 
      }}>
        <div>
          <h1 style={{ margin: 0 }}>🏠 欢迎使用 CRM 系统</h1>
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
              value={128}
              prefix={<UserOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="产品数量"
              value={45}
              prefix={<ShoppingOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="待处理报价"
              value={12}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="本月订单"
              value={8}
              prefix={<DollarOutlined />}
              valueStyle={{ color: '#722ed1' }}
            />
          </Card>
        </Col>
      </Row>

      {/* 快捷入口 */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={8}>
          <Link to="/customers">
            <Card hoverable>
              <h3>👥 客户管理</h3>
              <p style={{ color: '#666' }}>查看客户列表、客户画像、跟进记录</p>
            </Card>
          </Link>
        </Col>
        <Col span={8}>
          <Link to="/products">
            <Card hoverable>
              <h3>📦 产品管理</h3>
              <p style={{ color: '#666' }}>管理产品目录、分类、定价</p>
            </Card>
          </Link>
        </Col>
        <Col span={8}>
          <Link to="/progress">
            <Card hoverable>
              <h3>📊 项目进度</h3>
              <p style={{ color: '#666' }}>查看系统开发进度、功能规划</p>
            </Card>
          </Link>
        </Col>
      </Row>

      {/* 系统状态 */}
      <Card title="系统状态">
        <div style={{ display: 'flex', gap: 40 }}>
          <div>
            <h4 style={{ color: '#4caf50', marginBottom: 8 }}>✅ 已上线功能</h4>
            <ul style={{ color: '#666', paddingLeft: 20 }}>
              <li>客户 360° 视图管理</li>
              <li>跟进记录与历史</li>
              <li>产品目录与分类</li>
              <li>SMS 认证授权</li>
            </ul>
          </div>
          <div>
            <h4 style={{ color: '#ff9800', marginBottom: 8 }}>🔧 开发中</h4>
            <ul style={{ color: '#666', paddingLeft: 20 }}>
              <li>报价单管理</li>
              <li>订单处理流程</li>
              <li>销售漏斗分析</li>
            </ul>
          </div>
        </div>
      </Card>
    </div>
  );
}
