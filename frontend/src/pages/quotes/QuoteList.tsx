import { useState, useEffect } from 'react';
import {
  Card, Table, Tag, Button, Space, Badge, Statistic, Row, Col,
  Drawer, Descriptions, Divider, Modal, Form, Input, Select, InputNumber, message, Spin
} from 'antd';
import { FileTextOutlined, PlusOutlined, EyeOutlined } from '@ant-design/icons';
import { quoteApi, customerApi } from '../../services/api';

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
    } catch { message.error('加载报价详情失败'); }
    finally { setDetailLoading(false); }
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
    </div>
  );
}
