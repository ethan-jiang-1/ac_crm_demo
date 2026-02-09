// TRACE: FE-MODERN-001

export const CUSTOMER_STATUS = {
  potential: { label: '潜在客户', color: 'default' },
  following: { label: '跟进中', color: 'processing' },
  quoted: { label: '已报价', color: 'warning' },
  negotiating: { label: '谈判中', color: 'blue' },
  signed: { label: '已签约', color: 'success' },
  lost: { label: '已流失', color: 'error' },
} as const;

export const CUSTOMER_TIER_COLORS: Record<string, string> = {
  S: '#ff5722',
  A: '#ff9800',
  B: '#2196f3',
  C: '#9e9e9e',
};

export const QUOTE_STATUS = {
  draft: { label: '草稿', color: 'default' },
  pending: { label: '待审批', color: 'processing' },
  approved: { label: '已批准', color: 'success' },
  rejected: { label: '已拒绝', color: 'error' },
  sent: { label: '已发送', color: 'blue' },
  accepted: { label: '已接受', color: 'green' },
  declined: { label: '已拒绝', color: 'orange' },
  expired: { label: '已过期', color: 'default' },
  converted: { label: '已转订单', color: 'purple' },
} as const;

export function statusTag<T extends string>(
  map: Record<T, { label: string; color: string }>,
  value: T
) {
  return map[value] || { label: value, color: 'default' };
}
