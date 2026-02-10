import { lazy, Suspense } from 'react';
import type { ReactNode } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { Skeleton } from 'antd';
import Layout from './components/layout/Layout';
import ErrorBoundary from './components/ErrorBoundary';

const Home = lazy(() => import('./pages/dashboard/Home'));
const Progress = lazy(() => import('./pages/progress/Progress'));
const Login = lazy(() => import('./pages/auth/Login'));
const CustomerList = lazy(() => import('./pages/customers/CustomerList'));
const ProductList = lazy(() => import('./pages/products/ProductList'));
const QuoteList = lazy(() => import('./pages/quotes/QuoteList'));
const QuoteShare = lazy(() => import('./pages/quotes/QuoteShare'));
const OrderList = lazy(() => import('./pages/orders/OrderList'));
const AnalyticsDashboard = lazy(() => import('./pages/analytics/AnalyticsDashboard'));
const RiskDashboard = lazy(() => import('./pages/risk/RiskDashboard'));
const FinanceDashboard = lazy(() => import('./pages/finance/FinanceDashboard'));
const OpportunityBoard = lazy(() => import('./pages/Sales/OpportunityBoard'));
const FunnelView = lazy(() => import('./pages/Sales/FunnelView'));
const PredictionView = lazy(() => import('./pages/Sales/PredictionView'));
const FieldOps = lazy(() => import('./pages/mobile/FieldOps'));

const isLocalhost = () => {
  const host = window.location.hostname;
  return host === 'localhost' || host === '127.0.0.1';
};

const autoLoginDisabled = () => {
  const params = new URLSearchParams(window.location.search);
  return localStorage.getItem('disableAutoLogin') === 'true' || params.get('noAutoLogin') === '1';
};

const ensureDevLogin = () => {
  if (!isLocalhost() || autoLoginDisabled()) {
    return false;
  }

  const existingToken = localStorage.getItem('token');
  if (existingToken) {
    return true;
  }

  const token = `dev_token_admin_${Date.now()}`;
  localStorage.setItem('token', token);
  localStorage.setItem('refreshToken', `${token}_refresh`);
  localStorage.setItem('userInfo', JSON.stringify({
    id: 1,
    name: 'Dev Admin',
    phone: '13800000001',
    role: 'admin',
  }));
  localStorage.setItem('devMode', 'true');
  return true;
};

const PageSkeleton = () => (
  <div style={{ padding: 24 }}>
    <Skeleton active paragraph={{ rows: 12 }} />
  </div>
);

// Protected route component
function ProtectedRoute({ children }: { children: ReactNode }) {
  const token = localStorage.getItem('token');
  if (!token) {
    if (ensureDevLogin()) {
      return <>{children}</>;
    }
    return <Navigate to="/login" replace />;
  }
  return <>{children}</>;
}

function App() {
  return (
    <BrowserRouter>
      <ErrorBoundary>
        <Layout>
          <Suspense fallback={<PageSkeleton />}>
            <Routes>
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
            <Route path="/progress" element={<Progress />} />
            <Route path="/login" element={<Login />} />
            <Route path="/quotes/share/:token" element={<QuoteShare />} />
            <Route 
              path="/dashboard" 
              element={
                <ProtectedRoute>
                  <Home />
                </ProtectedRoute>
              } 
            />
            <Route 
              path="/customers" 
              element={
                <ProtectedRoute>
                  <CustomerList />
                </ProtectedRoute>
              } 
            />
            <Route 
              path="/products" 
              element={
                <ProtectedRoute>
                  <ProductList />
                </ProtectedRoute>
              } 
            />
            <Route 
              path="/quotes" 
              element={
                <ProtectedRoute>
                  <QuoteList />
                </ProtectedRoute>
              } 
            />
            <Route 
              path="/orders" 
              element={
                <ProtectedRoute>
                  <OrderList />
                </ProtectedRoute>
              } 
            />
            <Route
              path="/analytics"
              element={
                <ProtectedRoute>
                  <AnalyticsDashboard />
                </ProtectedRoute>
              }
            />
            <Route
              path="/mobile"
              element={
                <ProtectedRoute>
                  <FieldOps />
                </ProtectedRoute>
              }
            />
            <Route
              path="/risk"
              element={
                <ProtectedRoute>
                  <RiskDashboard />
                </ProtectedRoute>
              }
            />
            <Route
              path="/finance"
              element={
                <ProtectedRoute>
                  <FinanceDashboard />
                </ProtectedRoute>
              }
            />
            <Route
              path="/sales/opportunities"
              element={
                <ProtectedRoute>
                  <OpportunityBoard />
                </ProtectedRoute>
              }
            />
            <Route
              path="/sales/funnel"
              element={
                <ProtectedRoute>
                  <FunnelView />
                </ProtectedRoute>
              }
            />
            <Route
              path="/sales/predictions"
              element={
                <ProtectedRoute>
                  <PredictionView />
                </ProtectedRoute>
              }
            />
            </Routes>
          </Suspense>
        </Layout>
      </ErrorBoundary>
    </BrowserRouter>
  );
}

export default App;
