import { Link, useLocation } from 'react-router-dom';

export default function Layout({ children }: { children: React.ReactNode }) {
  const location = useLocation();
  const isLoggedIn = !!localStorage.getItem('token');

  const menuItems = [
    { path: '/', label: '🏠 首页', show: true },
    { path: '/login', label: '🔐 登录 (WS01)', show: !isLoggedIn },
    { path: '/customers', label: '👥 客户 (WS02)', show: isLoggedIn },
    { path: '/products', label: '📦 产品 (WS03)', show: isLoggedIn },
  ];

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
        <div style={{ fontSize: 20, fontWeight: 'bold' }}>CRM 管理系统</div>
        <div>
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
          {menuItems.filter(item => item.show).map((item) => (
            <Link
              key={item.path}
              to={item.path}
              style={{
                display: 'block',
                padding: '12px 20px',
                color: location.pathname === item.path ? '#1976d2' : '#333',
                background: location.pathname === item.path ? '#e3f2fd' : 'transparent',
                textDecoration: 'none',
                fontWeight: location.pathname === item.path ? 'bold' : 'normal',
                borderLeft: location.pathname === item.path ? '3px solid #1976d2' : '3px solid transparent'
              }}
            >
              {item.label}
            </Link>
          ))}

          <div style={{ marginTop: 40, padding: '0 20px' }}>
            <div style={{ fontSize: 12, color: '#666', marginBottom: 10 }}>
              <strong>已完成功能:</strong>
            </div>
            <div style={{ fontSize: 12, color: '#4caf50' }}>
              ✅ WS01 认证授权<br/>
              ✅ WS02 客户管理<br/>
              ✅ WS03 产品管理<br/>
            </div>
          </div>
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
        CRM 管理系统 | 迭代展示版本 | 后端 API: http://localhost:8000
      </footer>
    </div>
  );
}
