// TRACE: ALL_GOALS GOAL-AUTH-001 GOAL-CUST-001 GOAL-PROD-001 GOAL-QUOT-001 GOAL-SALE-001 GOAL-RISK-001 GOAL-FIN-001 GOAL-REPT-001 GOAL-MOBILE-001
// SUBPLAN: WS11_INTEGRATION_FINAL
import { test, expect, type APIRequestContext } from '@playwright/test';

const apiBase = process.env.E2E_API_BASE || 'http://127.0.0.1:8000';
const apiOrigin = new URL(apiBase).origin;

test.use({ baseURL: apiOrigin });

async function login(request: APIRequestContext, phone: string) {
  const send = await request.post('/api/v1/auth/login/sms/send', {
    data: { phone },
  });
  expect(send.ok()).toBeTruthy();

  const verify = await request.post('/api/v1/auth/login/sms/verify', {
    data: { phone, code: '123456' },
  });
  expect(verify.ok()).toBeTruthy();
  const payload = await verify.json();
  return payload.access_token as string;
}

test('crm workflow api', async ({ request }) => {
  const token = await login(request, '13900139000');
  const headers = { Authorization: `Bearer ${token}` };
  const suffix = Date.now();

  const customerResp = await request.post('/api/v1/customers', {
    headers,
    data: {
      name: `Acme E2E Co ${suffix}`,
      contact_name: 'Alice',
      phone: '13800000000',
      email: 'alice@example.com',
      industry: 'software',
      region: 'CN',
      address: 'Shanghai',
      source: 'e2e',
    },
  });
  expect(customerResp.ok()).toBeTruthy();
  const customerData = await customerResp.json();
  const customerId = customerData.data.id as string;

  const productResp = await request.post('/api/v1/products', {
    headers,
    data: {
      name: `CRM Suite ${suffix}`,
      code: `CRM-E2E-${suffix}`,
      description: 'E2E test product',
      product_type: 'software',
      pricing_model: 'one_time',
      base_price: 1999.0,
      currency: 'CNY',
      status: 'active',
    },
  });
  expect(productResp.ok()).toBeTruthy();
  const productData = await productResp.json();
  const productId = productData.data.id as string;

  const quoteResp = await request.post('/api/v1/quotes', {
    headers,
    data: {
      customer_id: customerId,
      title: 'CRM Suite Quote',
      description: 'E2E quote',
      valid_days: 30,
      items: [
        {
          product_id: productId,
          item_type: 'product',
          name: 'CRM Suite',
          description: 'Annual license',
          quantity: 1,
          unit: 'set',
          unit_price: 1999.0,
          discount_percent: 0.0,
        },
      ],
    },
  });
  expect(quoteResp.ok()).toBeTruthy();
  const quoteData = await quoteResp.json();
  const quoteId = quoteData.data.id as string;

  const sendResp = await request.post(`/api/v1/quotes/${quoteId}/send`, { headers });
  expect(sendResp.ok()).toBeTruthy();

  const acceptResp = await request.post(`/api/v1/quotes/${quoteId}/accept`, {
    headers,
    data: { notes: 'E2E accept' },
  });
  expect(acceptResp.ok()).toBeTruthy();

  const orderResp = await request.post(`/api/v1/orders/from-quote/${quoteId}`, { headers });
  expect(orderResp.ok()).toBeTruthy();

  const opportunityResp = await request.post('/api/v1/opportunities', {
    headers,
    data: {
      customer_id: customerId,
      title: 'CRM Suite Opportunity',
      requirements: 'Need CRM rollout',
      expected_amount: 1999.0,
      probability: 60.0,
    },
  });
  expect(opportunityResp.ok()).toBeTruthy();
  const opportunityData = await opportunityResp.json();
  const opportunityId = opportunityData.data.id as string;

  for (let i = 0; i < 5; i += 1) {
    const advanceResp = await request.post(`/api/v1/opportunities/${opportunityId}/advance`, {
      headers,
    });
    expect(advanceResp.ok()).toBeTruthy();
  }

  const financeResp = await request.get('/api/v1/finance/receivables/aging', { headers });
  expect(financeResp.ok()).toBeTruthy();

  const dashboardResp = await request.get('/api/v1/analytics/dashboard', { headers });
  expect(dashboardResp.ok()).toBeTruthy();

  const leaderboardResp = await request.get('/api/v1/analytics/sales/leaderboard', { headers });
  expect(leaderboardResp.ok()).toBeTruthy();

  const abilityResp = await request.get('/api/v1/analytics/sales/ability', { headers });
  expect(abilityResp.ok()).toBeTruthy();
});
