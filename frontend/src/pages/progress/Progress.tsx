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

interface TestAsset {
  key: string;
  layer: string;
  scope: string;
  total: number;
  passed: number;
  tool: string;
  note: string;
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
    tests: '单元 + API',
  },
  {
    key: 'WS02',
    name: '客户管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['客户CRUD', '360°视图', '跟进记录', 'RFM评分', '客户分群'],
    tests: '单元 + 集成',
  },
  {
    key: 'WS03',
    name: '产品管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['产品CRUD', '分类树', '版本控制', 'JSONB属性', '多定价模型'],
    tests: '单元 + API',
  },
  {
    key: 'WS04',
    name: '报价管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['报价单CRUD', '报价模板', '审批流程', '客户确认', '多收费模型'],
    tests: '单元 + 工作流',
  },
  {
    key: 'WS05',
    name: '订单管理',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['订单CRUD', '9步工作流', '合同管理', '收款计划', '付款跟踪'],
    tests: '单元 + 流程集成',
  },
  {
    key: 'WS06',
    name: '数据分析',
    category: '核心功能',
    status: 'completed',
    progress: 100,
    features: ['销售漏斗', 'RFM分析', '产品趋势', '报表导出', '数据导出'],
    tests: '单元 + 指标校验',
  },
  // Phase 2: Advanced Features
  {
    key: 'VS-FIN',
    name: '财务应收',
    category: '高级功能',
    status: 'completed',
    progress: 100,
    features: ['账龄分析', '回款计划', '催收任务', '智能提醒', '催收升级'],
    tests: '单元 + 场景回归',
  },
  {
    key: 'VS-RISK',
    name: '风控预警',
    category: '高级功能',
    status: 'completed',
    progress: 100,
    features: ['健康度评分', '风险预警', '信号检测', '催收升级', '预警仪表盘'],
    tests: '单元 + 场景回归',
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

const testRunSummary = {
  lastRunAt: '2026-02-11 01:19',
  backend: {
    total: 245,
    passed: 245,
    failed: 0,
    duration: '24.03s',
    coverage: '73%',
  },
  frontend: {
    total: 9,
    passed: 9,
    failed: 0,
    duration: '2.84s',
  },
  frontendE2E: {
    total: 6,
    passed: 6,
    failed: 0,
    duration: '4.4s',
  },
  breakdown: {
    backendIntegration: 7,
    backendE2E: 3,
    backendUnit: 235,
  },
};

const testAssetRows = [
  {
    key: 'backend-unit',
    layer: '后端单元/服务',
    scope: '业务服务、规则引擎、模型约束',
    total: 235,
    passed: 235,
    tool: 'pytest',
    note: '覆盖核心业务与边界条件',
  },
  {
    key: 'backend-integration',
    layer: '后端集成',
    scope: 'Quote → Order → Receivable → Risk',
    total: 7,
    passed: 7,
    tool: 'pytest',
    note: '故事线数据驱动的跨模块链路',
  },
  {
    key: 'backend-e2e',
    layer: '后端E2E',
    scope: 'CRM 全链路流程回归',
    total: 3,
    passed: 3,
    tool: 'pytest',
    note: '关键业务路径守门',
  },
  {
    key: 'frontend-vitest',
    layer: '前端 Vitest',
    scope: 'Smoke + 工具函数',
    total: 9,
    passed: 9,
    tool: 'vitest',
    note: '关键页面渲染与基础工具',
  },
  {
    key: 'frontend-e2e',
    layer: '前端 E2E',
    scope: 'Playwright 场景',
    total: 6,
    passed: 6,
    tool: 'playwright',
    note: '客户/报价/订单/财务/风控路径守门',
  },
];

const testAssetColumns = [
  { title: '资产层', dataIndex: 'layer', key: 'layer', width: 140 },
  { title: '覆盖范围', dataIndex: 'scope', key: 'scope' },
  { title: '数量', dataIndex: 'total', key: 'total', width: 80 },
  { title: '通过', dataIndex: 'passed', key: 'passed', width: 80 },
  {
    title: '通过率',
    key: 'passRate',
    width: 90,
    render: (_: string, row: TestAsset) =>
      row.total > 0 ? `${Math.round((row.passed / row.total) * 100)}%` : '—',
  },
  { title: '工具', dataIndex: 'tool', key: 'tool', width: 90 },
  { title: '说明', dataIndex: 'note', key: 'note' },
];

const testInvestment = [
  '优先覆盖高风险链路：认证、报价→订单、回款→催收→预警。',
  '以“场景驱动”组织用例：用同一客户贯穿报价、订单、回款与风险。',
  '单元测试做广覆盖，集成/E2E做关键路径守门与回归。',
  '覆盖率以“稳定 70%+”为底线，持续用高价值用例替代低信噪比用例。',
  '持续维护最小可用前端 E2E，避免 UI 回归遗漏。',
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

  const totalTests = testRunSummary.backend.total + testRunSummary.frontend.total + testRunSummary.frontendE2E.total;
  const totalPassed = testRunSummary.backend.passed + testRunSummary.frontend.passed + testRunSummary.frontendE2E.passed;
  const passRate = totalTests > 0 ? Math.round((totalPassed / totalTests) * 100) : 0;
  const moduleStatusText = `${completedModules.length}/${moduleData.length} 模块`;
  const testStatusText = `${totalTests} tests (后端 ${testRunSummary.backend.total} / 前端 ${testRunSummary.frontend.total} / 前端E2E ${testRunSummary.frontendE2E.total})`;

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
              suffix="项"
              valueStyle={{ color: '#722ed1' }} 
            />
            <div style={{ marginTop: 8 }}>
              <Badge status="success" text={`${totalPassed}/${totalTests} 通过 · ${passRate}%`} />
              <div style={{ fontSize: 12, color: '#999', marginTop: 4 }}>
                后端覆盖率 {testRunSummary.backend.coverage} · 最新运行 {testRunSummary.lastRunAt}
              </div>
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

      {/* Test Assets */}
      <Card title="🧪 测试资产与投资策略" style={{ marginBottom: 24 }}>
        <Row gutter={16} style={{ marginBottom: 16 }}>
          <Col span={12}>
            <Card type="inner" title="测试资产盘点">
              <ul style={{ paddingLeft: 20, margin: 0 }}>
                <li>后端 pytest：{testRunSummary.backend.passed}/{testRunSummary.backend.total} 通过 · {testRunSummary.backend.duration}</li>
                <li>后端覆盖率：{testRunSummary.backend.coverage}（全量测试）</li>
                <li>后端集成：{testRunSummary.breakdown.backendIntegration} 条 · E2E：{testRunSummary.breakdown.backendE2E} 条</li>
                <li>前端 Vitest：{testRunSummary.frontend.passed}/{testRunSummary.frontend.total} 通过 · {testRunSummary.frontend.duration}</li>
                <li>前端 E2E：{testRunSummary.frontendE2E.passed}/{testRunSummary.frontendE2E.total} 通过 · {testRunSummary.frontendE2E.duration}</li>
                <li>最近一次全量运行：{testRunSummary.lastRunAt}</li>
              </ul>
            </Card>
          </Col>
          <Col span={12}>
            <Card type="inner" title="测试资产投资思路">
              <ul style={{ paddingLeft: 20, margin: 0 }}>
                {testInvestment.map(item => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </Card>
          </Col>
        </Row>
        <Table
          dataSource={testAssetRows}
          columns={testAssetColumns}
          pagination={false}
          size="small"
          rowKey="key"
        />
      </Card>

      {/* Timeline */}
      <Card title="📅 开发里程碑" style={{ marginBottom: 24 }}>
        <Timeline
          mode="alternate"
          items={[
            {
              color: 'green',
              dot: <CheckCircleFilled style={{ fontSize: 16 }} />,
              children: (
                <>
                  <p><strong>Phase 1 - 核心功能</strong> ✅ 已完成</p>
                  <p style={{ color: '#666', fontSize: 12 }}>
                    认证授权、客户管理、产品管理、报价管理、订单管理、数据分析
                    <br />
                    <Tag color="success">6个模块 · 测试覆盖见下方</Tag>
                  </p>
                </>
              ),
            },
            {
              color: 'green',
              dot: <DollarOutlined style={{ fontSize: 16 }} />,
              children: (
                <>
                  <p><strong>Phase 2 - 财务应收</strong> ✅ 已完成</p>
                  <p style={{ color: '#666', fontSize: 12 }}>
                    应收应付全景视图、账龄分析、智能回款催收、催收任务管理
                    <br />
                    <Tag color="success">核心链路已覆盖</Tag>
                  </p>
                </>
              ),
            },
            {
              color: 'green',
              dot: <WarningOutlined style={{ fontSize: 16 }} />,
              children: (
                <>
                  <p><strong>Phase 3 - 风控预警</strong> ✅ 已完成</p>
                  <p style={{ color: '#666', fontSize: 12 }}>
                    客户健康度评分、风险信号检测、AI风险预警、催收升级
                    <br />
                    <Tag color="success">核心链路已覆盖</Tag>
                  </p>
                </>
              ),
            },
            {
              color: 'gray',
              dot: <MobileOutlined style={{ fontSize: 16 }} />,
              children: (
                <>
                  <p><strong>Phase 4 - 移动端专项</strong> ⏳ 待开发</p>
                  <p style={{ color: '#666', fontSize: 12 }}>
                    GPS签到、拜访拍照、语音转文字、离线模式、轨迹记录
                    <br />
                    <Tag color="default">规划中</Tag>
                  </p>
                </>
              ),
            },
          ]}
        />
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
              <li>pytest + vitest 测试覆盖</li>
              <li>{moduleStatusText} · {testStatusText}</li>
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
          已完成 {moduleStatusText} ({overallProgress}%) · {totalPassed}/{totalTests} tests 全量通过 · 后端覆盖率 {testRunSummary.backend.coverage} · 持续集成 · 持续交付
        </p>
      </div>
    </div>
  );
}
