import { useState, useEffect } from 'react';
import { customerApi } from '../../services/api';

export default function CustomerList() {
  const [customers, setCustomers] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [showCreate, setShowCreate] = useState(false);
  const [newCustomer, setNewCustomer] = useState({ name: '', phone: '', industry: '' });
  const [detail, setDetail] = useState<any>(null);

  const loadCustomers = async () => {
    setLoading(true);
    try {
      const res = await customerApi.list();
      setCustomers(res.data.items || []);
    } catch (err) {
      console.error('加载客户失败', err);
    } finally {
      setLoading(false);
    }
  };

  const createCustomer = async () => {
    try {
      await customerApi.create(newCustomer);
      setShowCreate(false);
      setNewCustomer({ name: '', phone: '', industry: '' });
      loadCustomers();
    } catch (err) {
      alert('创建失败: ' + JSON.stringify(err));
    }
  };

  const viewDetail = async (id: string) => {
    try {
      const res = await customerApi.get(id);
      setDetail(res.data.data);
    } catch (err) {
      alert('获取详情失败');
    }
  };

  useEffect(() => {
    loadCustomers();
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
        <h1>客户管理 (WS02)</h1>
        <button onClick={() => setShowCreate(true)} style={{ padding: '8px 16px' }}>
          + 新建客户
        </button>
      </div>

      {showCreate && (
        <div style={{ padding: 20, background: '#f5f5f5', borderRadius: 8, marginBottom: 20 }}>
          <h3>新建客户</h3>
          <div style={{ display: 'grid', gap: 10, gridTemplateColumns: '1fr 1fr 1fr', marginBottom: 15 }}>
            <input
              placeholder="客户名称"
              value={newCustomer.name}
              onChange={(e) => setNewCustomer({ ...newCustomer, name: e.target.value })}
              style={{ padding: 8 }}
            />
            <input
              placeholder="手机号"
              value={newCustomer.phone}
              onChange={(e) => setNewCustomer({ ...newCustomer, phone: e.target.value })}
              style={{ padding: 8 }}
            />
            <input
              placeholder="行业"
              value={newCustomer.industry}
              onChange={(e) => setNewCustomer({ ...newCustomer, industry: e.target.value })}
              style={{ padding: 8 }}
            />
          </div>
          <div style={{ display: 'flex', gap: 10 }}>
            <button onClick={createCustomer}>创建</button>
            <button onClick={() => setShowCreate(false)}>取消</button>
          </div>
        </div>
      )}

      {detail && (
        <div style={{ padding: 20, background: '#e3f2fd', borderRadius: 8, marginBottom: 20 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <h3>客户详情: {detail.name}</h3>
            <button onClick={() => setDetail(null)}>关闭</button>
          </div>
          <p><strong>ID:</strong> {detail.id}</p>
          <p><strong>行业:</strong> {detail.industry}</p>
          <p><strong>状态:</strong> {detail.status}</p>
          <p><strong>分级:</strong> {detail.tier}</p>
          <p><strong>创建时间:</strong> {detail.created_at}</p>
          {detail.follow_ups && (
            <div>
              <strong>跟进记录 ({detail.follow_ups.length}):</strong>
              <ul>
                {detail.follow_ups.map((f: any, i: number) => (
                  <li key={i}>{f.follow_up_type}: {f.content}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}

      {loading ? (
        <p>加载中...</p>
      ) : (
        <table style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead>
            <tr style={{ background: '#f5f5f5' }}>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>名称</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>行业</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>状态</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>分级</th>
              <th style={{ padding: 12, textAlign: 'left', borderBottom: '1px solid #ddd' }}>操作</th>
            </tr>
          </thead>
          <tbody>
            {customers.length === 0 && (
              <tr>
                <td colSpan={5} style={{ padding: 20, textAlign: 'center', color: '#999' }}>
                  暂无客户数据，请创建第一个客户
                </td>
              </tr>
            )}
            {customers.map((c) => (
              <tr key={c.id}>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>{c.name}</td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>{c.industry}</td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>{c.status}</td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>
                  <span style={{
                    padding: '2px 8px',
                    borderRadius: 4,
                    background: c.tier === 'S' ? '#ff5722' : c.tier === 'A' ? '#ff9800' : '#9e9e9e',
                    color: 'white',
                    fontSize: 12
                  }}>
                    {c.tier}
                  </span>
                </td>
                <td style={{ padding: 12, borderBottom: '1px solid #eee' }}>
                  <button onClick={() => viewDetail(c.id)}>详情</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      <div style={{ marginTop: 30, padding: 15, background: '#f5f5f5', borderRadius: 4 }}>
        <strong>功能说明 (WS02):</strong>
        <ul>
          <li>客户 360° 视图 - 基本信息 + 跟进记录</li>
          <li>智能客户分级 (S/A/B/C)</li>
          <li>客户状态管理 (潜在/跟进中/已签约等)</li>
          <li>跟进历史时间轴</li>
        </ul>
      </div>
    </div>
  );
}
