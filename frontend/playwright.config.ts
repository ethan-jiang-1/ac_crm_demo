import { defineConfig } from '@playwright/test';

const apiBase = process.env.E2E_API_BASE || 'http://127.0.0.1:8000';
const appBase = process.env.E2E_APP_BASE || 'http://127.0.0.1:3100';
const apiOrigin = new URL(apiBase).origin;
const appOrigin = new URL(appBase).origin;
const apiPort = new URL(apiOrigin).port || '8000';
const appPort = new URL(appOrigin).port || '3000';

export default defineConfig({
  testDir: './e2e/tests',
  testMatch: '**/*.e2e.ts',
  timeout: 60000,
  retries: 0,
  reporter: [['list']],
  use: {
    baseURL: appOrigin,
    extraHTTPHeaders: {
      'Content-Type': 'application/json',
    },
  },
  webServer: [
    {
      command: `../backend/venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port ${apiPort}`,
      cwd: '../backend',
      url: `${apiOrigin}/health`,
      reuseExistingServer: true,
      timeout: 120000,
      env: {
        ENV: 'dev',
        SKIP_AUTH: 'true',
      },
    },
    {
      command: `npm run dev -- --host 127.0.0.1 --port ${appPort} --strictPort`,
      cwd: '.',
      url: `${appOrigin}/`,
      reuseExistingServer: true,
      timeout: 120000,
      env: {
        BACKEND_PORT: apiPort,
        VITE_API_BASE: '/api/v1',
      },
    },
  ],
});
