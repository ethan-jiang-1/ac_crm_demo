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

export default api;
