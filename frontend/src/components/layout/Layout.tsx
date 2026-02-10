import { useMemo, useState } from 'react';
import type { ReactNode } from 'react';
import { Link, useLocation } from 'react-router-dom';
import {
  Layout as AntLayout,
  Menu,
  Button,
  Space,
  Typography,
  Tag,
  theme,
} from 'antd';
import type { MenuProps } from 'antd';
import {
  TeamOutlined,
  AppstoreOutlined,
  FileTextOutlined,
  ShoppingCartOutlined,
  FundOutlined,
  FunnelPlotOutlined,
  LineChartOutlined,
  BarChartOutlined,
  MobileOutlined,
  AlertOutlined,
  DollarOutlined,
  LoginOutlined,
  DashboardOutlined,
} from '@ant-design/icons';

const { Header, Sider, Content, Footer } = AntLayout;

const buildMenuItems = (isLoggedIn: boolean): MenuProps['items'] => {
  if (!isLoggedIn) {
    return [
      {
        key: '/login',
        icon: <LoginOutlined />,
        label: <Link to="/login">登录</Link>,
      },
    ];
  }

  return [
    {
      key: '/dashboard',
      icon: <DashboardOutlined />,
      label: <Link to="/dashboard">主页</Link>,
    },
    {
      key: '/customers',
      icon: <TeamOutlined />,
      label: <Link to="/customers">客户管理</Link>,
    },
    {
      key: '/products',
      icon: <AppstoreOutlined />,
      label: <Link to="/products">产品管理</Link>,
    },
    {
      key: '/quotes',
      icon: <FileTextOutlined />,
      label: <Link to="/quotes">报价管理</Link>,
    },
    {
      key: '/orders',
      icon: <ShoppingCartOutlined />,
      label: <Link to="/orders">订单管理</Link>,
    },
    {
      key: '/sales/opportunities',
      icon: <FundOutlined />,
      label: <Link to="/sales/opportunities">商机看板</Link>,
    },
    {
      key: '/sales/funnel',
      icon: <FunnelPlotOutlined />,
      label: <Link to="/sales/funnel">漏斗分析</Link>,
    },
    {
      key: '/sales/predictions',
      icon: <LineChartOutlined />,
      label: <Link to="/sales/predictions">业绩预测</Link>,
    },
    {
      key: '/analytics',
      icon: <BarChartOutlined />,
      label: <Link to="/analytics">数据分析</Link>,
    },
    {
      key: '/mobile',
      icon: <MobileOutlined />,
      label: <Link to="/mobile">移动外勤</Link>,
    },
    {
      key: '/risk',
      icon: <AlertOutlined />,
      label: <Link to="/risk">风险预警</Link>,
    },
    {
      key: '/finance',
      icon: <DollarOutlined />,
      label: <Link to="/finance">财务应收</Link>,
    },
  ];
};

export default function Layout({ children }: { children: ReactNode }) {
  const location = useLocation();
  const { token } = theme.useToken();
  const isLoggedIn = !!localStorage.getItem('token');
  const isDevMode = localStorage.getItem('devMode') === 'true';

  const [collapsed, setCollapsed] = useState(false);

  const menuItems = useMemo(() => buildMenuItems(isLoggedIn), [isLoggedIn]);
  const selectedKey = useMemo(() => {
    const path = location.pathname;
    if (path.startsWith('/sales/opportunities')) return '/sales/opportunities';
    if (path.startsWith('/sales/funnel')) return '/sales/funnel';
    if (path.startsWith('/sales/predictions')) return '/sales/predictions';
    if (path.startsWith('/quotes/share')) return '';
    return path === '/' ? '/dashboard' : path;
  }, [location.pathname]);

  const selectedKeys = selectedKey ? [selectedKey] : [];

  // 获取用户信息
  const userInfoStr = localStorage.getItem('userInfo');
  const userInfo = userInfoStr ? JSON.parse(userInfoStr) : null;

  const handleLogout = () => {
    localStorage.clear();
    window.location.href = '/login';
  };

  return (
    <AntLayout style={{ minHeight: '100vh' }}>
      <Sider
        collapsible
        collapsed={collapsed}
        onCollapse={setCollapsed}
        breakpoint="lg"
        collapsedWidth={64}
        theme="light"
      >
        <div style={{
          height: 56,
          display: 'flex',
          alignItems: 'center',
          justifyContent: collapsed ? 'center' : 'flex-start',
          padding: collapsed ? 0 : '0 16px',
          fontWeight: 700,
          color: token.colorPrimary,
        }}>
          <Link to="/dashboard" style={{ color: token.colorPrimary, textDecoration: 'none' }}>
            {collapsed ? 'CRM' : 'CRM 管理系统'}
          </Link>
        </div>
        <Menu
          mode="inline"
          selectedKeys={selectedKeys}
          items={menuItems}
        />
      </Sider>
      <AntLayout>
        <Header style={{
          background: token.colorPrimary,
          padding: '0 20px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
        }}>
          <Typography.Text style={{ color: '#fff', fontSize: 16, fontWeight: 600 }}>
            智能 CRM 工作台
          </Typography.Text>
          <Space align="center" size={16}>
            {isLoggedIn && userInfo && (
              <Space size={8}>
                <Typography.Text style={{ color: '#fff' }}>👤 {userInfo.name}</Typography.Text>
                {isDevMode && <Tag color="orange">DEV</Tag>}
              </Space>
            )}
            {isLoggedIn ? (
              <Button size="small" onClick={handleLogout}>
                退出登录
              </Button>
            ) : (
              <Button size="small" type="primary" href="/login">
                登录
              </Button>
            )}
          </Space>
        </Header>
        <Content style={{ background: token.colorBgLayout }}>
          {children}
        </Content>
        <Footer style={{ textAlign: 'center', color: token.colorTextSecondary }}>
          CRM 管理系统 | 智能 CRM 解决方案 | 后端 API: http://localhost:8000
        </Footer>
      </AntLayout>
    </AntLayout>
  );
}
