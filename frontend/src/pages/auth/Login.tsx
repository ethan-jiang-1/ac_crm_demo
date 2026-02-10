import { useState, useEffect } from 'react';
import { authApi } from '../../services/api';
import { Card, Tabs, Button, Input, Alert, Tag, Space, Typography, Checkbox, message } from 'antd';
import {
  MobileOutlined,
  SafetyOutlined,
  BugOutlined,
  UserOutlined,
  SettingOutlined,
  TeamOutlined,
  CustomerServiceOutlined,
} from '@ant-design/icons';
import { getErrorMessage } from '../../utils/errors';

const { Title, Text } = Typography;

// 开发环境角色配置
const DEV_ROLES = [
  {
    key: 'admin',
    name: '系统管理员',
    icon: <SettingOutlined />,
    color: 'red',
    desc: '所有权限，管理后台',
    mockToken: 'dev_token_admin_' + Date.now(),
    mockUser: { id: 1, name: 'Admin', phone: '13800000001', role: 'admin' },
  },
  {
    key: 'sales_manager',
    name: '销售经理',
    icon: <TeamOutlined />,
    color: 'blue',
    desc: '团队管理、业绩查看',
    mockToken: 'dev_token_manager_' + Date.now(),
    mockUser: { id: 2, name: 'Sales Manager', phone: '13800000002', role: 'sales_manager' },
  },
  {
    key: 'sales',
    name: '销售代表',
    icon: <UserOutlined />,
    color: 'green',
    desc: '客户管理、报价创建',
    mockToken: 'dev_token_sales_' + Date.now(),
    mockUser: { id: 3, name: 'Sales Rep', phone: '13800000003', role: 'sales' },
  },
  {
    key: 'customer_service',
    name: '客服人员',
    icon: <CustomerServiceOutlined />,
    color: 'orange',
    desc: '客户查询、跟进记录',
    mockToken: 'dev_token_cs_' + Date.now(),
    mockUser: { id: 4, name: 'Customer Service', phone: '13800000004', role: 'customer_service' },
  },
];

