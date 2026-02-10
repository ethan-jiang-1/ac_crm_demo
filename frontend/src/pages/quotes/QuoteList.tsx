import { useMemo, useState } from 'react';
import {
  Badge,
  Button,
  Card,
  Descriptions,
  Divider,
  Form,
  Input,
  InputNumber,
  Modal,
  Select,
  Space,
  Table,
  Tag,
  message,
} from 'antd';
import {
  CopyOutlined,
  DownloadOutlined,
  EyeOutlined,
  FileTextOutlined,
  HistoryOutlined,
  PlusOutlined,
  ShareAltOutlined,
} from '@ant-design/icons';
import { useQueryClient } from '@tanstack/react-query';
import DetailDrawer from '@/components/DetailDrawer';
import PageHeader from '@/components/PageHeader';
import { EmptyState, ErrorAlert } from '@/components/PageStatus';
import StatsRow from '@/components/StatsRow';
import { useCreateQuote, useCustomers, useQuote, useQuoteVersions, useQuotes } from '@/hooks/useQueries';
import { usePagination } from '@/hooks/usePagination';
import { QUOTE_STATUS, formatCurrency, statusTag } from '@/types/constants';
import type { Customer, Quote, QuoteItem, QuoteStatus } from '@/types/models';
import { getErrorMessage } from '@/utils/errors';
import { quoteApi } from '@/services/api';

// GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001 | US-QUOT-001,US-QUOT-002 | SC-QUOT-001

const { Option } = Select;

interface QuoteFormValues {
  customer_id: string;
  title: string;
  description?: string;
  total_amount?: number;
}

interface CompareRow {
  field: string;
  current: string;
  other: string;
}

