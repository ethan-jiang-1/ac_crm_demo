import { useState, useEffect } from 'react';
import { Card, Table, Tag, Button, Row, Col, Statistic, message, Spin, Space, Progress } from 'antd';
import { WarningOutlined, ReloadOutlined, CheckCircleOutlined } from '@ant-design/icons';
import { riskApi } from '../../services/api';

const levelColors: Record<string, string> = {
  low: 'blue', medium: 'orange', high: 'red',
};
const statusColors: Record<string, string> = {
  active: 'red', acknowledged: 'orange', resolved: 'green', ignored: 'default',
};
const healthColors: Record<string, string> = {
  healthy: '#52c41a', attention: '#faad14', risk: '#ff7a45', high_risk: '#ff4d4f',
};
const healthLabels: Record<string, string> = {
  healthy: '健康', attention: '关注', risk: '风险', high_risk: '高风险',
};

export default function RiskDashboard() {
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState<any>(null);
  const [alertDash, setAlertDash] = useState<any>(null);
  const [alerts, setAlerts] = useState<any[]>([]);
  const [atRisk, setAtRisk] = useState<any[]>([]);
  const [detecting, setDetecting] = useState(false);

  const loadData = async () => {
    setLoading(true);
    try {
      const [sumRes, alertDashRes, alertsRes, atRiskRes] = await Promise.allSettled([
        riskApi.getHealthSummary(),
        riskApi.getAlertDashboard(),
        riskApi.getAlerts({ limit: 20 }),
        riskApi.getAtRisk({ limit: 10 }),
      ]);
      if (sumRes.status === 'fulfilled') setSummary(sumRes.value.data);
      if (alertDashRes.status === 'fulfilled') setAlertDash(alertDashRes.value.data);
      if (alertsRes.status === 'fulfilled') setAlerts(alertsRes.value.data?.items || alertsRes.value.data || []);
      if (atRiskRes.status === 'fulfilled') setAtRisk(atRiskRes.value.data?.items || atRiskRes.value.data || []);
    } catch (err) {
      message.error('加载风控数据失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadData(); }, []);

  const handleRunDetection = async () => {
    setDetecting(true);
    try {
      const res = await riskApi.runDetection();
      const d = res.data;
      message.success(`检测完成: 新增 ${d.total_created || 0} 条预警`);
      loadData();
    } catch { message.error('风险检测失败'); }
    finally { setDetecting(false); }
  };

  const handleAcknowledge = async (id: string) => {
    try {
      await riskApi.acknowledgeAlert(id);
      message.success('已确认');
      loadData();
    } catch { message.error('操作失败'); }
  };

  const handleResolve = async (id: string) => {
    try {
      await riskApi.resolveAlert(id);
      message.success('已解决');
      loadData();
    } catch { message.error('操作失败'); }
  };

  const alertColumns = [
    { title: '标题', dataIndex: 'title', key: 'title', ellipsis: true },
    { title: '级别', dataIndex: 'alert_level', key: 'level',
      render: (v: string) => <Tag color={levelColors[v]}>{v === 'high' ? '高' : v === 'medium' ? '中' : '低'}</Tag> },
    { title: '状态', dataIndex: 'status', key: 'status',
      render: (v: string) => <Tag color={statusColors[v]}>{v === 'active' ? '活跃' : v === 'acknowledged' ? '已确认' : v === 'resolved' ? '已解决' : '已忽略'}</Tag> },
    { title: '客户', dataIndex: 'customer_id', key: 'customer', ellipsis: true },
    { title: '时间', dataIndex: 'created_at', key: 'time',
      render: (v: string) => v ? new Date(v).toLocaleDateString('zh-CN') : '-' },
    { title: '操作', key: 'action', render: (_: any, r: any) => (
      <Space size="small">
        {r.status === 'active' && <Button size="small" onClick={() => handleAcknowledge(r.id)}>确认</Button>}
        {(r.status === 'active' || r.status === 'acknowledged') && <Button size="small" type="primary" onClick={() => handleResolve(r.id)}>解决</Button>}
      </Space>
    )},
  ];

  const riskColumns = [
    { title: '客户', dataIndex: 'customer_id', key: 'customer', ellipsis: true },
    { title: '综合评分', dataIndex: 'overall_score', key: 'score',
      render: (v: number) => <Progress percent={v} size="small" strokeColor={v >= 80 ? '#52c41a' : v >= 60 ? '#faad14' : v >= 40 ? '#ff7a45' : '#ff4d4f'} /> },
    { title: '健康等级', dataIndex: 'health_level', key: 'level',
      render: (v: string) => <Tag color={healthColors[v]}>{healthLabels[v] || v}</Tag> },
    { title: '评分变化', dataIndex: 'score_change', key: 'change',
      render: (v: number) => v ? <span style={{ color: v > 0 ? '#52c41a' : '#ff4d4f' }}>{v > 0 ? '+' : ''}{v.toFixed(1)}</span> : '-' },
  ];

  const dist = summary?.distribution || {};
  const activeAlerts = alertDash?.by_status?.active || 0;
  const highAlerts = alertDash?.by_level?.high || 0;
  const recent24h = alertDash?.recent_24h || 0;

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <h1 style={{ margin: 0 }}>风险预警</h1>
        <Space>
          <Button icon={<WarningOutlined />} loading={detecting} onClick={handleRunDetection}>运行风险检测</Button>
          <Button icon={<ReloadOutlined />} onClick={loadData}>刷新</Button>
        </Space>
      </div>

      <Spin spinning={loading}>
        {/* KPI Cards */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={6}><Card><Statistic title="活跃预警" value={activeAlerts} valueStyle={{ color: activeAlerts > 0 ? '#ff4d4f' : '#52c41a' }} /></Card></Col>
          <Col span={6}><Card><Statistic title="高风险预警" value={highAlerts} valueStyle={{ color: highAlerts > 0 ? '#ff4d4f' : undefined }} /></Card></Col>
          <Col span={6}><Card><Statistic title="近24h新增" value={recent24h} /></Card></Col>
          <Col span={6}><Card><Statistic title="平均健康分" value={summary?.average_score?.toFixed(1) || '-'} suffix="/ 100" /></Card></Col>
        </Row>

        {/* Health Distribution */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={12}>
            <Card title="健康度分布" size="small">
              <div style={{ display: 'flex', gap: 24 }}>
                {Object.entries(healthLabels).map(([key, label]) => (
                  <div key={key} style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 24, fontWeight: 600, color: healthColors[key] }}>{dist[key] || 0}</div>
                    <div style={{ fontSize: 12, color: '#666' }}>{label}</div>
                  </div>
                ))}
              </div>
            </Card>
          </Col>
          <Col span={12}>
            <Card title="预警级别分布" size="small">
              <div style={{ display: 'flex', gap: 24 }}>
                {[['high', '高', 'red'], ['medium', '中', 'orange'], ['low', '低', 'blue']].map(([k, l, c]) => (
                  <div key={k} style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 24, fontWeight: 600, color: c as string }}>{alertDash?.by_level?.[k] || 0}</div>
                    <div style={{ fontSize: 12, color: '#666' }}>{l}级</div>
                  </div>
                ))}
              </div>
            </Card>
          </Col>
        </Row>

        {/* Tables */}
        <Row gutter={16}>
          <Col span={14}>
            <Card title="预警列表" size="small">
              <Table dataSource={alerts} columns={alertColumns} rowKey="id" size="small" pagination={{ pageSize: 8 }} />
            </Card>
          </Col>
          <Col span={10}>
            <Card title="风险客户" size="small" extra={<CheckCircleOutlined />}>
              <Table dataSource={atRisk} columns={riskColumns} rowKey="id" size="small" pagination={{ pageSize: 8 }} />
            </Card>
          </Col>
        </Row>
      </Spin>
    </div>
  );
}