export default function Login() {
  const [activeTab, setActiveTab] = useState<'dev' | 'sms' | 'biometric'>('dev');
  const [phone, setPhone] = useState('13800138000');
  const [code, setCode] = useState('123456');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [step, setStep] = useState<'phone' | 'code'>('phone');
  const [isDevMode, setIsDevMode] = useState(false);
  const [enableBiometric, setEnableBiometric] = useState(false);
  const [biometricEnabled, setBiometricEnabled] = useState(false);
  const [biometricFails, setBiometricFails] = useState(0);

  // 检测是否为开发环境
  useEffect(() => {
    const hostname = window.location.hostname;
    const isLocal = hostname === 'localhost' || hostname === '127.0.0.1';
    setIsDevMode(isLocal);
    if (isLocal) {
      setActiveTab('dev');
    } else {
      setActiveTab('sms');
    }
  }, []);

  useEffect(() => {
    const enabled = localStorage.getItem('biometricEnabled') === 'true';
    const failCount = Number(localStorage.getItem('biometricFailCount') || 0);
    setBiometricEnabled(enabled);
    setEnableBiometric(enabled);
    setBiometricFails(Number.isNaN(failCount) ? 0 : failCount);
  }, []);

  // 开发环境快速登录
  const devLogin = (role: typeof DEV_ROLES[0]) => {
    // 存储模拟 token 和用户信息
    localStorage.setItem('token', role.mockToken);
    localStorage.setItem('refreshToken', role.mockToken + '_refresh');
    localStorage.setItem('userInfo', JSON.stringify(role.mockUser));
    localStorage.setItem('devMode', 'true');
    
    // 跳转到首页
    window.location.href = '/dashboard';
  };

  // SMS 发送验证码
  const sendCode = async () => {
    setLoading(true);
    setError('');
    try {
      await authApi.sendSMS(phone);
      setStep('code');
    } catch (err) {
      setError(getErrorMessage(err, '发送失败'));
    } finally {
      setLoading(false);
    }
  };

  // SMS 登录
  const login = async () => {
    setLoading(true);
    setError('');
    try {
      const res = await authApi.verifySMS(phone, code);
      const { access_token, refresh_token } = res.data;
      localStorage.setItem('token', access_token);
      localStorage.setItem('refreshToken', refresh_token);
      localStorage.removeItem('devMode');
      
      // 获取用户信息
      try {
        const userRes = await authApi.getMe();
        localStorage.setItem('userInfo', JSON.stringify(userRes.data));
      } catch (e) {
        // 忽略获取用户信息失败
      }

      if (enableBiometric) {
        localStorage.setItem('biometricEnabled', 'true');
        localStorage.setItem('biometricFailCount', '0');
        setBiometricEnabled(true);
        setBiometricFails(0);
      } else {
        localStorage.removeItem('biometricEnabled');
        localStorage.removeItem('biometricFailCount');
        setBiometricEnabled(false);
        setBiometricFails(0);
      }
      
      window.location.href = '/dashboard';
    } catch (err) {
      setError(getErrorMessage(err, '登录失败'));
    } finally {
      setLoading(false);
    }
  };

  const handleBiometricLogin = () => {
    if (biometricFails >= 3) {
      message.error('生物识别失败次数过多，请使用短信登录');
      setActiveTab('sms');
      return;
    }

    const token = localStorage.getItem('token');
    if (!token) {
      message.warning('请先使用短信登录并开启生物识别');
      setActiveTab('sms');
      return;
    }

    const ok = window.confirm('模拟生物识别验证？');
    if (ok) {
      localStorage.setItem('biometricFailCount', '0');
      setBiometricFails(0);
      window.location.href = '/dashboard';
      return;
    }

    const nextFails = biometricFails + 1;
    localStorage.setItem('biometricFailCount', String(nextFails));
    setBiometricFails(nextFails);
    if (nextFails >= 3) {
      message.error('生物识别失败次数过多，请使用短信登录');
      setActiveTab('sms');
    } else {
      message.warning(`生物识别失败，还剩 ${3 - nextFails} 次机会`);
    }
  };

  const items = [
    {
      key: 'dev',
      label: (
        <span>
          <BugOutlined /> 开发登录
          <Tag color="orange" style={{ marginLeft: 8 }}>DEV</Tag>
        </span>
      ),
      children: (
        <div>
          <Alert
            message="开发环境快速登录"
            description="此功能仅在本地开发环境可用。生产环境会自动隐藏此选项。"
            type="warning"
            showIcon
            style={{ marginBottom: 24 }}
          />
          
          <Space direction="vertical" style={{ width: '100%' }} size="large">
            {DEV_ROLES.map(role => (
              <Card
                key={role.key}
                hoverable
                onClick={() => devLogin(role)}
                size="small"
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
                  <div style={{ 
                    width: 48, 
                    height: 48, 
                    borderRadius: 24, 
                    background: `${role.color}15`,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontSize: 24,
                    color: role.color,
                  }}>
                    {role.icon}
                  </div>
                  <div style={{ flex: 1 }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                      <Text strong>{role.name}</Text>
                      <Tag color={role.color}>{role.key}</Tag>
                    </div>
                    <Text type="secondary" style={{ fontSize: 12 }}>
                      {role.desc}
                    </Text>
                  </div>
                  <Button type="primary" ghost>
                    一键登录
                  </Button>
                </div>
              </Card>
            ))}
          </Space>

          <div style={{ marginTop: 24, padding: 12, background: '#f6ffed', borderRadius: 4 }}>
            <Text type="success" style={{ fontSize: 12 }}>
              <BugOutlined /> 提示：开发登录会生成模拟 Token，跳过后端验证，直接进入系统
            </Text>
          </div>
        </div>
      ),
    },
    ...(biometricEnabled ? [
      {
        key: 'biometric',
        label: (
          <span>
            <SafetyOutlined /> 生物识别
          </span>
        ),
        children: (
          <div>
            <Alert
              message="生物识别登录（模拟）"
              description="用于演示二次验证流程，失败 3 次将回退到短信登录。"
              type="info"
              showIcon
              style={{ marginBottom: 16 }}
            />
            <Space direction="vertical" style={{ width: '100%' }} size="middle">
              <Button type="primary" size="large" block onClick={handleBiometricLogin}>
                使用生物识别登录
              </Button>
              <Button
                size="large"
                block
                onClick={() => {
                  localStorage.removeItem('biometricEnabled');
                  localStorage.removeItem('biometricFailCount');
                  setBiometricEnabled(false);
                  setEnableBiometric(false);
                  setBiometricFails(0);
                  setActiveTab('sms');
                }}
              >
                关闭生物识别
              </Button>
            </Space>
            <div style={{ marginTop: 16, fontSize: 12, color: '#999' }}>
              已失败 {biometricFails} 次
            </div>
          </div>
        ),
      },
    ] : []),
    {
      key: 'sms',
      label: (
        <span>
          <MobileOutlined /> 手机登录
        </span>
      ),
      children: (
        <div>
          {error && (
            <Alert
              message={error}
              type="error"
              showIcon
              style={{ marginBottom: 16 }}
              closable
              onClose={() => setError('')}
            />
          )}

          {step === 'phone' ? (
            <Space direction="vertical" style={{ width: '100%' }} size="middle">
              <div>
                <Text>手机号码</Text>
                <Input
                  size="large"
                  prefix={<MobileOutlined />}
                  value={phone}
                  onChange={(e) => setPhone(e.target.value)}
                  placeholder="请输入手机号"
                  maxLength={11}
                />
              </div>
              <Button
                type="primary"
                size="large"
                block
                onClick={sendCode}
                loading={loading}
              >
                发送验证码
              </Button>
              <div style={{ textAlign: 'center' }}>
                <Text type="secondary" style={{ fontSize: 12 }}>
                  开发环境验证码固定为：123456
                </Text>
              </div>
            </Space>
          ) : (
            <Space direction="vertical" style={{ width: '100%' }} size="middle">
              <div>
                <Text>验证码</Text>
                <Input
                  size="large"
                  prefix={<SafetyOutlined />}
                  value={code}
                  onChange={(e) => setCode(e.target.value)}
                  placeholder="请输入验证码"
                  maxLength={6}
                />
              </div>
              <Button
                type="primary"
                size="large"
                block
                onClick={login}
                loading={loading}
              >
                登录
              </Button>
              <div>
                <Checkbox
                  checked={enableBiometric}
                  onChange={(e) => setEnableBiometric(e.target.checked)}
                >
                  登录后启用生物识别（模拟）
                </Checkbox>
                <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>
                  失败 3 次将回退到短信登录
                </div>
              </div>
              <Button
                size="large"
                block
                onClick={() => setStep('phone')}
              >
                返回
              </Button>
            </Space>
          )}

          <div style={{ marginTop: 24 }}>
            <Alert
              message="WS01 - 认证授权功能"
              description={
                <ul style={{ margin: 0, paddingLeft: 20 }}>
                  <li>SMS 验证码登录</li>
                  <li>JWT Token 认证与刷新</li>
                  <li>RBAC 权限控制</li>
                </ul>
              }
              type="info"
            />
          </div>
        </div>
      ),
    },
  ];

  // 生产环境显示 SMS + 生物识别（如已启用）
  const visibleItems = isDevMode
    ? items
    : items.filter(i => i.key === 'sms' || i.key === 'biometric');

  return (
    <div style={{ 
      minHeight: '100vh', 
      display: 'flex', 
      alignItems: 'center', 
      justifyContent: 'center',
      background: '#f0f2f5',
      padding: 24,
    }}>
      <Card style={{ width: 420, boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }}>
        <div style={{ textAlign: 'center', marginBottom: 32 }}>
          <Title level={3} style={{ margin: 0 }}>🔐 CRM 登录</Title>
          <Text type="secondary">智能 CRM 管理系统</Text>
        </div>

        <Tabs
          activeKey={activeTab}
          onChange={(key) => setActiveTab(key as 'dev' | 'sms' | 'biometric')}
          items={visibleItems}
          centered
        />
      </Card>
    </div>
  );
}