export default function QuoteList() {
  const [detailQuoteId, setDetailQuoteId] = useState<string | null>(null);
  const [createVisible, setCreateVisible] = useState(false);
  const [shareVisible, setShareVisible] = useState(false);
  const [shareLink, setShareLink] = useState('');
  const [shareLoading, setShareLoading] = useState(false);
  const [compareVisible, setCompareVisible] = useState(false);
  const [compareRows, setCompareRows] = useState<CompareRow[]>([]);
  const [compareTitle, setCompareTitle] = useState('');
  const [versionCreating, setVersionCreating] = useState(false);
  const [form] = Form.useForm();

  const queryClient = useQueryClient();
  const { page, pageSize, apiParams, onChange } = usePagination(10);
  const { data, isLoading, error, refetch } = useQuotes(apiParams);
  const { data: quoteDetail, isLoading: detailLoading } = useQuote(detailQuoteId);
  const { data: versions = [], isLoading: versionsLoading, refetch: refetchVersions } = useQuoteVersions(detailQuoteId);
  const createQuote = useCreateQuote();

  const { data: customerList, isLoading: customersLoading } = useCustomers(
    { limit: 100 },
    { enabled: createVisible }
  );

  const quotes = data?.items ?? [];
  const total = data?.total ?? quotes.length;
  const customers = customerList?.items ?? [];

  const stats = useMemo(() => {
    const draftCount = quotes.filter(q => q.status === 'draft').length;
    const pendingCount = quotes.filter(q => q.status === 'pending').length;
    const approvedCount = quotes.filter(q => q.status === 'approved').length;
    const totalAmount = quotes.reduce((sum, q) => sum + (q.total_amount || 0), 0);
    return { draftCount, pendingCount, approvedCount, totalAmount };
  }, [quotes]);

  const errorMessage = error ? getErrorMessage(error, '加载失败') : '';

  const downloadBlob = (blob: Blob, filename: string) => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    window.setTimeout(() => window.URL.revokeObjectURL(url), 1000);
  };

  const handleCreate = async (values: QuoteFormValues) => {
    try {
      const cust = customers.find((c: Customer) => c.id === values.customer_id);
      await createQuote.mutateAsync({
        ...values,
        customer_name: cust?.name,
        customer_contact: cust?.contact_name,
        customer_phone: cust?.phone,
        subtotal: values.total_amount || 0,
        tax_rate: 6.0,
        tax_amount: (values.total_amount || 0) * 0.06,
        total_amount: (values.total_amount || 0) * 1.06,
      });
      message.success('报价创建成功');
      setCreateVisible(false);
      form.resetFields();
    } catch (err) {
      message.error('创建失败: ' + getErrorMessage(err, '创建失败'));
    }
  };

  const handleDownloadPdf = async (quote: Quote) => {
    if (!quote?.id) return;
    try {
      const res = await quoteApi.downloadPdf(quote.id);
      const filename = `quote_${quote.quote_number || quote.id}.pdf`;
      downloadBlob(res.data, filename);
    } catch {
      message.error('PDF 下载失败');
    }
  };

  const handleShare = async (quote: Quote) => {
    if (!quote?.id) return;
    setShareLoading(true);
    try {
      const res = await quoteApi.generateShare(quote.id);
      const token = res.data?.data?.share_token;
      if (!token) {
        throw new Error('missing token');
      }
      const link = `${window.location.origin}/quotes/share/${token}`;
      setShareLink(link);
      setShareVisible(true);
      message.success('分享链接已生成');
    } catch {
      message.error('生成分享链接失败');
    } finally {
      setShareLoading(false);
    }
  };

  const handleCopyShare = async () => {
    if (!shareLink) return;
    try {
      await navigator.clipboard.writeText(shareLink);
      message.success('链接已复制');
    } catch {
      message.error('复制失败，请手动复制');
    }
  };

  const handleCreateVersion = async () => {
    if (!detailQuoteId) return;
    setVersionCreating(true);
    try {
      await quoteApi.createVersion(detailQuoteId);
      message.success('新版本已创建');
      await Promise.all([
        queryClient.invalidateQueries({ queryKey: ['quote', detailQuoteId] }),
        queryClient.invalidateQueries({ queryKey: ['quote-versions', detailQuoteId] }),
        queryClient.invalidateQueries({ queryKey: ['quotes'] }),
      ]);
      refetchVersions();
    } catch {
      message.error('创建新版本失败');
    } finally {
      setVersionCreating(false);
    }
  };

  const buildCompareRows = (current: Quote, other: Quote): CompareRow[] => {
    const formatItems = (items: QuoteItem[]) =>
      items && items.length > 0
        ? items.map((it) => `${it.name} x ${it.quantity}${it.unit || ''}`).join('；')
        : '-';
    return [
      { field: '标题', current: current.title || '-', other: other.title || '-' },
      { field: '说明', current: current.description || '-', other: other.description || '-' },
      { field: '有效期', current: current.valid_until ? new Date(current.valid_until).toLocaleDateString('zh-CN') : '-', other: other.valid_until ? new Date(other.valid_until).toLocaleDateString('zh-CN') : '-' },
      { field: '小计', current: formatCurrency(current.subtotal), other: formatCurrency(other.subtotal) },
      { field: '折扣', current: formatCurrency(current.discount_amount), other: formatCurrency(other.discount_amount) },
      { field: '税率', current: `${current.tax_rate ?? '-'}%`, other: `${other.tax_rate ?? '-'}%` },
      { field: '税额', current: formatCurrency(current.tax_amount), other: formatCurrency(other.tax_amount) },
      { field: '总金额', current: formatCurrency(current.total_amount), other: formatCurrency(other.total_amount) },
      { field: '明细', current: formatItems(current.items || []), other: formatItems(other.items || []) },
    ];
  };

  const handleCompare = async (version: Quote) => {
    if (!quoteDetail?.id || !version?.id) return;
    if (version.id === quoteDetail.id) {
      message.info('请选择其他版本进行对比');
      return;
    }
    try {
      const res = await quoteApi.get(version.id);
      const other = res.data?.data || res.data;
      setCompareRows(buildCompareRows(quoteDetail, other));
      setCompareTitle(`版本对比：V${quoteDetail.version} vs V${other.version}`);
      setCompareVisible(true);
    } catch {
      message.error('版本对比失败');
    }
  };

  const columns = [
    {
      title: '报价单号',
      dataIndex: 'quote_number',
      key: 'quote_number',
      render: (text: string) => <strong>{text}</strong>,
    },
    {
      title: '客户',
      dataIndex: 'customer_name',
      key: 'customer_name',
    },
    {
      title: '标题',
      dataIndex: 'title',
      key: 'title',
      ellipsis: true,
    },
    {
      title: '金额',
      dataIndex: 'total_amount',
      key: 'total_amount',
      render: (amount: number) => formatCurrency(amount),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: QuoteStatus) => {
        const meta = status ? statusTag(QUOTE_STATUS, status) : { label: '-', color: 'default' };
        return <Tag color={meta.color}>{meta.label}</Tag>;
      },
    },
    {
      title: '创建时间',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => date ? new Date(date).toLocaleDateString() : '-',
    },
    {
      title: '操作',
      key: 'action',
      render: (_: string, record: Quote) => (
        <Space>
          <Button type="link" icon={<EyeOutlined />} size="small" onClick={() => setDetailQuoteId(record.id)}>
            查看
          </Button>
        </Space>
      ),
    },
  ];

  const statItems = [
    { title: '草稿报价', value: stats.draftCount, prefix: <FileTextOutlined />, color: '#999' },
    { title: '待审批', value: stats.pendingCount, prefix: <Badge status="processing" />, color: '#faad14' },
    { title: '已批准', value: stats.approvedCount, prefix: <Badge status="success" />, color: '#52c41a' },
    { title: '报价总额', value: stats.totalAmount, prefix: '¥', precision: 0, color: '#1890ff' },
  ];

  return (
    <div style={{ padding: 24 }}>
      <PageHeader
        title="报价管理"
        subtitle="创建与管理客户报价单"
        actions={(
          <Button type="primary" icon={<PlusOutlined />} onClick={() => setCreateVisible(true)}>
            新建报价
          </Button>
        )}
      />

      {errorMessage && (
        <ErrorAlert message={errorMessage} onRetry={refetch} />
      )}

      <StatsRow items={statItems} loading={isLoading} />

      <Card>
        <Table
          columns={columns}
          dataSource={quotes}
          rowKey="id"
          loading={isLoading}
          pagination={{
            current: page,
            pageSize,
            total,
            showSizeChanger: true,
            showTotal: (totalCount) => `共 ${totalCount} 条`,
            onChange,
          }}
          locale={{ emptyText: <EmptyState description="暂无报价数据" /> }}
        />
      </Card>

      <DetailDrawer
        title={quoteDetail?.title || '报价详情'}
        open={!!detailQuoteId}
        onClose={() => setDetailQuoteId(null)}
        loading={detailLoading}
        width={600}
      >
        {quoteDetail ? (
          <>
            <Space style={{ marginBottom: 12 }}>
              <Button icon={<DownloadOutlined />} onClick={() => handleDownloadPdf(quoteDetail)}>
                导出PDF
              </Button>
              <Button icon={<ShareAltOutlined />} loading={shareLoading} onClick={() => handleShare(quoteDetail)}>
                分享链接
              </Button>
              <Button icon={<HistoryOutlined />} loading={versionCreating} onClick={handleCreateVersion}>
                新建版本
              </Button>
            </Space>
            <Descriptions column={2} bordered size="small">
              <Descriptions.Item label="报价单号" span={2}>{quoteDetail.quote_number}</Descriptions.Item>
              <Descriptions.Item label="客户">{quoteDetail.customer_name}</Descriptions.Item>
              <Descriptions.Item label="联系人">{quoteDetail.customer_contact}</Descriptions.Item>
              <Descriptions.Item label="状态">
                <Tag color={statusTag(QUOTE_STATUS, quoteDetail.status || 'draft').color}>
                  {statusTag(QUOTE_STATUS, quoteDetail.status || 'draft').label}
                </Tag>
              </Descriptions.Item>
              <Descriptions.Item label="有效期">{quoteDetail.valid_until ? new Date(quoteDetail.valid_until).toLocaleDateString('zh-CN') : '-'}</Descriptions.Item>
              <Descriptions.Item label="小计">{formatCurrency(quoteDetail.subtotal)}</Descriptions.Item>
              <Descriptions.Item label="税率">{quoteDetail.tax_rate ?? '-'}%</Descriptions.Item>
              <Descriptions.Item label="税额">{formatCurrency(quoteDetail.tax_amount)}</Descriptions.Item>
              <Descriptions.Item label="总金额" span={2}>
                <strong style={{ fontSize: 16, color: '#1890ff' }}>{formatCurrency(quoteDetail.total_amount)}</strong>
              </Descriptions.Item>
              <Descriptions.Item label="说明" span={2}>{quoteDetail.description || '-'}</Descriptions.Item>
            </Descriptions>
            {quoteDetail.items?.length ? (
              <>
                <Divider />
                <h4>报价明细</h4>
                <Table
                  dataSource={quoteDetail.items}
                  rowKey="id"
                  size="small"
                  pagination={false}
                  columns={[
                    { title: '名称', dataIndex: 'name', key: 'name' },
                    { title: '数量', dataIndex: 'quantity', key: 'qty', render: (v: number, r: QuoteItem) => `${v} ${r.unit || ''}` },
                    { title: '单价', dataIndex: 'unit_price', key: 'price', render: (v: number) => formatCurrency(v) },
                    { title: '小计', dataIndex: 'total', key: 'total', render: (v: number) => formatCurrency(v) },
                  ]}
                />
              </>
            ) : (
              <Divider />
            )}
            <Divider />
            <h4>版本历史</h4>
            <Table
              dataSource={versions}
              rowKey="id"
              size="small"
              loading={versionsLoading}
              pagination={false}
              columns={[
                { title: '版本', dataIndex: 'version', key: 'version', render: (v: number) => `V${v}` },
                {
                  title: '状态',
                  dataIndex: 'status',
                  key: 'status',
                  render: (s: QuoteStatus) => {
                    const meta = s ? statusTag(QUOTE_STATUS, s) : { label: '-', color: 'default' };
                    return <Tag color={meta.color}>{meta.label}</Tag>;
                  },
                },
                { title: '金额', dataIndex: 'total_amount', key: 'total_amount', render: (v: number) => formatCurrency(v) },
                { title: '创建时间', dataIndex: 'created_at', key: 'created_at', render: (d: string) => d ? new Date(d).toLocaleDateString() : '-' },
                {
                  title: '操作',
                  key: 'action',
                  render: (_: string, record: Quote) => (
                    <Button type="link" size="small" onClick={() => handleCompare(record)}>
                      对比
                    </Button>
                  ),
                },
              ]}
            />
          </>
        ) : (
          <EmptyState description="暂无详情" />
        )}
      </DetailDrawer>

      <Modal
        title="新建报价"
        open={createVisible}
        onOk={() => form.submit()}
        onCancel={() => {
          setCreateVisible(false);
          form.resetFields();
        }}
        confirmLoading={createQuote.isPending}
        width={500}
      >
        <Form form={form} layout="vertical" onFinish={handleCreate} style={{ marginTop: 16 }}>
          <Form.Item name="customer_id" label="客户" rules={[{ required: true, message: '请选择客户' }]}
          >
            <Select placeholder="选择客户" showSearch optionFilterProp="children" loading={customersLoading}
            >
              {customers.map((c: Customer) => (
                <Option key={c.id} value={c.id}>{c.name}</Option>
              ))}
            </Select>
          </Form.Item>
          <Form.Item name="title" label="报价标题" rules={[{ required: true, message: '请输入标题' }]}
          >
            <Input placeholder="如：CRM企业版年度订阅" />
          </Form.Item>
          <Form.Item name="description" label="说明"><Input.TextArea rows={2} /></Form.Item>
          <Form.Item name="total_amount" label="预估金额(元)">
            <InputNumber style={{ width: '100%' }} min={0} precision={2} />
          </Form.Item>
        </Form>
      </Modal>

      <Modal title="分享链接" open={shareVisible} onCancel={() => setShareVisible(false)} footer={null}>
        <Input
          value={shareLink}
          readOnly
          addonAfter={<Button icon={<CopyOutlined />} onClick={handleCopyShare}>复制</Button>}
        />
        <p style={{ color: '#888', marginTop: 8 }}>客户无需登录即可查看报价</p>
      </Modal>

      <Modal title={compareTitle || '版本对比'} open={compareVisible} onCancel={() => setCompareVisible(false)} footer={null} width={700}>
        <Table
          dataSource={compareRows}
          rowKey="field"
          size="small"
          pagination={false}
          columns={[
            { title: '字段', dataIndex: 'field', key: 'field' },
            { title: '当前版本', dataIndex: 'current', key: 'current' },
            { title: '对比版本', dataIndex: 'other', key: 'other' },
          ]}
        />
      </Modal>
    </div>
  );
}
