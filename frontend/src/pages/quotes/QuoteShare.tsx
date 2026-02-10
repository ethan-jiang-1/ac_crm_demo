import { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { Card, Descriptions, Table, Tag, Button, Spin, Alert, Space, message } from 'antd';
import { DownloadOutlined } from '@ant-design/icons';
import { quoteApi } from '../../services/api';
import { QUOTE_STATUS, formatCurrency, statusTag } from '../../types/constants';
import type { Quote, QuoteItem, QuoteStatus } from '../../types/models';
import { unwrapApi } from '../../utils/api';
import { getErrorMessage } from '../../utils/errors';

// GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001 | US-QUOT-001,US-QUOT-002 | SC-QUOT-001

export default function QuoteShare() {
  const { token } = useParams();
  const [quote, setQuote] = useState<Quote | null>(null);
  const [loading, setLoading] = useState(true);
  const [expired, setExpired] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchQuote = async () => {
      if (!token) {
        setError('分享链接无效');
        setLoading(false);
        return;
      }
      setLoading(true);
      try {
        const res = await quoteApi.getShared(token);
        setQuote(unwrapApi<Quote>(res));
      } catch (err) {
        const status = (err as { response?: { status?: number } })?.response?.status;
        if (status === 410) {
          setExpired(true);
        } else {
          setError(getErrorMessage(err, '分享链接无效或已失效'));
        }
      } finally {
        setLoading(false);
      }
    };
    fetchQuote();
  }, [token]);

  const downloadBlob = (blob: Blob, filename: string) => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    window.setTimeout(() => window.URL.revokeObjectURL(url), 1000);
  };

  const handleDownloadPdf = async () => {
    if (!token || !quote) return;
    try {
      const res = await quoteApi.downloadSharedPdf(token);
      const filename = `quote_${quote.quote_number || quote.id}.pdf`;
      downloadBlob(res.data, filename);
    } catch (err) {
      message.error(getErrorMessage(err, 'PDF 下载失败'));
    }
  };

  const items = quote?.items ?? [];

  return (
    <div style={{ padding: 24 }}>
      <Spin spinning={loading}>
        {expired && (
          <Alert
            type="warning"
            message="报价已过期"
            description="该报价单已超过有效期，请联系销售获取最新报价。"
            showIcon
          />
        )}
        {error && !expired && (
          <Alert type="error" message={error} showIcon />
        )}
        {quote && !expired && (
          <Card
            title={`报价单：${quote.title || quote.quote_number}`}
            extra={<Link to="/login">登录查看完整详情</Link>}
          >
            <Space style={{ marginBottom: 12 }}>
              <Button icon={<DownloadOutlined />} onClick={handleDownloadPdf}>
                下载PDF
              </Button>
            </Space>
            <Descriptions column={2} bordered size="small">
              <Descriptions.Item label="报价单号" span={2}>{quote.quote_number}</Descriptions.Item>
              <Descriptions.Item label="客户">{quote.customer_name}</Descriptions.Item>
              <Descriptions.Item label="联系人">{quote.customer_contact}</Descriptions.Item>
              <Descriptions.Item label="状态">
                {(() => {
                  const meta = statusTag(QUOTE_STATUS, (quote.status || 'draft') as QuoteStatus);
                  return <Tag color={meta.color}>{meta.label}</Tag>;
                })()}
              </Descriptions.Item>
              <Descriptions.Item label="有效期">{quote.valid_until ? new Date(quote.valid_until).toLocaleDateString('zh-CN') : '-'}</Descriptions.Item>
              <Descriptions.Item label="小计">{formatCurrency(quote.subtotal)}</Descriptions.Item>
              <Descriptions.Item label="税率">{quote.tax_rate}%</Descriptions.Item>
              <Descriptions.Item label="税额">{formatCurrency(quote.tax_amount)}</Descriptions.Item>
              <Descriptions.Item label="总金额" span={2}><strong style={{ fontSize: 16, color: '#1890ff' }}>{formatCurrency(quote.total_amount)}</strong></Descriptions.Item>
              <Descriptions.Item label="说明" span={2}>{quote.description || '-'}</Descriptions.Item>
            </Descriptions>
            {items.length > 0 && (
              <>
                <h4 style={{ marginTop: 16 }}>报价明细</h4>
                <Table
                  dataSource={items}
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
            )}
          </Card>
        )}
      </Spin>
    </div>
  );
}
