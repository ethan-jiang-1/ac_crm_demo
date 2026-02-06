import { Link } from 'react-router-dom';

export default function Home() {
  const isLoggedIn = !!localStorage.getItem('token');

  const modules = [
    {
      id: 'ws01',
      title: 'WS01 - 认证授权',
      status: '✅ 已完成',
      color: '#4caf50',
      features: [
        'SMS 验证码登录',
        'JWT Token 认证',
        'Token 自动刷新',
        '微信 OAuth (预留)',
        'RBAC 权限控制'
      ],
      link: '/login'
    },
    {
      id: 'ws02',
      title: 'WS02 - 客户管理',
      status: '✅ 已完成',
      color: '#4caf50',
      features: [
        '客户 360° 视图',
        '客户 CRUD 操作',
        '智能客户分级 (S/A/B/C)',
        '跟进历史时间轴',
        '数据权限隔离'
      ],
      link: '/customers'
    },
    {
      id: 'ws03',
      title: 'WS03 - 产品管理',
      status: '✅ 已完成',
      color: '#4caf50',
      features: [
        '产品目录 CRUD',
        '多级分类树',
        '产品上下架控制',
        '版本管理 (预留)',
        '定价模型设置'
      ],
      link: '/products'
    },
    {
      id: 'ws04',
      title: 'WS04 - 报价管理',
      status: '⏳ 待开发',
      color: '#9e9e9e',
      features: [
        '报价单创建',
        '复杂收费模型',
        '报价审批流程',
        '报价模板',
        '报价历史'
      ],
      link: null
    },
    {
      id: 'ws05',
      title: 'WS05 - 销售流程',
      status: '⏳ 待开发',
      color: '#9e9e9e',
      features: [
        '商机管理',
        '销售漏斗',
        '合同管理',
        '销售预测',
        '业绩追踪'
      ],
      link: null
    },
    {
      id: 'ws06',
      title: 'WS06 - 风险管控',
      status: '⏳ 待开发',
      color: '#9e9e9e',
      features: [
        '客户风险评分',
        '回款风险预警',
        '合同到期提醒',
        '客户流失预警',
        'AI 风险分析'
      ],
      link: null
    }
  ];

  return (
    <div style={{ padding: 40 }}>
      <h1 style={{ marginBottom: 10 }}>🏠 CRM 系统首页</h1>
      <p style={{ color: '#666', marginBottom: 40 }}>
        这是一个迭代展示版本，可以看到每个 WS (Work Stream) 的开发进度
      </p>

      {!isLoggedIn && (
        <div style={{ 
          padding: 20, 
          background: '#fff3e0', 
          borderRadius: 8, 
          marginBottom: 30,
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center'
        }}>
          <div>
            <strong>🔐 请先登录</strong>
            <p style={{ margin: '5px 0 0 0', color: '#666' }}>
              体验完整的客户管理和产品管理功能
            </p>
          </div>
          <Link 
            to="/login" 
            style={{ 
              background: '#1976d2', 
              color: 'white', 
              padding: '10px 20px',
              borderRadius: 4,
              textDecoration: 'none'
            }}
          >
            去登录
          </Link>
        </div>
      )}

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fill, minmax(350px, 1fr))',
        gap: 20 
      }}>
        {modules.map((module) => (
          <div 
            key={module.id}
            style={{
              background: 'white',
              borderRadius: 8,
              padding: 20,
              boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
              borderTop: `4px solid ${module.color}`
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 15 }}>
              <h3 style={{ margin: 0 }}>{module.title}</h3>
              <span style={{ 
                color: module.color,
                fontSize: 12,
                fontWeight: 'bold'
              }}>
                {module.status}
              </span>
            </div>

            <ul style={{ margin: 0, paddingLeft: 20, color: '#555' }}>
              {module.features.map((feature, i) => (
                <li key={i} style={{ marginBottom: 5 }}>{feature}</li>
              ))}
            </ul>

            {module.link && (
              <div style={{ marginTop: 15 }}>
                <Link 
                  to={module.link}
                  style={{
                    color: '#1976d2',
                    textDecoration: 'none',
                    fontSize: 14
                  }}
                >
                  查看详情 →
                </Link>
              </div>
            )}
          </div>
        ))}
      </div>

      <div style={{ marginTop: 40, padding: 20, background: '#f5f5f5', borderRadius: 8 }}>
        <h3>📊 项目统计</h3>
        <div style={{ display: 'flex', gap: 40, marginTop: 15 }}>
          <div>
            <div style={{ fontSize: 32, color: '#4caf50', fontWeight: 'bold' }}>3</div>
            <div style={{ color: '#666' }}>已完成模块</div>
          </div>
          <div>
            <div style={{ fontSize: 32, color: '#1976d2', fontWeight: 'bold' }}>88+</div>
            <div style={{ color: '#666' }}>API 端点</div>
          </div>
          <div>
            <div style={{ fontSize: 32, color: '#ff9800', fontWeight: 'bold' }}>3</div>
            <div style={{ color: '#666' }}>待开发模块</div>
          </div>
        </div>
      </div>
    </div>
  );
}
