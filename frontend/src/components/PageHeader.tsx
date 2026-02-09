// TRACE: FE-MODERN-001

import type { ReactNode } from 'react';

interface PageHeaderProps {
  title: string;
  subtitle?: string;
  meta?: string;
  actions?: ReactNode;
}

export default function PageHeader({ title, subtitle, meta, actions }: PageHeaderProps) {
  return (
    <div
      style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'flex-start',
        flexWrap: 'wrap',
        gap: 16,
        marginBottom: 24,
      }}
    >
      <div>
        <h1 style={{ margin: 0 }}>{title}</h1>
        {subtitle && (
          <p style={{ color: '#666', marginTop: 8, marginBottom: 0 }}>
            {subtitle}
          </p>
        )}
        {meta && (
          <div style={{ color: '#999', fontSize: 12, marginTop: 6 }}>
            {meta}
          </div>
        )}
      </div>
      {actions ? (
        <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
          {actions}
        </div>
      ) : null}
    </div>
  );
}
