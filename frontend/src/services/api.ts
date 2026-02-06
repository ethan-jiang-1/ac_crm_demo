import axios from 'axios';

const API_BASE = '/api/v1';

// Axios instance
const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth API
export const authApi = {
  sendSMS: (phone: string) => api.post('/auth/login/sms/send', { phone }),
  verifySMS: (phone: string, code: string) => api.post('/auth/login/sms/verify', { phone, code }),
  refreshToken: (refreshToken: string) => api.post('/auth/refresh', { refresh_token: refreshToken }),
  getMe: () => api.get('/me'),
};

// Customer API
export const customerApi = {
  list: (params?: any) => api.get('/customers', { params }),
  create: (data: any) => api.post('/customers', data),
  get: (id: string) => api.get(`/customers/${id}`),
  update: (id: string, data: any) => api.put(`/customers/${id}`, data),
  delete: (id: string) => api.delete(`/customers/${id}`),
  addFollowUp: (id: string, data: any) => api.post(`/customers/${id}/follow-ups`, data),
  getFollowUps: (id: string) => api.get(`/customers/${id}/follow-ups`),
};

// Product API
export const productApi = {
  list: (params?: any) => api.get('/products', { params }),
  create: (data: any) => api.post('/products', data),
  get: (id: string) => api.get(`/products/${id}`),
  update: (id: string, data: any) => api.put(`/products/${id}`, data),
  updateStatus: (id: string, status: string) => api.patch(`/products/${id}/status?status=${status}`),
  delete: (id: string) => api.delete(`/products/${id}`),
  getCategories: () => api.get('/products/categories/list'),
  getCategoryTree: () => api.get('/products/categories/tree'),
};

// Quote API
export const quoteApi = {
  list: (params?: any) => api.get('/quotes', { params }),
  create: (data: any) => api.post('/quotes', data),
  get: (id: string) => api.get(`/quotes/${id}`),
  update: (id: string, data: any) => api.put(`/quotes/${id}`, data),
  delete: (id: string) => api.delete(`/quotes/${id}`),
  submit: (id: string) => api.post(`/quotes/${id}/submit`),
  approve: (id: string, data?: any) => api.post(`/quotes/${id}/approve`, data),
  reject: (id: string, data?: any) => api.post(`/quotes/${id}/reject`, data),
  send: (id: string) => api.post(`/quotes/${id}/send`),
  accept: (id: string, data?: any) => api.post(`/quotes/${id}/accept`, data),
  decline: (id: string, data?: any) => api.post(`/quotes/${id}/decline`, data),
  getTemplates: () => api.get('/quotes/templates/list'),
  createFromTemplate: (templateId: string, data: any) => 
    api.post(`/quotes/templates/${templateId}/create`, data),
};

// Order API
export const orderApi = {
  list: (params?: any) => api.get('/orders', { params }),
  create: (data: any) => api.post('/orders', data),
  get: (id: string) => api.get(`/orders/${id}`),
  update: (id: string, data: any) => api.put(`/orders/${id}`, data),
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

// Analytics API
export const analyticsApi = {
  getDashboard: () => api.get('/api/v1/analytics/dashboard'),
  getSalesFunnel: (params?: any) => api.get('/api/v1/analytics/sales/funnel', { params }),
  getSalesPipeline: () => api.get('/api/v1/analytics/sales/pipeline'),
  getSalesPerformance: (params?: any) => api.get('/api/v1/analytics/sales/performance', { params }),
  getCustomerDistribution: (params?: any) => api.get('/api/v1/analytics/customers/distribution', { params }),
  getCustomerValue: (params?: any) => api.get('/api/v1/analytics/customers/value', { params }),
  getCustomerAcquisition: (params?: any) => api.get('/api/v1/analytics/customers/acquisition', { params }),
  getRFM: (params?: any) => api.get('/api/v1/analytics/customers/rfm', { params }),
  getProductPerformance: (params?: any) => api.get('/api/v1/analytics/products/performance', { params }),
  getProductTrends: (params?: any) => api.get('/api/v1/analytics/products/trends', { params }),
  getInventoryStatus: () => api.get('/api/v1/analytics/products/inventory'),
  getSalesReport: (format = 'json', params?: any) => api.get(`/api/v1/analytics/reports/sales?format=${format}`, { params }),
  getCustomerReport: (format = 'json', params?: any) => api.get(`/api/v1/analytics/reports/customers?format=${format}`, { params }),
  getProductReport: (format = 'json', params?: any) => api.get(`/api/v1/analytics/reports/products?format=${format}`, { params }),
};

export default api;
