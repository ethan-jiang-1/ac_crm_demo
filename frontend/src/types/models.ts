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
  [key: string]: any;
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
  product_snapshot?: Record<string, any> | null;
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
