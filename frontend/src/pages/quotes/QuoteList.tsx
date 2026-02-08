import { useState, useEffect } from 'react';
import {
  Card, Table, Tag, Button, Space, Badge, Statistic, Row, Col,
  Drawer, Descriptions, Divider, Modal, Form, Input, Select, InputNumber, message, Spin
} from 'antd';
import { FileTextOutlined, PlusOutlined, EyeOutlined, DownloadOutlined, ShareAltOutlined, CopyOutlined, HistoryOutlined } from '@ant-design/icons';
import { quoteApi, customerApi } from '../../services/api';

// GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001 | US-QUOT-001,US-QUOT-002 | SC-QUOT-001
const statusColors: Record<string, string> = {
  draft: 'default',
  pending: 'processing',
  approved: 'success',
  rejected: 'error',
  sent: 'blue',
  accepted: 'green',
  declined: 'orange',
  expired: 'default',
  converted: 'purple',
};

const statusLabels: Record<string, string> = {
  draft: '草稿',
  pending: '待审批',
  approved: '已批准',
  rejected: '已拒绝',
  sent: '已发送',
  accepted: '已接受',
  declined: '已拒绝',
  expired: '已过期',
  converted: '已转订单',
};

export default function QuoteList() {
  const [quotes, setQuotes] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 10, total: 0 });
  const [detailVisible, setDetailVisible] = useState(false);
  const [selectedQuote, setSelectedQuote] = useState<any>(null);
  const [detailLoading, setDetailLoading] = useState(false);
  const [createVisible, setCreateVisible] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [customers, setCustomers] = useState<any[]>([]);
  const [shareVisible, setShareVisible] = useState(false);
  const [shareLink, setShareLink] = useState('');
  const [shareLoading, setShareLoading] = useState(false);
  const [versions, setVersions] = useState<any[]>([]);
  const [versionsLoading, setVersionsLoading] = useState(false);
  const [compareVisible, setCompareVisible] = useState(false);
  const [compareRows, setCompareRows] = useState<any[]>([]);
  const [compareTitle, setCompareTitle] = useState('');
  const [versionCreating, setVersionCreating] = useState(false);
  const [form] = Form.useForm();

  const fetchQuotes = async (page = 1, pageSize = 10) => {
    setLoading(true);
    try {
      const res = await quoteApi.list({ limit: pageSize, offset: (page - 1) * pageSize });
      setQuotes(res.data.items || []);
      setPagination({ ...pagination, current: page, total: res.data.total });
    } catch (err) {
      console.error('Failed to fetch quotes:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchQuotes();
  }, []);

  const loadQuoteDetail = async (id: string) => {
    setDetailVisible(true);
    setDetailLoading(true);
    try {
      const res = await quoteApi.get(id);
      setSelectedQuote(res.data.data || res.data);
      loadVersions(id);
    } catch { message.error('加载报价详情失败'); }
    finally { setDetailLoading(false); }
  };

  const loadVersions = async (id: string) => {
    setVersionsLoading(true);
    try {
      const res = await quoteApi.getVersions(id);
      const data = res.data.data || res.data;
      setVersions(Array.isArray(data) ? data : []);
    } catch {
      setVersions([]);
    } finally {
      setVersionsLoading(false);
    }
  };

  const openCreate = async () => {
    setCreateVisible(true);
    try {
      const res = await customerApi.list({ limit: 100 });
      setCustomers(res.data.items || []);
    } catch { /* ignore */ }
  };

  const handleCreate = async (values: any) => {
    setSubmitting(true);
    try {
      const cust = customers.find((c: any) => c.id === values.customer_id);
      await quoteApi.create({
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
      fetchQuotes();
    } catch (err: any) {
      message.error('创建失败: ' + (err.response?.data?.detail || err.message));
    } finally { setSubmitting(false); }
  };

  const downloadBlob = (blob: Blob, filename: string) => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    window.setTimeout(() => window.URL.revokeObjectURL(url), 1000);
  };

  const handleDownloadPdf = async (quote: any) => {
    if (!quote?.id) return;
    try {
      const res = await quoteApi.downloadPdf(quote.id);
      const filename = `quote_${quote.quote_number || quote.id}.pdf`;
      downloadBlob(res.data, filename);
    } catch {
      message.error('PDF 下载失败');
    }
  };

  const handleShare = async (quote: any) => {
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
    } catch (err: any) {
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

  const handleCreateVersion = async (quote: any) => {
    if (!quote?.id) return;
    setVersionCreating(true);
    try {
      await quoteApi.createVersion(quote.id);
      message.success('新版本已创建');
      loadVersions(quote.id);
    } catch {
      message.error('创建新版本失败');
    } finally {
      setVersionCreating(false);
    }
  };

  const buildCompareRows = (current: any, other: any) => {
    const formatCurrency = (value: any) =>
      value === null || value === undefined ? '-' : `¥${Number(value).toLocaleString()}`;
    const formatItems = (items: any[]) =>
      items && items.length > 0
        ? items.map((it) => `${it.name} x ${it.quantity}${it.unit || ''}`).join('；')
        : '-';
    const rows = [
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
    return rows;
  };

  const handleCompare = async (version: any) => {
    if (!selectedQuote?.id || !version?.id) return;
    if (version.id === selectedQuote.id) {
      message.info('请选择其他版本进行对比');
      return;
    }
    try {
      const res = await quoteApi.get(version.id);
      const other = res.data.data || res.data;
      setCompareRows(buildCompareRows(selectedQuote, other));
      setCompareTitle(`版本对比：V${selectedQuote.version} vs V${other.version}`);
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
      render: (amount: number) => `¥${amount?.toLocaleString() || 0}`,
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Tag color={statusColors[status] || 'default'}>
          {statusLabels[status] || status}
        </Tag>
      ),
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
      render: (_: any, record: any) => (
        <Space>
          <Button type="link" icon={<EyeOutlined />} size="small" onClick={() => loadQuoteDetail(record.id)}>
            查看
          </Button>
        </Space>
      ),
    },
  ];

  // Calculate statistics
  const draftCount = quotes.filter(q => q.status === 'draft').length;
  const pendingCount = quotes.filter(q => q.status === 'pending').length;
  const approvedCount = quotes.filter(q => q.status === 'approved').length;
  const totalAmount = quotes.reduce((sum, q) => sum + (q.total_amount || 0), 0);

  return (
    <div style={{ padding: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <div>
          <h1 style={{ margin: 0 }}>📄 报价管理</h1>
          <p style={{ color: '#666', marginTop: 8 }}>创建和管理客户报价单</p>
        </div>
        <Button type="primary" icon={<PlusOutlined />} onClick={openCreate}>
          新建报价
        </Button>
      </div>

      {/* Statistics */}
      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="草稿报价"
              value={draftCount}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#999' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="待审批"
              value={pendingCount}
              prefix={<Badge status="processing" />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="已批准"
              value={approvedCount}
              prefix={<Badge status="success" />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="报价总额"
              value={totalAmount}
              prefix="¥"
              precision={0}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
      </Row>

      {/* Quote List */}
      <Card>
        <Table
          columns={columns}
          dataSource={quotes}
          rowKey="id"
          loading={loading}
          pagination={{
            ...pagination,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 条`,
          }}
          onChange={(page) => fetchQuotes(page.current, page.pageSize)}
        />
      </Card>

      {/* Detail Drawer */}
      <Drawer title={selectedQuote?.title || '报价详情'} open={detailVisible} width={600}
        onClose={() => { setDetailVisible(false); setSelectedQuote(null); }}>
        <Spin spinning={detailLoading}>
          {selectedQuote && (
            <>
              <Space style={{ marginBottom: 12 }}>
                <Button icon={<DownloadOutlined />} onClick={() => handleDownloadPdf(selectedQuote)}>
                  导出PDF
                </Button>
                <Button icon={<ShareAltOutlined />} loading={shareLoading} onClick={() => handleShare(selectedQuote)}>
                  分享链接
                </Button>
                <Button icon={<HistoryOutlined />} loading={versionCreating} onClick={() => handleCreateVersion(selectedQuote)}>
                  新建版本
                </Button>
              </Space>
              <Descriptions column={2} bordered size="small">
                <Descriptions.Item label="报价单号" span={2}>{selectedQuote.quote_number}</Descriptions.Item>
                <Descriptions.Item label="客户">{selectedQuote.customer_name}</Descriptions.Item>
                <Descriptions.Item label="联系人">{selectedQuote.customer_contact}</Descriptions.Item>
                <Descriptions.Item label="状态"><Tag color={statusColors[selectedQuote.status]}>{statusLabels[selectedQuote.status]}</Tag></Descriptions.Item>
                <Descriptions.Item label="有效期">{selectedQuote.valid_until ? new Date(selectedQuote.valid_until).toLocaleDateString('zh-CN') : '-'}</Descriptions.Item>
                <Descriptions.Item label="小计">¥{selectedQuote.subtotal?.toLocaleString()}</Descriptions.Item>
                <Descriptions.Item label="税率">{selectedQuote.tax_rate}%</Descriptions.Item>
                <Descriptions.Item label="税额">¥{selectedQuote.tax_amount?.toLocaleString()}</Descriptions.Item>
                <Descriptions.Item label="总金额" span={2}><strong style={{ fontSize: 16, color: '#1890ff' }}>¥{selectedQuote.total_amount?.toLocaleString()}</strong></Descriptions.Item>
                <Descriptions.Item label="说明" span={2}>{selectedQuote.description || '-'}</Descriptions.Item>
              </Descriptions>
              {selectedQuote.items?.length > 0 && (
                <>
                  <Divider />
                  <h4>报价明细</h4>
                  <Table dataSource={selectedQuote.items} rowKey="id" size="small" pagination={false}
                    columns={[
                      { title: '名称', dataIndex: 'name', key: 'name' },
                      { title: '数量', dataIndex: 'quantity', key: 'qty', render: (v: number, r: any) => `${v} ${r.unit || ''}` },
                      { title: '单价', dataIndex: 'unit_price', key: 'price', render: (v: number) => `¥${v?.toLocaleString()}` },
                      { title: '小计', dataIndex: 'total', key: 'total', render: (v: number) => `¥${v?.toLocaleString()}` },
                    ]} />
                </>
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
                  { title: '状态', dataIndex: 'status', key: 'status', render: (s: string) => <Tag color={statusColors[s] || 'default'}>{statusLabels[s] || s}</Tag> },
                  { title: '金额', dataIndex: 'total_amount', key: 'total_amount', render: (v: number) => `¥${v?.toLocaleString()}` },
                  { title: '创建时间', dataIndex: 'created_at', key: 'created_at', render: (d: string) => d ? new Date(d).toLocaleDateString() : '-' },
                  {
                    title: '操作',
                    key: 'action',
                    render: (_: any, record: any) => (
                      <Button type="link" size="small" onClick={() => handleCompare(record)}>
                        对比
                      </Button>
                    ),
                  },
                ]}
              />
            </>
          )}
        </Spin>
      </Drawer>

      {/* Create Modal */}
      <Modal title="新建报价" open={createVisible} onOk={() => form.submit()} onCancel={() => { setCreateVisible(false); form.resetFields(); }}
        confirmLoading={submitting} width={500}>
        <Form form={form} layout="vertical" onFinish={handleCreate} style={{ marginTop: 16 }}>
          <Form.Item name="customer_id" label="客户" rules={[{ required: true, message: '请选择客户' }]}>
            <Select placeholder="选择客户" showSearch optionFilterProp="children">
              {customers.map((c: any) => <Select.Option key={c.id} value={c.id}>{c.name}</Select.Option>)}
            </Select>
          </Form.Item>
          <Form.Item name="title" label="报价标题" rules={[{ required: true, message: '请输入标题' }]}>
            <Input placeholder="如：CRM企业版年度订阅" />
          </Form.Item>
          <Form.Item name="description" label="说明"><Input.TextArea rows={2} /></Form.Item>
          <Form.Item name="total_amount" label="预估金额(元)"><InputNumber style={{ width: '100%' }} min={0} precision={2} /></Form.Item>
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
