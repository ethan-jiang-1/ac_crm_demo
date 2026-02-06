import { Card, Row, Col, Progress as AntProgress, Tag, Timeline, Statistic, Badge } from 'antd';
import {
  CheckCircleFilled,
  SyncOutlined,
  ClockCircleOutlined,
  ToolOutlined,
  DatabaseOutlined,
  SafetyOutlined,
  UserOutlined,
  ShoppingOutlined,
  FileTextOutlined,
  DollarOutlined,
  BarChartOutlined,
  FileSearchOutlined,
} from '@ant-design/icons';
import type { ReactNode } from 'react';

interface WSItem {
  key: string;
  name: string;
  title: string;
  icon: ReactNode;
  status: 'completed' | 'in_progress' | 'pending';
  progress: number;
  description: string;
  features: string[];
  techStack: string[];
  testCoverage?: string;
  notes?: string;
}

const wsData: WSItem[] = [
  {
    key: 'WS00',
    name: 'Infrastructure',
    title: '基础设施',
    icon: <ToolOutlined />,
    status: 'completed',
    progress: 100,
    description: '项目基础架构搭建，包括数据库、缓存、日志等基础设施',
    features: ['PostgreSQL 数据库配置', 'Redis 缓存', 'Docker Compose', '日志系统', '健康检查'],
    techStack: ['Docker', 'PostgreSQL', 'Redis', 'Nginx'],
    testCoverage: '100%',
    notes: '核心模块测试覆盖率 100%',
  },
  {
    key: 'WS01',
    name: 'Authentication',
    title: '认证授权',
    icon: <SafetyOutlined />,
    status: 'completed',
    progress: 100,
    description: '用户认证、授权、JWT Token、WeChat OAuth、权限管理',
    features: ['SMS 登录', 'JWT Token', 'WeChat OAuth', 'RBAC 权限', '审计日志'],
    techStack: ['JWT', 'OAuth2', 'FastAPI Dependencies'],
    testCoverage: '100%',
    notes: '20/20 测试通过',
  },
  {
    key: 'WS02',
    name: 'Customer',
    title: '客户管理',
    icon: <UserOutlined />,
    status: 'completed',
    progress: 95,
    description: '客户 CRUD、360°视图、跟进记录、RFM 评分',
    features: ['客户 CRUD', '客户画像', '跟进记录', 'RFM 评分字段', '客户分群'],
    techStack: ['SQLAlchemy', 'Pydantic', 'Alembic'],
    notes: '功能完成，前端页面开发中',
  },
  {
    key: 'WS03',
    name: 'Product',
    title: '产品管理',
    icon: <ShoppingOutlined />,
    status: 'completed',
    progress: 95,
    description: '产品目录、分类管理、版本控制、产品属性',
    features: ['产品 CRUD', '分类树', '版本控制', 'JSONB 属性', '产品状态'],
    techStack: ['PostgreSQL JSONB', 'Materialized Path'],
    notes: '功能完成，前端页面开发中',
  },
  {
    key: 'WS04',
    name: 'Quoting',
    title: '报价管理',
    icon: <FileTextOutlined />,
    status: 'completed',
    progress: 90,
    description: '报价单生成、模板管理、报价审批、客户确认',
    features: ['报价单 CRUD', '报价模板', '审批流程', '客户确认', '报价历史'],
    techStack: ['FastAPI', 'SQLAlchemy', 'Async'],
    notes: '功能完成，前端页面开发中',
  },
  {
    key: 'WS05',
    name: 'Order',
    title: '订单管理',
    icon: <DollarOutlined />,
    status: 'completed',
    progress: 90,
    description: '订单处理、合同管理、收款计划、发票管理',
    features: ['订单 CRUD', '合同管理', '收款计划', '发票管理', '订单状态机'],
    techStack: ['FastAPI', 'SQLAlchemy', 'Async'],
    notes: '功能完成，前端页面开发中',
  },
  {
    key: 'WS06',
    name: 'Analytics',
    title: '数据分析',
    icon: <BarChartOutlined />,
    status: 'completed',
    progress: 90,
    description: '销售漏斗、客户分析、产品分析、自定义报表',
    features: ['销售漏斗', '客户分析', '产品分析', '自定义报表', '数据导出'],
    techStack: ['FastAPI', 'SQLAlchemy', 'CSV/JSON'],
    notes: '功能完成，前端页面开发中',
  },
];

function getStatusTag(status: WSItem['status']) {
  switch (status) {
    case 'completed':
      return <Tag icon={<CheckCircleFilled />} color="success">已完成</Tag>;
    case 'in_progress':
      return <Tag icon={<SyncOutlined spin />} color="processing">进行中</Tag>;
    case 'pending':
      return <Tag icon={<ClockCircleOutlined />} color="default">待开发</Tag>;
  }
}

function getStatusColor(status: WSItem['status']) {
  switch (status) {
    case 'completed':
      return '#52c41a';
    case 'in_progress':
      return '#1890ff';
    case 'pending':
      return '#d9d9d9';
  }
}

