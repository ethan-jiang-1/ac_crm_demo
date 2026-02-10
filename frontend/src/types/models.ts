// TRACE: FE-MODERN-001

export interface ApiResponse<T> {
  status?: string;
  message?: string;
  data: T;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  limit?: number;
  offset?: number;
}

export interface ListParams {
  limit?: number;
  offset?: number;
  search?: string;
  status?: string;
  [key: string]: unknown;
}

export type CustomerStatus = 'potential' | 'following' | 'quoted' | 'negotiating' | 'signed' | 'lost';
export type CustomerTier = 'S' | 'A' | 'B' | 'C';

export interface FollowUp {
  id: string;
  follow_up_type: string;
  content: string;
  created_at: string;
  next_follow_up_at?: string;
  next_follow_up_type?: string;
}

export interface Customer {
  id: string;
  name: string;
  contact_name?: string;
  phone?: string;
  email?: string;
  industry?: string;
  scale?: string;
  annual_revenue?: string;
  region?: string;
  address?: string;
  status: CustomerStatus;
  source?: string;
  score?: number;
  tier?: CustomerTier;
  rfm_recency?: number;
  rfm_frequency?: number;
  rfm_monetary?: number;
  tags?: string | string[] | null;
  owner_id?: string;
  team_id?: string;
  created_at: string;
  updated_at?: string;
  last_contact_at?: string;
  follow_ups?: FollowUp[];
}

export type ProductStatus = 'active' | 'inactive' | 'draft';
export type PricingModel = 'one_time' | 'subscription' | 'usage_based';
export type ProductType = 'software' | 'hardware' | 'service' | 'custom';

export interface ProductCategory {
  id: string;
  name: string;
  code?: string;
  path?: string;
  level?: number;
  parent_id?: string | null;
  sort_order?: number;
  icon?: string | null;
  description?: string | null;
  is_active?: boolean;
  created_at?: string;
  updated_at?: string;
}

export interface Product {
  id: string;
  name: string;
  code?: string;
  description?: string;
  short_description?: string;
  category_id?: string | null;
  product_type?: ProductType;
  pricing_model?: PricingModel;
  base_price?: number;
  currency?: string;
  attributes?: string | Record<string, unknown> | null;
  version?: string;
  status?: ProductStatus;
  created_at?: string;
  updated_at?: string;
}

export type OpportunityStage = 'lead' | 'needs_confirmation' | 'proposal' | 'quote' | 'negotiation' | 'won' | 'lost';
export type OpportunityStatus = 'open' | 'won' | 'lost';

export interface Opportunity {
  id: string;
  opportunity_number?: string;
  customer_id?: string;
  customer_name?: string;
  customer_contact?: string;
  customer_phone?: string;
  owner_id?: string;
  owner_name?: string;
  team_id?: string;
  title?: string;
  description?: string;
  requirements?: string;
  source?: string;
  stage?: OpportunityStage;
  status?: OpportunityStatus;
  stage_entered_at?: string;
  expected_amount?: number;
  probability?: number;
  expected_close_date?: string;
  actual_amount?: number;
  last_follow_up_at?: string;
  next_follow_up_at?: string;
  last_activity_at?: string;
  lost_reason?: string;
  competitor_name?: string;
  improvement_suggestion?: string;
  closed_at?: string;
  created_at?: string;
  updated_at?: string;
  created_by?: string;
  updated_by?: string;
}

export type CollectionTaskStatus = 'pending' | 'in_progress' | 'promised' | 'disputed' | 'refused' | 'completed' | 'escalated';
export type CollectionPriority = 'low' | 'medium' | 'high' | 'critical';

export interface CollectionTask {
  id: string;
  order_id?: string;
  customer_id?: string;
  customer_name?: string;
  assigned_to?: string;
  assigned_to_name?: string;
  amount?: number;
  amount_due?: number;
  amount_collected?: number;
  status?: CollectionTaskStatus;
  priority?: CollectionPriority;
  due_date?: string;
  promised_date?: string;
  next_follow_up_date?: string;
  follow_up_count?: number;
  notes?: string;
  created_at?: string;
}

export interface ReceivableAgingBucket {
  bucket?: string;
  label?: string;
  amount?: number;
  count?: number;
  range?: string;
}

export interface ReceivableAgingSummary {
  total_outstanding?: number;
  total_overdue?: number;
  [key: string]: number | undefined;
}

export interface ReceivableAgingResponse {
  summary?: ReceivableAgingSummary;
  aging_buckets?: Record<string, number>;
  aging_percentages?: Record<string, number>;
  total_receivable?: number;
  overdue_amount?: number;
  buckets?: ReceivableAgingBucket[];
}

export interface CollectionDashboard {
  total_tasks?: number;
  overdue_tasks?: number;
  total_due?: number;
  total_collected?: number;
  collection_rate?: number;
  pending_reminders?: number;
  by_status?: Record<string, number>;
  task_summary?: Record<string, number>;
  as_of?: string;
}

