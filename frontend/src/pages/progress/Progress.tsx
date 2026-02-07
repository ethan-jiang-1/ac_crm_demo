import { Card, Row, Col, Progress as AntProgress, Tag, Timeline, Statistic, Badge, Table } from 'antd';
import {
  CheckCircleFilled,
  ToolOutlined,
  DatabaseOutlined,
  SafetyOutlined,
  MobileOutlined,
  DollarOutlined,
  WarningOutlined,
} from '@ant-design/icons';

interface ModuleStatus {
  key: string;
  name: string;
  category: string;
  status: 'completed' | 'in_progress' | 'pending';
  progress: number;
  features: string[];
  tests?: string;
}

const moduleData: ModuleStatus[] = [
  // Phase 1: Core Features
  {
    key: 'WS01',
    name: '认证授权',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['SMS登录', 'JWT Token', 'WeChat OAuth', 'RBAC权限', '审计日志'],
    tests: '26 tests',
  },
  {
    key: 'WS02',
    name: '客户管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['客户CRUD', '360°视图', '跟进记录', 'RFM评分', '客户分群'],
    tests: '18+ tests',
  },
  {
    key: 'WS03',
    name: '产品管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['产品CRUD', '分类树', '版本控制', 'JSONB属性', '多定价模型'],
    tests: '34 tests',
  },
  {
    key: 'WS04',
    name: '报价管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['报价单CRUD', '报价模板', '审批流程', '客户确认', '多收费模型'],
    tests: '30+ tests',
  },
  {
    key: 'WS05',
    name: '订单管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['订单CRUD', '9步工作流', '合同管理', '收款计划', '付款跟踪'],
    tests: '50 tests',
  },
  {
    key: 'WS06',
    name: '数据分析',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['销售漏斗', 'RFM分析', '产品趋势', '报表导出', '数据导出'],
    tests: '49 tests',
  },
  // Phase 2: Advanced Features
  {
    key: 'VS-FIN',
    name: '财务应收',
    category: '高级功能',
    status: 'completed',
    progress: 100,
    features: ['账龄分析', '回款计划', '催收任务', '智能提醒', '催收升级'],
    tests: '33 tests',
  },
  {
    key: 'VS-RISK',
    name: '风控预警',
    category: '高级功能',
    status: 'completed',
    progress: 100,
    features: ['健康度评分', '风险预警', '信号检测', '催收升级', '预警仪表盘'],
    tests: '25 tests',
  },
  // Phase 3: Mobile
  {
    key: 'VS-MOBILE',
    name: '移动端专项',
    category: '移动端',
    status: 'pending',
    progress: 0,
    features: ['GPS签到', '拜访拍照', '语音转文字', '离线模式', '轨迹记录'],
    tests: 'Pending',
  },
];

const getStatusColor = (status: ModuleStatus['status']) => {
  switch (status) {
    case 'completed': return '#52c41a';
    case 'in_progress': return '#1890ff';
    case 'pending': return '#d9d9d9';
  }
};

const getStatusBadge = (status: ModuleStatus['status']) => {
  switch (status) {
    case 'completed': return <Badge status="success" text="已完成" />;
    case 'in_progress': return <Badge status="processing" text="进行中" />;
    case 'pending': return <Badge status="default" text="待开发" />;
  }
};

