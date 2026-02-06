import { useState } from 'react';
import { authApi } from '../../services/api';

export default function Login() {
  const [phone, setPhone] = useState('13800138000');
  const [code, setCode] = useState('123456');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [step, setStep] = useState<'phone' | 'code'>('phone');
  const [token, setToken] = useState('');

  const sendCode = async () => {
    setLoading(true);
    setError('');
    try {
      await authApi.sendSMS(phone);
      setStep('code');
      alert('验证码已发送 (开发环境固定: 123456)');
    } catch (err: any) {
      setError(err.response?.data?.detail || '发送失败');
    } finally {
      setLoading(false);
    }
  };

  const login = async () => {
    setLoading(true);
    setError('');
    try {
      const res = await authApi.verifySMS(phone, code);
      const { access_token, refresh_token } = res.data;
      localStorage.setItem('token', access_token);
      localStorage.setItem('refreshToken', refresh_token);
      setToken(access_token);
      alert('登录成功！');
      window.location.href = '/';
    } catch (err: any) {
      setError(err.response?.data?.detail?.message || '登录失败');
    } finally {
      setLoading(false);
    }
  };

  if (token) {
    return (
      <div style={{ padding: 40, textAlign: 'center' }}>
        <h2>✅ 登录成功</h2>
        <p>Token: {token.slice(0, 20)}...</p>
        <button onClick={() => { localStorage.clear(); window.location.reload(); }}>
          退出登录
        </button>
      </div>
    );
  }

  return (
    <div style={{ maxWidth: 400, margin: '100px auto', padding: 40, border: '1px solid #ddd', borderRadius: 8 }}>
      <h1 style={{ textAlign: 'center', marginBottom: 30 }}>CRM 登录 (WS01)</h1>
      
      {error && (
        <div style={{ padding: 10, background: '#ffebee', color: '#c62828', borderRadius: 4, marginBottom: 20 }}>
          {error}
        </div>
      )}

      {step === 'phone' ? (
        <>
          <div style={{ marginBottom: 20 }}>
            <label>手机号</label>
            <input
              type="tel"
              value={phone}
              onChange={(e) => setPhone(e.target.value)}
              style={{ width: '100%', padding: 10, marginTop: 5, fontSize: 16 }}
              placeholder="请输入手机号"
            />
          </div>
          <button
            onClick={sendCode}
            disabled={loading}
            style={{ width: '100%', padding: 12, fontSize: 16, cursor: loading ? 'not-allowed' : 'pointer' }}
          >
            {loading ? '发送中...' : '发送验证码'}
          </button>
        </>
      ) : (
        <>
          <div style={{ marginBottom: 20 }}>
            <label>验证码 (开发环境: 123456)</label>
            <input
              type="text"
              value={code}
              onChange={(e) => setCode(e.target.value)}
              style={{ width: '100%', padding: 10, marginTop: 5, fontSize: 16 }}
              placeholder="请输入验证码"
            />
          </div>
          <button
            onClick={login}
            disabled={loading}
            style={{ width: '100%', padding: 12, fontSize: 16, cursor: loading ? 'not-allowed' : 'pointer', marginBottom: 10 }}
          >
            {loading ? '登录中...' : '登录'}
          </button>
          <button
            onClick={() => setStep('phone')}
            style={{ width: '100%', padding: 12, fontSize: 16 }}
          >
            返回
          </button>
        </>
      )}

      <div style={{ marginTop: 30, padding: 15, background: '#f5f5f5', borderRadius: 4, fontSize: 12 }}>
        <strong>功能说明 (WS01):</strong>
        <ul style={{ margin: '5px 0', paddingLeft: 20 }}>
          <li>SMS 验证码登录</li>
          <li>JWT Token 认证</li>
          <li>Token 自动刷新</li>
        </ul>
      </div>
    </div>
  );
}
