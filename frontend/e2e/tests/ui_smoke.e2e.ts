import { test, expect, type APIRequestContext } from '@playwright/test';

const apiPrefix = '/api/v1';

const buildSuffix = () => `${Date.now()}${Math.floor(Math.random() * 1000)}`;
const buildPhone = (suffix: string) => `138${suffix.slice(-8).padStart(8, '0')}`;

const unwrap = async (resp: any) => {
  const json = await resp.json();
  return json.data ?? json;
};

const createCustomer = async (request: APIRequestContext, suffix: string) => {
  const name = `E2E 客户 ${suffix}`;
  const resp = await request.post(`${apiPrefix}/customers`, {
    data: {
      name,
      contact_name: 'E2E 联系人',
      phone: buildPhone(suffix),
      email: `e2e_${suffix}@example.com`,
      industry: 'software',
      region: 'CN',
      address: 'Shanghai',
      source: 'e2e',
    },
  });
  expect(resp.ok()).toBeTruthy();
  const data = await unwrap(resp);
  return { id: data.id as string, name };
};

const createProduct = async (request: APIRequestContext, suffix: string) => {
  const code = `E2E-PROD-${suffix}`;
  const resp = await request.post(`${apiPrefix}/products`, {
    data: {
      name: `E2E 产品 ${suffix}`,
      code,
      description: 'E2E product',
      product_type: 'software',
      pricing_model: 'one_time',
      base_price: 1999,
      currency: 'CNY',
      status: 'active',
    },
  });
  expect(resp.ok()).toBeTruthy();
  const data = await unwrap(resp);
  return { id: data.id as string, code };
};

const createQuote = async (
  request: APIRequestContext,
  customerId: string,
  productId: string,
  suffix: string
) => {
  const title = `E2E 报价 ${suffix}`;
  const resp = await request.post(`${apiPrefix}/quotes`, {
    data: {
      customer_id: customerId,
      title,
      description: 'E2E quote',
      valid_days: 30,
      items: [
        {
          product_id: productId,
          item_type: 'product',
          name: 'E2E License',
          description: 'Annual license',
          quantity: 1,
          unit: 'set',
          unit_price: 1999,
          discount_percent: 0,
        },
      ],
    },
  });
  expect(resp.ok()).toBeTruthy();
  const data = await unwrap(resp);
  return { id: data.id as string, title };
};

const createOrder = async (request: APIRequestContext, customerId: string, suffix: string) => {
  const title = `E2E 订单 ${suffix}`;
  const resp = await request.post(`${apiPrefix}/orders`, {
    data: {
      customer_id: customerId,
      title,
      description: 'E2E order',
      items: [
        {
          name: 'E2E Service',
          description: 'Service package',
          quantity: 1,
          unit: 'set',
          unit_price: 1200,
          discount_percent: 0,
        },
      ],
    },
  });
  expect(resp.ok()).toBeTruthy();
  const data = await unwrap(resp);
  return { id: data.id as string, title };
};

const createCollectionTask = async (request: APIRequestContext, orderId: string) => {
  const resp = await request.post(`${apiPrefix}/finance/collection-tasks`, {
    data: {
      order_id: orderId,
      assigned_to: 'sales-001',
      priority: 'high',
      notes: 'E2E collection',
    },
  });
  expect(resp.ok()).toBeTruthy();
  return unwrap(resp);
};

const createRiskAlert = async (request: APIRequestContext, customerId: string, suffix: string) => {
  const title = `E2E 风险预警 ${suffix}`;
  const resp = await request.post(`${apiPrefix}/risk/alerts`, {
    data: {
      customer_id: customerId,
      alert_type: 'payment_overdue',
      alert_level: 'high',
      signal_type: 'overdue_payment',
      title,
      description: 'E2E risk signal',
      assigned_to: 'sales-001',
    },
  });
  expect(resp.ok()).toBeTruthy();
  await unwrap(resp);
  return title;
};

test.beforeEach(async ({ page }) => {
  await page.addInitScript(() => {
    localStorage.setItem('token', 'e2e-token');
    localStorage.setItem('refreshToken', 'e2e-token-refresh');
    localStorage.setItem(
      'userInfo',
      JSON.stringify({
        id: 1,
        name: 'E2E Admin',
        phone: '13800000001',
        role: 'admin',
      })
    );
  });
});

test('customers list renders and detail drawer opens', async ({ page, request }) => {
  const suffix = buildSuffix();
  const customer = await createCustomer(request, suffix);

  await page.goto('/customers');
  await expect(page.getByRole('heading', { name: '客户管理' })).toBeVisible();

  const row = page.locator('tr').filter({ hasText: customer.name }).first();
  await expect(row).toBeVisible();
  await row.getByRole('button', { name: '查看详情' }).click();

  await expect(page.locator('.ant-drawer-title')).toContainText(customer.name);
});

test('quotes list renders and detail drawer opens', async ({ page, request }) => {
  const suffix = buildSuffix();
  const customer = await createCustomer(request, suffix);
  const product = await createProduct(request, suffix);
  const quote = await createQuote(request, customer.id, product.id, suffix);

  await page.goto('/quotes');
  await expect(page.getByRole('heading', { name: /报价管理/ })).toBeVisible();

  const row = page.locator('tr').filter({ hasText: quote.title }).first();
  await expect(row).toBeVisible();
  await row.getByRole('button', { name: '查看' }).click();

  await expect(page.locator('.ant-drawer-title')).toContainText(quote.title);
});

test('orders list renders and detail drawer opens', async ({ page, request }) => {
  const suffix = buildSuffix();
  const customer = await createCustomer(request, suffix);
  const order = await createOrder(request, customer.id, suffix);

  await page.goto('/orders');
  await expect(page.getByRole('heading', { name: /订单管理/ })).toBeVisible();

  const row = page.locator('tr').filter({ hasText: order.title }).first();
  await expect(row).toBeVisible();
  await row.getByRole('button', { name: '查看' }).click();

  await expect(page.locator('.ant-drawer-title')).toContainText(order.title);
});

test('finance dashboard renders totals', async ({ page, request }) => {
  const suffix = buildSuffix();
  const customer = await createCustomer(request, suffix);
  const order = await createOrder(request, customer.id, suffix);
  await createCollectionTask(request, order.id);

  await page.goto('/finance');
  await expect(page.getByRole('heading', { name: '财务应收' })).toBeVisible();
  await expect(page.getByText('应收总额')).toBeVisible();
  await expect(page.getByText('催收任务', { exact: true }).first()).toBeVisible();
});

test('risk dashboard shows alerts', async ({ page, request }) => {
  const suffix = buildSuffix();
  const customer = await createCustomer(request, suffix);
  const alertTitle = await createRiskAlert(request, customer.id, suffix);

  await page.goto('/risk');
  await expect(page.getByRole('heading', { name: '风险预警' })).toBeVisible();
  await expect(page.getByText(alertTitle)).toBeVisible();
});
