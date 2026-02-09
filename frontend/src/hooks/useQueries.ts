// TRACE: FE-MODERN-001

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import type { QueryKey, UseQueryOptions } from '@tanstack/react-query';
import { customerApi, opportunityApi, orderApi, productApi, quoteApi } from '@/services/api';
import type { ApiResponse, Customer, ListParams, Opportunity, Order, PaginatedResponse, Product, ProductCategory, Quote } from '@/types/models';

type QueryOptions<T> = Omit<UseQueryOptions<T, unknown, T, QueryKey>, 'queryKey' | 'queryFn'>;

const buildListKey = (params?: ListParams) => {
  if (!params) return [];
  return Object.entries(params)
    .filter(([, value]) => value !== undefined && value !== null && value !== '')
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([key, value]) => `${key}:${String(value)}`);
};

export function useCustomers(params?: ListParams, options?: QueryOptions<PaginatedResponse<Customer>>) {
  return useQuery({
    queryKey: ['customers', ...buildListKey(params)],
    queryFn: () => customerApi.list(params).then(r => r.data as PaginatedResponse<Customer>),
    ...options,
  });
}

export function useCustomer(id: string | null, options?: QueryOptions<Customer>) {
  return useQuery({
    queryKey: ['customer', id],
    queryFn: () => customerApi.get(id as string).then(r => {
      const payload = r.data as ApiResponse<Customer> | Customer;
      return 'data' in payload ? payload.data : payload;
    }),
    enabled: !!id,
    ...options,
  });
}

export function useCreateCustomer() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: Partial<Customer>) => customerApi.create(data).then(r => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['customers'] }),
  });
}

export function useQuotes(params?: ListParams, options?: QueryOptions<PaginatedResponse<Quote>>) {
  return useQuery({
    queryKey: ['quotes', ...buildListKey(params)],
    queryFn: () => quoteApi.list(params).then(r => r.data as PaginatedResponse<Quote>),
    ...options,
  });
}

export function useQuote(id: string | null, options?: QueryOptions<Quote>) {
  return useQuery({
    queryKey: ['quote', id],
    queryFn: () => quoteApi.get(id as string).then(r => {
      const payload = r.data as ApiResponse<Quote> | Quote;
      return 'data' in payload ? payload.data : payload;
    }),
    enabled: !!id,
    ...options,
  });
}

export function useQuoteVersions(id: string | null, options?: QueryOptions<Quote[]>) {
  return useQuery({
    queryKey: ['quote-versions', id],
    queryFn: () => quoteApi.getVersions(id as string).then(r => {
      const payload = r.data as ApiResponse<Quote[]> | Quote[];
      if (Array.isArray(payload)) return payload;
      return payload.data || [];
    }),
    enabled: !!id,
    ...options,
  });
}

export function useCreateQuote() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: Partial<Quote>) => quoteApi.create(data).then(r => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['quotes'] }),
  });
}

export function useOrders(params?: ListParams, options?: QueryOptions<PaginatedResponse<Order>>) {
  return useQuery({
    queryKey: ['orders', ...buildListKey(params)],
    queryFn: () => orderApi.list(params).then(r => r.data as PaginatedResponse<Order>),
    ...options,
  });
}

export function useOrder(id: string | null, options?: QueryOptions<Order>) {
  return useQuery({
    queryKey: ['order', id],
    queryFn: () => orderApi.get(id as string).then(r => {
      const payload = r.data as ApiResponse<Order> | Order;
      return 'data' in payload ? payload.data : payload;
    }),
    enabled: !!id,
    ...options,
  });
}

export function useCreateOrder() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: Partial<Order>) => orderApi.create(data).then(r => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['orders'] }),
  });
}

export function useProducts(params?: ListParams, options?: QueryOptions<PaginatedResponse<Product>>) {
  return useQuery({
    queryKey: ['products', ...buildListKey(params)],
    queryFn: () => productApi.list(params).then(r => r.data as PaginatedResponse<Product>),
    ...options,
  });
}

export function useProductCategories(options?: QueryOptions<ProductCategory[]>) {
  return useQuery({
    queryKey: ['product-categories'],
    queryFn: () => productApi.getCategories().then(r => {
      const payload = r.data as ApiResponse<ProductCategory[]> | ProductCategory[];
      if (Array.isArray(payload)) return payload;
      return payload.data || [];
    }),
    ...options,
  });
}

export function useUpdateProductStatus() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, status }: { id: string; status: string }) =>
      productApi.updateStatus(id, status).then(r => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['products'] }),
  });
}

export function useOpportunities(params?: ListParams, options?: QueryOptions<PaginatedResponse<Opportunity>>) {
  return useQuery({
    queryKey: ['opportunities', ...buildListKey(params)],
    queryFn: () => opportunityApi.list(params).then(r => r.data as PaginatedResponse<Opportunity>),
    ...options,
  });
}

export function useAdvanceOpportunity() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: string) => opportunityApi.advance(id).then(r => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['opportunities'] }),
  });
}

export function useMarkOpportunityLost() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, lost_reason }: { id: string; lost_reason: string }) =>
      opportunityApi.markLost(id, { lost_reason }).then(r => r.data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['opportunities'] }),
  });
}
