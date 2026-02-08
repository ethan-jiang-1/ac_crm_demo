import { defineConfig } from '@playwright/test';

const baseURL = process.env.E2E_API_BASE || 'http://127.0.0.1:8000';

export default defineConfig({
  testDir: './e2e/tests',
  testMatch: '**/*.e2e.ts',
  timeout: 60000,
  retries: 0,
  reporter: [['list']],
  use: {
    baseURL,
    extraHTTPHeaders: {
      'Content-Type': 'application/json',
    },
  },
  webServer: {
    command: '../backend/venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000',
    cwd: '../backend',
    url: 'http://127.0.0.1:8000/health',
    reuseExistingServer: true,
    timeout: 120000,
    env: {
      ENV: 'dev',
      SKIP_AUTH: 'true',
    },
  },
});
