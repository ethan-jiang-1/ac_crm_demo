// GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
import { useMemo, useState } from 'react';
import {
  Badge,
  Button,
  Card,
  Col,
  Input,
  List,
  Modal,
  Row,
  Space,
  Table,
  Tag,
  message,
} from 'antd';
import { ArrowRightOutlined, BellOutlined, CloseCircleOutlined, PlusOutlined } from '@ant-design/icons';
import { useQuery } from '@tanstack/react-query';
import { EmptyState, ErrorAlert } from '@/components/PageStatus';
import PageHeader from '@/components/PageHeader';
import StatsRow from '@/components/StatsRow';
import { useAdvanceOpportunity, useMarkOpportunityLost, useOpportunities } from '@/hooks/useQueries';
import { usePagination } from '@/hooks/usePagination';
import { OPPORTUNITY_STAGE, formatCurrency, statusTag } from '@/types/constants';
import type { Opportunity, OpportunityStage } from '@/types/models';
import { funnelApi } from '@/services/api';
import { unwrapApi } from '@/utils/api';
import { getErrorMessage } from '@/utils/errors';

// TRACE: FE-MODERN-001

interface FunnelReminder {
  type?: string;
  customer_name?: string;
  message?: string;
}
interface FunnelReminderResponse {
  reminders?: FunnelReminder[];
}

export default function OpportunityBoard() {
  const [lostModalOpen, setLostModalOpen] = useState(false);
  const [lostReason, setLostReason] = useState('价格');
  const [lostOppId, setLostOppId] = useState<string | null>(null);

  const { page, pageSize, apiParams, onChange } = usePagination(10);
  const { data, isLoading, error, refetch } = useOpportunities({ ...apiParams, limit: 50, offset: 0 });
  const advanceMutation = useAdvanceOpportunity();
  const markLostMutation = useMarkOpportunityLost();

  const remindersQuery = useQuery({
    queryKey: ['funnel-reminders'],
    queryFn: () => funnelApi.reminders().then(unwrapApi<FunnelReminderResponse>),
  });

  const opportunities = data?.items ?? [];
  const reminders = remindersQuery.data?.reminders || [];

  const errorMessage = error ? getErrorMessage(error, '加载商机数据失败') : '';

  const handleAdvance = async (id: string) => {
    try {
      await advanceMutation.mutateAsync(id);
      message.success('阶段推进成功');
    } catch (err) {
      message.error(getErrorMessage(err, '推进失败'));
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
      await markLostMutation.mutateAsync({ id: lostOppId, lost_reason: lostReason });
      message.success('已记录丢单原因');
      setLostModalOpen(false);
    } catch (err) {
      message.error(getErrorMessage(err, '丢单记录失败'));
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
      render: (stage: OpportunityStage) => {
        const meta = stage ? statusTag(OPPORTUNITY_STAGE, stage) : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      }
    },
    {
      title: '预计金额',
      dataIndex: 'expected_amount',
      key: 'amount',
      render: (v: number) => formatCurrency(v)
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
      render: (_: string, record: Opportunity) => (
        <Space>
          <Button
            size="small"
            icon={<ArrowRightOutlined />}
            loading={advanceMutation.isPending}
            onClick={() => handleAdvance(record.id)}
          >
            推进
          </Button>
          <Button
            size="small"
            danger
            icon={<CloseCircleOutlined />}
            loading={markLostMutation.isPending}
            onClick={() => openLostModal(record.id)}
          >
            丢单
          </Button>
        </Space>
      )
    },
  ];

  const reminderItems = useMemo(() => reminders as FunnelReminder[], [reminders]);

  const stats = useMemo(() => {
    const total = opportunities.length;
    const negotiation = opportunities.filter((o) => o.stage === 'negotiation').length;
    const won = opportunities.filter((o) => o.stage === 'won').length;
    const expected = opportunities.reduce((sum, o) => sum + (o.expected_amount || 0), 0);
    return [
      { title: '商机总数', value: total, suffix: '个' },
      { title: '谈判中', value: negotiation, color: '#faad14' },
      { title: '已签约', value: won, color: '#52c41a' },
      { title: '预计总额', value: expected, prefix: '¥', precision: 0 },
    ];
  }, [opportunities]);

  return (
    <div style={{ padding: 24 }}>
      <PageHeader
        title="销售商机"
        subtitle="商机推进、丢单记录与跟进提醒"
        actions={(
          <Button type="primary" icon={<PlusOutlined />} disabled>
            新建商机
          </Button>
        )}
      />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <StatsRow items={stats} loading={isLoading} />

      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={24} lg={8}>
          <Card title="今日提醒" size="small" extra={<BellOutlined />}>
            <List
              size="small"
              dataSource={reminderItems}
              loading={remindersQuery.isLoading}
              locale={{ emptyText: '暂无提醒' }}
              renderItem={(item: FunnelReminder) => (
                <List.Item>
                  <Badge
                    status={item.type === 'overdue' ? 'error' : item.type === 'stagnant' ? 'warning' : 'processing'}
                    text={`${item.customer_name || '-'} · ${item.message || ''}`}
                  />
                </List.Item>
              )}
            />
          </Card>
        </Col>
        <Col xs={24} lg={16}>
          <Card title="商机列表" size="small">
            <Table
              columns={columns}
              dataSource={opportunities}
              rowKey="id"
              loading={isLoading}
              pagination={{
                current: page,
                pageSize,
                total: data?.total ?? opportunities.length,
                onChange,
              }}
              size="small"
              locale={{ emptyText: <EmptyState description="暂无商机" /> }}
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
        confirmLoading={markLostMutation.isPending}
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
