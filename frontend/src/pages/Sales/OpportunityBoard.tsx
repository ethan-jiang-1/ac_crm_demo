// GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
import { useEffect, useState } from 'react';
import {
  Card,
  Table,
  Tag,
  Button,
  Space,
  Modal,
  Input,
  message,
  Row,
  Col,
  List,
  Badge
} from 'antd';
import { PlusOutlined, ArrowRightOutlined, CloseCircleOutlined, BellOutlined } from '@ant-design/icons';
import { opportunityApi, funnelApi } from '../../services/api';

const stageLabels: Record<string, string> = {
  lead: '线索',
  needs_confirmation: '需求确认',
  proposal: '方案',
  quote: '报价',
  negotiation: '谈判',
  won: '签约',
  lost: '丢单',
};

const stageColors: Record<string, string> = {
  lead: 'blue',
  needs_confirmation: 'cyan',
  proposal: 'geekblue',
  quote: 'purple',
  negotiation: 'orange',
  won: 'green',
  lost: 'red',
};

export default function OpportunityBoard() {
  const [opps, setOpps] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [reminders, setReminders] = useState<any[]>([]);
  const [lostModalOpen, setLostModalOpen] = useState(false);
  const [lostReason, setLostReason] = useState('价格');
  const [lostOppId, setLostOppId] = useState<string | null>(null);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [oppRes, reminderRes] = await Promise.allSettled([
        opportunityApi.list({ limit: 50, offset: 0 }),
        funnelApi.reminders(),
      ]);

      if (oppRes.status === 'fulfilled') {
        const payload = oppRes.value.data;
        setOpps(payload.items || payload.data?.items || []);
      }
      if (reminderRes.status === 'fulfilled') {
        const data = reminderRes.value.data?.data || reminderRes.value.data;
        setReminders(data?.reminders || []);
      }
    } catch {
      message.error('加载商机数据失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchData(); }, []);

  const advanceStage = async (id: string) => {
    try {
      await opportunityApi.advance(id);
      message.success('阶段推进成功');
      fetchData();
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '推进失败');
    }
  };

  const openLostModal = (id: string) => {
    setLostOppId(id);
    setLostReason('价格');
    setLostModalOpen(true);
  };

  const confirmLost = async () => {
    if (!lostOppId) return;
    try {
      await opportunityApi.markLost(lostOppId, { lost_reason: lostReason });
      message.success('已记录丢单原因');
      setLostModalOpen(false);
      fetchData();
    } catch (err: any) {
      message.error(err?.response?.data?.detail || '丢单记录失败');
    }
  };

  const columns = [
    { title: '商机号', dataIndex: 'opportunity_number', key: 'number' },
    { title: '客户', dataIndex: 'customer_name', key: 'customer' },
    { title: '标题', dataIndex: 'title', key: 'title', ellipsis: true },
    {
      title: '阶段',
      dataIndex: 'stage',
      key: 'stage',
      render: (stage: string) => (
        <Tag color={stageColors[stage] || 'default'}>
          {stageLabels[stage] || stage}
        </Tag>
      )
    },
    {
      title: '预计金额',
      dataIndex: 'expected_amount',
      key: 'amount',
      render: (v: number) => `¥${(v || 0).toLocaleString()}`
    },
    {
      title: '成交概率',
      dataIndex: 'probability',
      key: 'probability',
      render: (v: number) => `${v || 0}%`
    },
    {
      title: '操作',
      key: 'action',
      render: (_: any, record: any) => (
        <Space>
          <Button size="small" icon={<ArrowRightOutlined />} onClick={() => advanceStage(record.id)}>
            推进
          </Button>
          <Button
            size="small"
            danger
            icon={<CloseCircleOutlined />}
            onClick={() => openLostModal(record.id)}
          >
            丢单
          </Button>
        </Space>
      )
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0 }}>销售商机</h1>
          <p style={{ color: '#666', marginTop: 8 }}>商机推进、丢单记录与跟进提醒</p>
        </div>
        <Button type="primary" icon={<PlusOutlined />} disabled>
          新建商机
        </Button>
      </div>

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={8}>
          <Card title="今日提醒" size="small" extra={<BellOutlined />}>
            <List
              size="small"
              dataSource={reminders}
              locale={{ emptyText: '暂无提醒' }}
              renderItem={(item: any) => (
                <List.Item>
                  <Badge
                    status={item.type === 'overdue' ? 'error' : item.type === 'stagnant' ? 'warning' : 'processing'}
                    text={`${item.customer_name || '-'} · ${item.message}`}
                  />
                </List.Item>
              )}
            />
          </Card>
        </Col>
        <Col span={16}>
          <Card title="商机列表" size="small">
            <Table
              columns={columns}
              dataSource={opps}
              rowKey="id"
              loading={loading}
              pagination={{ pageSize: 10 }}
              size="small"
            />
          </Card>
        </Col>
      </Row>

      <Modal
        title="丢单原因"
        open={lostModalOpen}
        onCancel={() => setLostModalOpen(false)}
        onOk={confirmLost}
        okText="确认"
      >
        <Input
          value={lostReason}
          onChange={(e) => setLostReason(e.target.value)}
          placeholder="请输入丢单原因"
        />
      </Modal>
    </div>
  );
}