export default function Progress() {
  const completedModules = moduleData.filter(m => m.status === 'completed');
  const pendingModules = moduleData.filter(m => m.status === 'pending');
  
  const overallProgress = Math.round(
    moduleData.reduce((sum, m) => sum + m.progress, 0) / moduleData.length
  );
  
  const totalTests = moduleData
    .filter(m => m.tests && m.tests !== 'Pending')
    .reduce((sum, m) => {
      const match = m.tests?.match(/(\d+)/);
      return sum + (match ? parseInt(match[1]) : 0);
    }, 0);

  const columns = [
    {
      title: '模块',
      dataIndex: 'key',
      key: 'key',
      width: 80,
    },
    {
      title: '名称',
      dataIndex: 'name',
      key: 'name',
    },
    {
      title: '分类',
      dataIndex: 'category',
      key: 'category',
      width: 100,
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 100,
      render: (status: string) => getStatusBadge(status as ModuleStatus['status']),
    },
    {
      title: '进度',
      dataIndex: 'progress',
      key: 'progress',
      width: 120,
      render: (progress: number, record: ModuleStatus) => (
        <AntProgress 
          percent={progress} 
         
          strokeColor={getStatusColor(record.status)}
          status={record.status === 'completed' ? 'success' : 'active'}
        />
      ),
    },
    {
      title: '功能特性',
      dataIndex: 'features',
      key: 'features',
      render: (features: string[]) => (
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4 }}>
          {features.map(f => <Tag key={f}>{f}</Tag>)}
        </div>
      ),
    },
    {
      title: '测试覆盖',
      dataIndex: 'tests',
      key: 'tests',
      width: 100,
    },
  ];

  return (
    <div style={{ padding: '24px', maxWidth: 1400, margin: '0 auto' }}>
      {/* Header */}
      <div style={{ textAlign: 'center', marginBottom: 48 }}>
        <h1 style={{ fontSize: 32, marginBottom: 8 }}>🚀 CRM 项目进度</h1>
        <p style={{ color: '#666', fontSize: 16 }}>智能 CRM 管理系统开发迭代进度</p>
        <Tag color="blue" style={{ marginTop: 8 }}>v0.8.0 Beta</Tag>
      </div>

      {/* Overall Stats */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic 
              title="总体进度" 
              value={overallProgress} 
              suffix="%" 
              valueStyle={{ color: '#1890ff' }} 
            />
            <AntProgress 
              percent={overallProgress} 
              strokeColor={{ '0%': '#108ee9', '100%': '#87d068' }} 
              status="active" 
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="已完成模块" 
              value={completedModules.length} 
              suffix={`/ ${moduleData.length}`}
              valueStyle={{ color: '#52c41a' }} 
            />
            <div style={{ marginTop: 8 }}>
              <Badge status="success" text={`${completedModules.length} 个模块就绪`} />
            </div>
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="总测试数" 
              value={totalTests}
              suffix="+"
              valueStyle={{ color: '#722ed1' }} 
            />
            <div style={{ marginTop: 8 }}>
              <Badge status="processing" text="单元测试覆盖" />
            </div>
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic 
              title="待开发" 
              value={pendingModules.length} 
              valueStyle={{ color: '#d9d9d9' }} 
            />
            <div style={{ marginTop: 8 }}>
              <Badge status="default" text={`${pendingModules.map(m => m.name).join('、')} 待开发`} />
            </div>
          </Card>
        </Col>
      </Row>

      {/* Module Detail Table */}
      <Card title="📋 模块详情" style={{ marginBottom: 24 }}>
        <Table 
          dataSource={moduleData} 
          columns={columns} 
          pagination={false}
         
          rowKey="key"
        />
      </Card>

      {/* Timeline */}
      <Card title="📅 开发里程碑" style={{ marginBottom: 24 }}>
        <Timeline mode="alternate">
          <Timeline.Item 
            color="green"
            dot={<CheckCircleFilled style={{ fontSize: 16 }} />}
          >
            <p><strong>Phase 1 - 核心功能</strong> ✅ 已完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>
              认证授权、客户管理、产品管理、报价管理、订单管理、数据分析
              <br/>
              <Tag color="success">6个模块 · 200+ tests</Tag>
            </p>
          </Timeline.Item>
          <Timeline.Item 
            color="green"
            dot={<DollarOutlined style={{ fontSize: 16 }} />}
          >
            <p><strong>Phase 2 - 财务应收</strong> ✅ 已完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>
              应收应付全景视图、账龄分析、智能回款催收、催收任务管理
              <br/>
              <Tag color="success">33 tests</Tag>
            </p>
          </Timeline.Item>
          <Timeline.Item 
            color="green"
            dot={<WarningOutlined style={{ fontSize: 16 }} />}
          >
            <p><strong>Phase 3 - 风控预警</strong> ✅ 已完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>
              客户健康度评分、风险信号检测、AI风险预警、催收升级
              <br/>
              <Tag color="success">25 tests</Tag>
            </p>
          </Timeline.Item>
          <Timeline.Item 
            color="gray"
            dot={<MobileOutlined style={{ fontSize: 16 }} />}
          >
            <p><strong>Phase 4 - 移动端专项</strong> ⏳ 待开发</p>
            <p style={{ color: '#666', fontSize: 12 }}>
              GPS签到、拜访拍照、语音转文字、离线模式、轨迹记录
              <br/>
              <Tag color="default">规划中</Tag>
            </p>
          </Timeline.Item>
        </Timeline>
      </Card>

      {/* Feature Highlights */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={12}>
          <Card title="✅ 已完成亮点功能">
            <ul style={{ paddingLeft: 20, margin: 0 }}>
              <li>SMS + 微信 OAuth 双认证体系</li>
              <li>RBAC 权限控制 + 审计日志</li>
              <li>客户 360° 视图 + RFM 分析</li>
              <li>多品类产品目录 + 版本控制</li>
              <li>复杂收费模型（一次性/订阅/用量/混合）</li>
              <li>报价审批工作流（&gt;50k自动审批）</li>
              <li>订单 9 步状态机 + 付款跟踪</li>
              <li>销售漏斗 + 客户分析 + 数据导出</li>
              <li>应收账款账龄分析 + 智能催收</li>
              <li>客户健康度评分 + 风险预警</li>
            </ul>
          </Card>
        </Col>
        <Col span={12}>
          <Card title="🛠️ 技术实现">
            <ul style={{ paddingLeft: 20, margin: 0 }}>
              <li>Python 3.13 + FastAPI + SQLAlchemy 2.0</li>
              <li>异步数据库操作 (asyncpg)</li>
              <li>PostgreSQL + Redis 缓存</li>
              <li>JWT Token + OAuth2 认证</li>
              <li>React 18 + TypeScript + Vite</li>
              <li>Ant Design + React Router</li>
              <li>Docker + Docker Compose</li>
              <li>pytest 单元测试覆盖</li>
              <li>9 个模块 · 340+ 测试</li>
              <li>Materialized Path 分类树</li>
            </ul>
          </Card>
        </Col>
      </Row>

      {/* Tech Stack Overview */}
      <Card title="🛠️ 技术栈概览" style={{ marginBottom: 24 }}>
        <Row gutter={[16, 16]}>
          <Col span={8}>
            <Card type="inner" title={<><DatabaseOutlined /> 后端</>}>
              <Tag color="blue">Python 3.13</Tag>
              <Tag color="blue">FastAPI</Tag>
              <Tag color="blue">SQLAlchemy 2.0</Tag>
              <Tag color="blue">PostgreSQL</Tag>
              <Tag color="blue">Redis</Tag>
              <Tag color="blue">Alembic</Tag>
            </Card>
          </Col>
          <Col span={8}>
            <Card type="inner" title={<><ToolOutlined /> 前端</>}>
              <Tag color="cyan">React 18</Tag>
              <Tag color="cyan">TypeScript</Tag>
              <Tag color="cyan">Vite</Tag>
              <Tag color="cyan">Ant Design</Tag>
              <Tag color="cyan">React Router</Tag>
            </Card>
          </Col>
          <Col span={8}>
            <Card type="inner" title={<><SafetyOutlined /> DevOps</>}>
              <Tag color="purple">Docker</Tag>
              <Tag color="purple">Docker Compose</Tag>
              <Tag color="purple">Nginx</Tag>
              <Tag color="purple">Pytest</Tag>
            </Card>
          </Col>
        </Row>
      </Card>

      {/* Footer */}
      <div style={{ textAlign: 'center', marginTop: 48, padding: '24px 0', color: '#999' }}>
        <p>智能 CRM 管理系统 © 2025</p>
        <p style={{ fontSize: 12 }}>
          已完成 8/9 模块 (89%) · 340+ 测试覆盖 · 持续集成 · 持续交付
        </p>
      </div>
    </div>
  );
}
