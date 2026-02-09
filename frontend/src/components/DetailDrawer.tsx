// TRACE: FE-MODERN-001

import { Drawer, Skeleton } from 'antd';
import type { ReactNode } from 'react';

interface DetailDrawerProps {
  title: string;
  open: boolean;
  onClose: () => void;
  loading: boolean;
  width?: number;
  children: ReactNode;
}

export default function DetailDrawer({ title, open, onClose, loading, width = 560, children }: DetailDrawerProps) {
  return (
    <Drawer title={title} open={open} onClose={onClose} width={width} destroyOnClose>
      {loading ? (
        <Skeleton active paragraph={{ rows: 10 }} />
      ) : (
        children
      )}
    </Drawer>
  );
}