export default function Progress() {
  const completedCount = wsData.filter(ws => ws.status === 'completed').length;
  const inProgressCount = wsData.filter(ws => ws.status === 'in_progress').length;
  const pendingCount = wsData.filter(ws => ws.status === 'pending').length;
  const overallProgress = Math.round(wsData.reduce((sum, ws) => sum + ws.progress, 0) / wsData.length);

  return (
    <div style={{ padding: '24px', maxWidth: 1400, margin: '0 auto' }}>
      {/* Header */}
      <div style={{ textAlign: 'center', marginBottom: 48 }}>
        <h1 style={{ fontSize: 32, marginBottom: 8 }}>🚀 CRM 项目进度</h1>
        <p style={{ color: '#666', fontSize: 16 }}>智能 CRM 管理系统开发迭代进度</p>
        

      </div>

      {/* Overall Stats */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic title="总体进度" value={overallProgress} suffix="%" valueStyle={{ color: '#1890ff' }} />
            <AntProgress percent={overallProgress} strokeColor={{ '0%': '#108ee9', '100%': '#87d068' }} status="active" />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic title="已完成" value={completedCount} suffix={`/ ${wsData.length}`} valueStyle={{ color: '#52c41a' }} />
            <div style={{ marginTop: 8 }}>
              <Badge status="success" text={`${completedCount} 个模块`} />
            </div>
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic title="进行中" value={inProgressCount} valueStyle={{ color: '#faad14' }} />
            <div style={{ marginTop: 8 }}>
              <Badge status="processing" text={`${inProgressCount} 个模块`} />
            </div>
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic title="待开发" value={pendingCount} valueStyle={{ color: '#d9d9d9' }} />
            <div style={{ marginTop: 8 }}>
              <Badge status="default" text={`${pendingCount} 个模块`} />
            </div>
          </Card>
        </Col>
      </Row>

      {/* Timeline */}
      <Card title="📅 开发里程碑" style={{ marginBottom: 24 }}>
        <Timeline mode="alternate">
          <Timeline.Item color="green">
            <p><strong>WS00 - 基础设施</strong> 2025-06-01 完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>Docker、数据库、Redis 配置完成</p>
          </Timeline.Item>
          <Timeline.Item color="green">
            <p><strong>WS01 - 认证授权</strong> 2025-06-05 完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>SMS、JWT、WeChat OAuth 实现，20/20 测试通过</p>
          </Timeline.Item>
          <Timeline.Item color="green">
            <p><strong>WS02 - 客户管理</strong> 2025-06-10 功能完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>客户 CRUD、360°视图、跟进记录</p>
          </Timeline.Item>
          <Timeline.Item color="green">
            <p><strong>WS03 - 产品管理</strong> 2025-06-11 功能完成</p>
            <p style={{ color: '#666', fontSize: 12 }}>产品目录、分类树、版本控制</p>
          </Timeline.Item>
          <Timeline.Item color="gray">
            <p><strong>WS04 - 报价管理</strong> 待开发</p>
            <p style={{ color: '#666', fontSize: 12 }}>报价单、模板、审批流程</p>
          </Timeline.Item>
          <Timeline.Item color="gray">
            <p><strong>WS05 - 订单管理</strong> 待开发</p>
            <p style={{ color: '#666', fontSize: 12 }}>订单处理、合同、收款计划</p>
          </Timeline.Item>
          <Timeline.Item color="gray">
            <p><strong>WS06 - 数据分析</strong> 待开发</p>
            <p style={{ color: '#666', fontSize: 12 }}>销售漏斗、报表、数据导出</p>
          </Timeline.Item>
        </Timeline>
      </Card>

      {/* WS Cards */}
      <h2 style={{ marginBottom: 16 }}>📦 模块详情</h2>
      <Row gutter={[16, 16]}>
        {wsData.map(ws => (
          <Col xs={24} sm={12} lg={8} key={ws.key}>
            <Card
              title={
                <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                  <span style={{ fontSize: 20, color: getStatusColor(ws.status) }}>{ws.icon}</span>
                  <span>{ws.key} {ws.name}</span>
                </div>
              }
              extra={getStatusTag(ws.status)}
              style={{ height: '100%' }}
            >
              <p style={{ color: '#666', marginBottom: 16 }}>{ws.description}</p>
              
              <AntProgress 
                percent={ws.progress} 
                strokeColor={getStatusColor(ws.status)}
                status={ws.status === 'completed' ? 'success' : 'active'}
                format={percent => `${percent}%`}
              />
              
              <div style={{ marginTop: 16 }}>
                <h4 style={{ fontSize: 12, color: '#999', marginBottom: 8 }}>功能特性</h4>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4 }}>
                  {ws.features.map(feature => (
                    <Tag key={feature} >{feature}</Tag>
                  ))}
                </div>
              </div>

              <div style={{ marginTop: 12 }}>
                <h4 style={{ fontSize: 12, color: '#999', marginBottom: 8 }}>技术栈</h4>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4 }}>
                  {ws.techStack.map(tech => (
                    <Tag key={tech} color="blue" >{tech}</Tag>
                  ))}
                </div>
              </div>

              {ws.testCoverage && (
                <div style={{ marginTop: 12 }}>
                  <Tag icon={<FileSearchOutlined />} color="success">
                    测试覆盖率 {ws.testCoverage}
                  </Tag>
                </div>
              )}

              {ws.notes && (
                <div style={{ marginTop: 12, padding: 8, background: '#f6ffed', borderRadius: 4 }}>
                  <span style={{ fontSize: 12, color: '#389e0d' }}>💡 {ws.notes}</span>
                </div>
              )}
            </Card>
          </Col>
        ))}
      </Row>

      {/* Tech Stack Overview */}
      <Card title="🛠️ 技术栈概览" style={{ marginTop: 24 }}>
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
        <p style={{ fontSize: 12 }}>迭代开发中 · 持续集成 · 持续交付</p>
      </div>
    </div>
  );
}
