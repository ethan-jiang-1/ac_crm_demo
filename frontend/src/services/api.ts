import axios from 'axios';
import { diagnostic } from './diagnostic';
import type {
  ApiResponse,
  CollectionDashboard,
  CollectionTask,
  Customer,
  ListParams,
  Opportunity,
  Order,
  PaginatedResponse,
  PaymentPlanComparison,
  Product,
  ProductCategory,
  Quote,
  ReceivableAgingResponse,
  RiskAlert,
  RiskAlertDashboard,
  RiskDetectionResult,
  RiskHealthScore,
  RiskHealthSummary,
} from '../types/models';

const getApiBase = () =>
  localStorage.getItem('apiBaseOverride')
  || import.meta.env.VITE_API_BASE
  || '/api/v1';

// Track request timing
const requestTimings: Record<string, number> = {};

// Axios instance
const api = axios.create({
  baseURL: getApiBase(),
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor - add token and enhanced logging
api.interceptors.request.use((config) => {
  config.baseURL = getApiBase();
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  
  // Generate request ID and track timing
  const requestId = `req-${Date.now()}-${Math.random().toString(36).substr(2, 5)}`;
  config.headers['X-Request-ID'] = requestId;
  requestTimings[requestId] = performance.now();
  
  // Log request with full details
  diagnostic.log('API', `→ ${config.method?.toUpperCase()} ${config.url}`, 'debug', {
    requestId,
    request: {
      method: config.method || 'GET',
      url: config.url || '',
      params: config.params,
      body: config.data,
      headers: {
        'Content-Type': String(config.headers['Content-Type'] || 'application/json'),
        'Accept': String(config.headers['Accept'] || '*/*'),
        'X-Request-ID': requestId
      }
    }
  });
  
  return config;
});

// Response interceptor - enhanced logging with request/response pairing
api.interceptors.response.use(
  (response) => {
    const requestId = response.config.headers?.['X-Request-ID'] as string;
    const startTime = requestId ? requestTimings[requestId] : 0;
    const latency = startTime ? Math.round(performance.now() - startTime) : 0;
    
    // Clean up timing
    if (requestId) delete requestTimings[requestId];
    
    // Log successful response with full details
    diagnostic.logResponse(
      requestId || 'unknown',
      response.status,
      response.statusText,
      response.data,
      latency
    );
    
    return response;
  },
  (error) => {
    const requestId = error.config?.headers?.['X-Request-ID'] as string;
    const startTime = requestId ? requestTimings[requestId] : 0;
    const latency = startTime ? Math.round(performance.now() - startTime) : 0;
    
    // Clean up timing
    if (requestId) delete requestTimings[requestId];
    
    // Enhanced error logging
    const errorDetails = {
      requestId,
      latency,
      config: {
        method: error.config?.method,
        url: error.config?.url,
        params: error.config?.params,
        data: error.config?.data
      },
      response: error.response ? {
        status: error.response.status,
        statusText: error.response.statusText,
        data: error.response.data,
        headers: error.response.headers
      } : null,
      error: {
        name: error.name,
        message: error.message,
        code: error.code
      }
    };
    
    diagnostic.logError(requestId || 'unknown', {
      ...errorDetails.error,
      details: errorDetails
    });
    
    return Promise.reject(error);
  }
);

// Auth API
export const authApi = {
  sendSMS: (phone: string) => api.post('/auth/login/sms/send', { phone }),
  verifySMS: (phone: string, code: string) => api.post('/auth/login/sms/verify', { phone, code }),
  refreshToken: (refreshToken: string) => api.post('/auth/refresh', { refresh_token: refreshToken }),
  getMe: () => api.get('/me'),
};

// Customer API
export const customerApi = {
  list: (params?: ListParams) => api.get<PaginatedResponse<Customer>>('/customers', { params }),
  create: (data: Partial<Customer>) => api.post<ApiResponse<Customer>>('/customers', data),
  get: (id: string) => api.get<ApiResponse<Customer>>(`/customers/${id}`),
  update: (id: string, data: Partial<Customer>) => api.put<ApiResponse<Customer>>(`/customers/${id}`, data),
  delete: (id: string) => api.delete(`/customers/${id}`),
  addFollowUp: (id: string, data: any) => api.post(`/customers/${id}/follow-ups`, data),
  getFollowUps: (id: string) => api.get(`/customers/${id}/follow-ups`),
};

// Product API
export const productApi = {
  list: (params?: ListParams) => api.get<PaginatedResponse<Product>>('/products', { params }),
  create: (data: Partial<Product>) => api.post<ApiResponse<Product>>('/products', data),
  get: (id: string) => api.get<ApiResponse<Product>>(`/products/${id}`),
  update: (id: string, data: Partial<Product>) => api.put<ApiResponse<Product>>(`/products/${id}`, data),
  updateStatus: (id: string, status: string) => api.patch<ApiResponse<Product>>(`/products/${id}/status?status=${status}`),
  delete: (id: string) => api.delete(`/products/${id}`),
  getCategories: () => api.get<ApiResponse<ProductCategory[]>>('/products/categories/list'),
  getCategoryTree: () => api.get<ApiResponse<ProductCategory[]>>('/products/categories/tree'),
};

// Quote API
export const quoteApi = {
  // GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001 | US-QUOT-001,US-QUOT-002 | SC-QUOT-001
  list: (params?: ListParams) => api.get<PaginatedResponse<Quote>>('/quotes', { params }),
  create: (data: Partial<Quote>) => api.post<ApiResponse<Quote>>('/quotes', data),
  get: (id: string) => api.get<ApiResponse<Quote>>(`/quotes/${id}`),
  update: (id: string, data: Partial<Quote>) => api.put<ApiResponse<Quote>>(`/quotes/${id}`, data),
  delete: (id: string) => api.delete(`/quotes/${id}`),
  submit: (id: string) => api.post(`/quotes/${id}/submit`),
  approve: (id: string, data?: any) => api.post(`/quotes/${id}/approve`, data),
  reject: (id: string, data?: any) => api.post(`/quotes/${id}/reject`, data),
  send: (id: string) => api.post(`/quotes/${id}/send`),
  accept: (id: string, data?: any) => api.post(`/quotes/${id}/accept`, data),
  decline: (id: string, data?: any) => api.post(`/quotes/${id}/decline`, data),
  downloadPdf: (id: string) => api.get(`/quotes/${id}/pdf`, { responseType: 'blob' }),
  generateShare: (id: string) => api.post(`/quotes/${id}/share`),
  getVersions: (id: string) => api.get<ApiResponse<Quote[]>>(`/quotes/${id}/versions`),
  createVersion: (id: string) => api.post<ApiResponse<Quote>>(`/quotes/${id}/versions`),
  getShared: (token: string) => api.get<ApiResponse<Quote>>(`/quotes/share/${token}`),
  downloadSharedPdf: (token: string) => api.get(`/quotes/share/${token}/pdf`, { responseType: 'blob' }),
  getTemplates: () => api.get('/quotes/templates/list'),
  createFromTemplate: (templateId: string, data: any) => 
    api.post(`/quotes/templates/${templateId}/create`, data),
};

// Order API
export const orderApi = {
  list: (params?: ListParams) => api.get<PaginatedResponse<Order>>('/orders', { params }),
  create: (data: Partial<Order>) => api.post<ApiResponse<Order>>('/orders', data),
  get: (id: string) => api.get<ApiResponse<Order>>(`/orders/${id}`),
  update: (id: string, data: Partial<Order>) => api.put<ApiResponse<Order>>(`/orders/${id}`, data),
  delete: (id: string) => api.delete(`/orders/${id}`),
  confirm: (id: string) => api.post(`/orders/${id}/confirm`),
  approve: (id: string) => api.post(`/orders/${id}/approve`),
  process: (id: string) => api.post(`/orders/${id}/process`),
  ship: (id: string, data?: any) => api.post(`/orders/${id}/ship`, data),
  deliver: (id: string) => api.post(`/orders/${id}/deliver`),
  complete: (id: string) => api.post(`/orders/${id}/complete`),
  cancel: (id: string, reason?: string) => api.post(`/orders/${id}/cancel`, { reason }),
  addPayment: (id: string, data: any) => api.post(`/orders/${id}/payments`, data),
  recordPayment: (paymentId: string, data?: any) => api.post(`/orders/payments/${paymentId}/record`, data),
  createFromQuote: (quoteId: string, data?: any) => api.post(`/orders/from-quote/${quoteId}`, data),
};

// Opportunity API
export const opportunityApi = {
  list: (params?: ListParams) => api.get<PaginatedResponse<Opportunity>>('/opportunities', { params }),
  create: (data: Partial<Opportunity>) => api.post<ApiResponse<Opportunity>>('/opportunities', data),
  get: (id: string) => api.get<ApiResponse<Opportunity>>(`/opportunities/${id}`),
  update: (id: string, data: Partial<Opportunity>) => api.put<ApiResponse<Opportunity>>(`/opportunities/${id}`, data),
  delete: (id: string) => api.delete(`/opportunities/${id}`),
  advance: (id: string) => api.post(`/opportunities/${id}/advance`),
  markLost: (id: string, data: any) => api.post(`/opportunities/${id}/lost`, data),
};

// Funnel API
export const funnelApi = {
  overview: (params?: any) => api.get('/funnel/overview', { params }),
  predictions: () => api.get('/funnel/predictions'),
  reminders: () => api.get('/funnel/reminders'),
};

// Analytics API
export const analyticsApi = {
  getDashboard: () => api.get('/analytics/dashboard'),
  getSalesFunnel: (params?: any) => api.get('/analytics/sales/funnel', { params }),
  getSalesPipeline: () => api.get('/analytics/sales/pipeline'),
  getSalesPerformance: (params?: any) => api.get('/analytics/sales/performance', { params }),
  getSalesLeaderboard: (params?: any) => api.get('/analytics/sales/leaderboard', { params }),
  getSalesAbility: (params?: any) => api.get('/analytics/sales/ability', { params }),
  getCustomerDistribution: (params?: any) => api.get('/analytics/customers/distribution', { params }),
  getCustomerValue: (params?: any) => api.get('/analytics/customers/value', { params }),
  getCustomerAcquisition: (params?: any) => api.get('/analytics/customers/acquisition', { params }),
  getRFM: (params?: any) => api.get('/analytics/customers/rfm', { params }),
  getProductPerformance: (params?: any) => api.get('/analytics/products/performance', { params }),
  getProductTrends: (params?: any) => api.get('/analytics/products/trends', { params }),
  getInventoryStatus: () => api.get('/analytics/products/inventory'),
  getSalesReport: (format = 'json', params?: any) => api.get(`/analytics/reports/sales?format=${format}`, { params }),
  getCustomerReport: (format = 'json', params?: any) => api.get(`/analytics/reports/customers?format=${format}`, { params }),
  getProductReport: (format = 'json', params?: any) => api.get(`/analytics/reports/products?format=${format}`, { params }),
};

// Risk API
export const riskApi = {
  getHealthScore: (customerId: string) => api.get<RiskHealthScore>(`/risk/health-scores/${customerId}`),
  recalculate: (customerId: string) => api.post<RiskHealthScore>(`/risk/health-scores/${customerId}/recalculate`),
  getHealthSummary: () => api.get<RiskHealthSummary>('/risk/health-scores'),
  getAtRisk: (params?: ListParams) => api.get<RiskHealthScore[]>('/risk/health-scores/at-risk', { params }),
  getAlerts: (params?: ListParams) => api.get<RiskAlert[]>('/risk/alerts', { params }),
  getAlert: (id: string) => api.get<RiskAlert>(`/risk/alerts/${id}`),
  createAlert: (data: Partial<RiskAlert>) => api.post<RiskAlert>('/risk/alerts', data),
  acknowledgeAlert: (id: string) => api.post<RiskAlert>(`/risk/alerts/${id}/acknowledge`),
  resolveAlert: (id: string, data?: any) => api.post<RiskAlert>(`/risk/alerts/${id}/resolve`, data),
  runDetection: () => api.post<RiskDetectionResult>('/risk/alerts/run-detection'),
  getAlertDashboard: () => api.get<RiskAlertDashboard>('/risk/alerts/dashboard'),
};

// Finance API
export const financeApi = {
  getReceivablesAging: () => api.get<ReceivableAgingResponse>('/finance/receivables/aging'),
  getReceivablesByCustomer: (params?: any) => api.get('/finance/receivables/by-customer', { params }),
  getReceivablesBySales: (params?: any) => api.get('/finance/receivables/by-sales', { params }),
  getPlanVsActual: (params?: any) => api.get<PaymentPlanComparison>('/finance/receivables/plan-vs-actual', { params }),
  getForecast: (params?: any) => api.get('/finance/receivables/forecast', { params }),
  getCollectionTasks: (params?: any) => api.get<CollectionTask[]>('/finance/collection-tasks', { params }),
  createCollectionTask: (data: any) => api.post('/finance/collection-tasks', data),
  updateCollectionTask: (id: string, data: any) => api.patch(`/finance/collection-tasks/${id}`, data),
  processReminders: () => api.post('/finance/collection-tasks/process-reminders'),
  getCollectionDashboard: () => api.get<CollectionDashboard>('/finance/collection-tasks/dashboard'),
  getReminders: (params?: any) => api.get('/finance/reminders', { params }),
  markReminderRead: (id: string) => api.post(`/finance/reminders/${id}/read`),
};

export default api;
