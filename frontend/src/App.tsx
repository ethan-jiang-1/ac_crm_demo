import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/layout/Layout';
import Home from './pages/dashboard/Home';
import Progress from './pages/progress/Progress';
import Login from './pages/auth/Login';
import CustomerList from './pages/customers/CustomerList';
import ProductList from './pages/products/ProductList';
import QuoteList from './pages/quotes/QuoteList';
import QuoteShare from './pages/quotes/QuoteShare';
import OrderList from './pages/orders/OrderList';
import AnalyticsDashboard from './pages/analytics/AnalyticsDashboard';
import RiskDashboard from './pages/risk/RiskDashboard';
import FinanceDashboard from './pages/finance/FinanceDashboard';
import OpportunityBoard from './pages/Sales/OpportunityBoard';
import FunnelView from './pages/Sales/FunnelView';
import PredictionView from './pages/Sales/PredictionView';
import FieldOps from './pages/mobile/FieldOps';

// Protected route component
function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const token = localStorage.getItem('token');
  if (!token) {
    return <Navigate to="/login" replace />;
  }
  return <>{children}</>;
}

function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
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
      </Layout>
    </BrowserRouter>
  );
}

export default App;
