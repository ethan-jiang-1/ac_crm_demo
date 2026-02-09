import { Link, useLocation } from 'react-router-dom';

export default function Layout({ children }: { children: React.ReactNode }) {
  const location = useLocation();
  const isLoggedIn = !!localStorage.getItem('token');
  const isDevMode = localStorage.getItem('devMode') === 'true';
  
  // 获取用户信息
  const userInfoStr = localStorage.getItem('userInfo');
  const userInfo = userInfoStr ? JSON.parse(userInfoStr) : null;

  const handleLogout = () => {
    localStorage.clear();
    window.location.href = '/';
  };

  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      {/* Header */}
      <header style={{ 
        background: '#1976d2', 
        color: 'white', 
        padding: '15px 20px',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center'
      }}>
        <div style={{ fontSize: 20, fontWeight: 'bold' }}>
          <Link to="/" style={{ color: 'white', textDecoration: 'none' }}>
            CRM 管理系统
          </Link>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          {isLoggedIn && userInfo && (
            <span style={{ fontSize: 14 }}>
              👤 {userInfo.name}
              {isDevMode && (
                <span style={{ 
                  marginLeft: 8, 
                  padding: '2px 6px', 
                  background: '#ff9800', 
                  borderRadius: 4,
                  fontSize: 10,
                }}>
                  DEV
                </span>
              )}
            </span>
          )}
          {isLoggedIn ? (
            <button 
              onClick={handleLogout}
              style={{ 
                background: 'transparent', 
                border: '1px solid white', 
                color: 'white',
                padding: '5px 15px',
                borderRadius: 4,
                cursor: 'pointer'
              }}
            >
              退出登录
            </button>
          ) : (
            <Link to="/login" style={{ color: 'white', textDecoration: 'none' }}>
              登录
            </Link>
          )}
        </div>
      </header>

      <div style={{ display: 'flex', flex: 1 }}>
        {/* Sidebar */}
        <nav style={{ 
          width: 220, 
          background: '#f5f5f5', 
          borderRight: '1px solid #ddd',
          padding: '20px 0'
        }}>
          {/* 公开页面 - 不需要登录 */}
          <Link
            to="/progress"
            style={{
              display: 'block',
              padding: '12px 20px',
              color: location.pathname === '/progress' ? '#1976d2' : '#333',
              background: location.pathname === '/progress' ? '#e3f2fd' : 'transparent',
              textDecoration: 'none',
              fontWeight: location.pathname === '/progress' ? 'bold' : 'normal',
              borderLeft: location.pathname === '/progress' ? '3px solid #1976d2' : '3px solid transparent'
            }}
          >
            📊 项目进度
          </Link>

          {!isLoggedIn && (
            <Link
              to="/login"
              style={{
                display: 'block',
                padding: '12px 20px',
                color: location.pathname === '/login' ? '#1976d2' : '#333',
                background: location.pathname === '/login' ? '#e3f2fd' : 'transparent',
                textDecoration: 'none',
                fontWeight: location.pathname === '/login' ? 'bold' : 'normal',
                borderLeft: location.pathname === '/login' ? '3px solid #1976d2' : '3px solid transparent'
              }}
            >
              🔐 登录
            </Link>
          )}

          {/* 需要登录的页面 */}
          {isLoggedIn && (
            <>
              <Link
                to="/customers"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/customers' ? '#1976d2' : '#333',
                  background: location.pathname === '/customers' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/customers' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/customers' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                👥 客户管理
              </Link>
              <Link
                to="/products"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/products' ? '#1976d2' : '#333',
                  background: location.pathname === '/products' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/products' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/products' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                📦 产品管理
              </Link>
              <Link
                to="/quotes"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/quotes' ? '#1976d2' : '#333',
                  background: location.pathname === '/quotes' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/quotes' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/quotes' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                📄 报价管理
              </Link>
              <Link
                to="/orders"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/orders' ? '#1976d2' : '#333',
                  background: location.pathname === '/orders' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/orders' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/orders' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                🛒 订单管理
              </Link>
              <Link
                to="/sales/opportunities"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname.startsWith('/sales/opportunities') ? '#1976d2' : '#333',
                  background: location.pathname.startsWith('/sales/opportunities') ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname.startsWith('/sales/opportunities') ? 'bold' : 'normal',
                  borderLeft: location.pathname.startsWith('/sales/opportunities') ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                🎯 商机看板
              </Link>
              <Link
                to="/sales/funnel"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname.startsWith('/sales/funnel') ? '#1976d2' : '#333',
                  background: location.pathname.startsWith('/sales/funnel') ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname.startsWith('/sales/funnel') ? 'bold' : 'normal',
                  borderLeft: location.pathname.startsWith('/sales/funnel') ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                🧭 漏斗分析
              </Link>
              <Link
                to="/sales/predictions"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname.startsWith('/sales/predictions') ? '#1976d2' : '#333',
                  background: location.pathname.startsWith('/sales/predictions') ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname.startsWith('/sales/predictions') ? 'bold' : 'normal',
                  borderLeft: location.pathname.startsWith('/sales/predictions') ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                📈 业绩预测
              </Link>
              <Link
                to="/analytics"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/analytics' ? '#1976d2' : '#333',
                  background: location.pathname === '/analytics' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/analytics' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/analytics' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                📊 数据分析
              </Link>
              <Link
                to="/mobile"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/mobile' ? '#1976d2' : '#333',
                  background: location.pathname === '/mobile' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/mobile' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/mobile' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                📱 移动外勤
              </Link>
              <Link
                to="/risk"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/risk' ? '#1976d2' : '#333',
                  background: location.pathname === '/risk' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/risk' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/risk' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                ⚠️ 风险预警
              </Link>
              <Link
                to="/finance"
                style={{
                  display: 'block',
                  padding: '12px 20px',
                  color: location.pathname === '/finance' ? '#1976d2' : '#333',
                  background: location.pathname === '/finance' ? '#e3f2fd' : 'transparent',
                  textDecoration: 'none',
                  fontWeight: location.pathname === '/finance' ? 'bold' : 'normal',
                  borderLeft: location.pathname === '/finance' ? '3px solid #1976d2' : '3px solid transparent'
                }}
              >
                💰 财务应收
              </Link>
            </>
          )}


        </nav>

        {/* Main Content */}
        <main style={{ flex: 1, background: '#fafafa' }}>
          {children}
        </main>
      </div>

      {/* Footer */}
      <footer style={{ 
        background: '#333', 
        color: '#999', 
        padding: 15, 
        textAlign: 'center',
        fontSize: 12 
      }}>
        CRM 管理系统 | 智能 CRM 解决方案 | 后端 API: http://localhost:8000
      </footer>
    </div>
  );
}