export interface PaymentPlanComparison {
  planned_amount?: number;
  actual_amount?: number;
  collection_rate?: number;
  rate?: number;
  period?: string;
}

export type HealthLevel = 'healthy' | 'attention' | 'risk' | 'high_risk';

export interface RiskHealthScore {
  id: string;
  customer_id: string;
  overall_score?: number;
  payment_score?: number;
  interaction_score?: number;
  growth_score?: number;
  satisfaction_score?: number;
  health_level?: HealthLevel;
  risk_factors?: string[];
  positive_factors?: string[];
  score_change?: number;
  calculated_at?: string;
}

export interface RiskHealthSummary {
  distribution?: Record<string, number>;
  average_score?: number;
  total_scored?: number;
  as_of?: string;
}

export type RiskAlertLevel = 'low' | 'medium' | 'high';
export type RiskAlertStatus = 'active' | 'acknowledged' | 'resolved' | 'ignored';

export interface RiskAlert {
  id: string;
  customer_id: string;
  alert_type?: string;
  alert_level?: RiskAlertLevel;
  signal_type?: string;
  title?: string;
  description?: string;
  suggested_action?: string;
  status?: RiskAlertStatus;
  assigned_to?: string;
  created_at?: string;
}

export interface RiskAlertDashboard {
  by_status?: Record<string, number>;
  by_level?: Record<string, number>;
  recent_24h?: number;
  as_of?: string;
}

export interface RiskDetectionResult {
  overdue_alerts?: number;
  inactivity_alerts?: number;
  total_created?: number;
  run_at?: string;
}

export type QuoteStatus = 'draft' | 'pending' | 'approved' | 'rejected' | 'sent' | 'accepted' | 'declined' | 'expired' | 'converted';

export interface QuoteItem {
  id: string;
  quote_id?: string;
  product_id?: string | null;
  item_type?: string;
  name: string;
  description?: string;
  quantity: number;
  unit?: string;
  unit_price: number;
  discount_percent?: number;
  discount_amount?: number;
  subtotal?: number;
  total: number;
  sort_order?: number;
  product_snapshot?: Record<string, unknown> | null;
  created_at?: string;
}

export interface Quote {
  id: string;
  quote_number?: string;
  version?: number;
  customer_id?: string;
  customer_name?: string;
  customer_contact?: string;
  customer_phone?: string;
  customer_email?: string;
  title?: string;
  description?: string;
  terms?: string;
  valid_until?: string;
  subtotal?: number;
  discount_amount?: number;
  tax_rate?: number;
  tax_amount?: number;
  total_amount?: number;
  currency?: string;
  status?: QuoteStatus;
  requires_approval?: boolean;
  approved_by?: string;
  approved_at?: string;
  approval_notes?: string;
  customer_response_at?: string;
  customer_notes?: string;
  order_id?: string;
  converted_at?: string;
  share_token?: string | null;
  parent_quote_id?: string | null;
  created_at?: string;
  updated_at?: string;
  created_by?: string;
  items?: QuoteItem[];
}

export type OrderStatus = 'draft' | 'pending' | 'confirmed' | 'processing' | 'shipped' | 'delivered' | 'completed' | 'cancelled' | 'refunded';
export type PaymentStatus = 'pending' | 'partial' | 'paid' | 'overdue' | 'refunded';

export interface OrderItem {
  id: string;
  order_id?: string;
  product_id?: string | null;
  name: string;
  description?: string;
  quantity: number;
  unit?: string;
  unit_price: number;
  discount_percent?: number;
  discount_amount?: number;
  subtotal?: number;
  total: number;
  delivered_quantity?: number;
  sort_order?: number;
  product_snapshot?: Record<string, unknown> | null;
  created_at?: string;
}

export interface Order {
  id: string;
  order_number?: string;
  customer_id?: string;
  customer_name?: string;
  customer_contact?: string;
  customer_phone?: string;
  customer_email?: string;
  quote_id?: string | null;
  title?: string;
  description?: string;
  terms?: string;
  delivery_address?: string;
  expected_delivery_date?: string;
  subtotal?: number;
  discount_amount?: number;
  tax_rate?: number;
  tax_amount?: number;
  shipping_amount?: number;
  total_amount?: number;
  currency?: string;
  payment_status?: PaymentStatus;
  paid_amount?: number;
  remaining_amount?: number;
  status?: OrderStatus;
  contract_number?: string;
  contract_signed_at?: string;
  contract_file_url?: string;
  shipped_at?: string;
  delivered_at?: string;
  tracking_number?: string;
  created_at?: string;
  updated_at?: string;
  created_by?: string;
  updated_by?: string;
  items?: OrderItem[];
}
