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

export const ORDER_STATUS = {
  draft: { label: '草稿', color: 'default' },
  pending: { label: '待确认', color: 'processing' },
  confirmed: { label: '已确认', color: 'blue' },
  processing: { label: '处理中', color: 'orange' },
  shipped: { label: '已发货', color: 'cyan' },
  delivered: { label: '已交付', color: 'geekblue' },
  completed: { label: '已完成', color: 'success' },
  cancelled: { label: '已取消', color: 'error' },
  refunded: { label: '已退款', color: 'purple' },
} as const;

export const PAYMENT_STATUS = {
  pending: { label: '待支付', color: 'default' },
  partial: { label: '部分支付', color: 'warning' },
  paid: { label: '已付清', color: 'success' },
  overdue: { label: '已逾期', color: 'error' },
  refunded: { label: '已退款', color: 'purple' },
} as const;

export const PRODUCT_STATUS = {
  active: { label: '上架', color: 'success' },
  inactive: { label: '下架', color: 'default' },
  draft: { label: '草稿', color: 'warning' },
} as const;

export const PRODUCT_TYPE_LABELS: Record<string, string> = {
  software: '软件',
  hardware: '硬件',
  service: '服务',
  custom: '定制',
};

export const PRODUCT_TYPE_ICONS: Record<string, string> = {
  software: '💻',
  hardware: '🔧',
  service: '📋',
  custom: '✨',
};

export const PRICING_MODEL_LABELS: Record<string, string> = {
  one_time: '一次性',
  subscription: '订阅制',
  usage_based: '按量计费',
};

export const OPPORTUNITY_STAGE = {
  lead: { label: '线索', color: 'blue' },
  needs_confirmation: { label: '需求确认', color: 'cyan' },
  proposal: { label: '方案', color: 'geekblue' },
  quote: { label: '报价', color: 'purple' },
  negotiation: { label: '谈判', color: 'orange' },
  won: { label: '签约', color: 'green' },
  lost: { label: '丢单', color: 'red' },
} as const;

export const COLLECTION_TASK_STATUS = {
  pending: { label: '待处理', color: 'default' },
  in_progress: { label: '进行中', color: 'processing' },
  promised: { label: '已承诺', color: 'blue' },
  disputed: { label: '有争议', color: 'orange' },
  refused: { label: '已拒绝', color: 'red' },
  completed: { label: '已完成', color: 'green' },
  escalated: { label: '已升级', color: 'volcano' },
} as const;

export const COLLECTION_PRIORITY = {
  low: { label: '低', color: 'default' },
  medium: { label: '中', color: 'blue' },
  high: { label: '高', color: 'orange' },
  critical: { label: '紧急', color: 'red' },
} as const;

export const RISK_ALERT_LEVEL = {
  low: { label: '低', color: 'blue' },
  medium: { label: '中', color: 'orange' },
  high: { label: '高', color: 'red' },
} as const;

export const RISK_ALERT_STATUS = {
  active: { label: '活跃', color: 'red' },
  acknowledged: { label: '已确认', color: 'orange' },
  resolved: { label: '已解决', color: 'green' },
  ignored: { label: '已忽略', color: 'default' },
} as const;

export const HEALTH_LEVEL = {
  healthy: { label: '健康', color: '#52c41a' },
  attention: { label: '关注', color: '#faad14' },
  risk: { label: '风险', color: '#ff7a45' },
  high_risk: { label: '高风险', color: '#ff4d4f' },
} as const;

export const FUNNEL_STAGE = {
  leads: { label: '线索', color: 'blue' },
  followed: { label: '跟进', color: 'cyan' },
  quoted: { label: '已报价', color: 'geekblue' },
  accepted: { label: '已接受', color: 'purple' },
  ordered: { label: '已下单', color: 'orange' },
  completed: { label: '已完成', color: 'green' },
} as const;

export const DASHBOARD_KPI_COLORS = {
  primary: '#1890ff',
  success: '#52c41a',
  warning: '#faad14',
  purple: '#722ed1',
} as const;

export const formatCurrency = (value?: number | null, precision = 0) => (
  value == null
    ? '-'
    : `¥${Number(value).toLocaleString(undefined, {
      minimumFractionDigits: precision,
      maximumFractionDigits: precision,
    })}`
);

export function statusTag<T extends string>(
  map: Record<T, { label: string; color: string }>,
  value: T
) {
  return map[value] || { label: value, color: 'default' };
}
