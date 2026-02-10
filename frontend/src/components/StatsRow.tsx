// TRACE: FE-MODERN-001

import { Card, Col, Row, Skeleton, Statistic } from 'antd';
import type { ReactNode } from 'react';

interface StatCard {
  title: string;
  value: number | string;
  prefix?: ReactNode;
  suffix?: string;
  precision?: number;
  color?: string;
  extra?: ReactNode;
}

interface StatsRowProps {
  items: StatCard[];
  loading?: boolean;
}

export default function StatsRow({ items, loading }: StatsRowProps) {
  return (
    <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
      {items.map((item, index) => (
        <Col xs={12} sm={12} md={6} key={item.title || index}>
          {loading ? (
            <Card>
              <Skeleton active paragraph={false} />
            </Card>
          ) : (
            <Card>
              <Statistic
                title={item.title}
                value={item.value}
                prefix={item.prefix}
                suffix={item.suffix}
                precision={item.precision}
                valueStyle={item.color ? { color: item.color } : undefined}
              />
              {item.extra}
            </Card>
          )}
        </Col>
      ))}
    </Row>
  );
}
