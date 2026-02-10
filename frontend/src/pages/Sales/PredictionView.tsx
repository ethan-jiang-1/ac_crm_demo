// GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
import { useEffect, useState } from 'react';
import { Card, Row, Col, Statistic, Tag, Spin, message } from 'antd';
import { funnelApi } from '../../services/api';
import { formatCurrency } from '../../types/constants';
import { unwrapApi } from '../../utils/api';
import { getErrorMessage } from '../../utils/errors';

interface PredictionResponse {
  predicted_month?: number;
  predicted_quarter?: number;
  confidence?: number;
  confidence_interval?: {
    lower?: number;
    upper?: number;
  };
  data_sufficient?: boolean;
  message?: string;
  pipeline_value?: number;
  actual_value?: number;
}

export default function PredictionView() {
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<PredictionResponse | null>(null);

  const fetchPrediction = async () => {
    setLoading(true);
    try {
      const res = await funnelApi.predictions();
      setData(unwrapApi<PredictionResponse>(res));
    } catch (err) {
      message.error(getErrorMessage(err, '加载预测数据失败'));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchPrediction(); }, []);

  return (
    <div style={{ padding: 24 }}>
      <div style={{ marginBottom: 24 }}>
        <h1 style={{ margin: 0 }}>AI 业绩预测</h1>
        <p style={{ color: '#666', marginTop: 8 }}>预测本月/本季度销售表现与置信区间</p>
      </div>

      <Spin spinning={loading}>
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col span={8}>
            <Card>
              <Statistic title="本月预测业绩" value={data?.predicted_month || 0} prefix="¥" precision={0} />
            </Card>
          </Col>
          <Col span={8}>
            <Card>
              <Statistic title="本季度预测业绩" value={data?.predicted_quarter || 0} prefix="¥" precision={0} />
            </Card>
          </Col>
          <Col span={8}>
            <Card>
              <Statistic title="置信度" value={(data?.confidence || 0) * 100} suffix="%" precision={0} />
            </Card>
          </Col>
        </Row>

        <Row gutter={16}>
          <Col span={12}>
            <Card title="预测区间" size="small">
              <p style={{ margin: 0 }}>
                {formatCurrency(data?.confidence_interval?.lower || 0)}
                {' '} - {' '}
                {formatCurrency(data?.confidence_interval?.upper || 0)}
              </p>
              <Tag color={data?.data_sufficient ? 'green' : 'orange'} style={{ marginTop: 8 }}>
                {data?.message || '数据评估中'}
              </Tag>
            </Card>
          </Col>
          <Col span={12}>
            <Card title="漏斗贡献" size="small">
              <p style={{ margin: 0 }}>当前漏斗贡献：{formatCurrency(data?.pipeline_value || 0)}</p>
              <p style={{ margin: '8px 0 0' }}>已成交金额：{formatCurrency(data?.actual_value || 0)}</p>
            </Card>
          </Col>
        </Row>
      </Spin>
    </div>
  );
}
