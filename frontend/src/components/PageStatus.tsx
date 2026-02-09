// TRACE: FE-MODERN-001

import { Alert, Button, Empty } from 'antd';
import { ReloadOutlined } from '@ant-design/icons';

export function ErrorAlert({ message, onRetry }: { message: string; onRetry: () => void }) {
  return (
    <Alert
      message="加载失败"
      description={message}
      type="error"
      showIcon
      style={{ marginBottom: 16 }}
      action={<Button size="small" icon={<ReloadOutlined />} onClick={onRetry}>重试</Button>}
    />
  );
}

export function EmptyState({ description = '暂无数据' }: { description?: string }) {
  return <Empty description={description} style={{ padding: 48 }} />;
}
