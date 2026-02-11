# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

面向软件集成商的 B2B CRM 系统，支持全国分布式销售团队管理。单体 FastAPI 后端 + React 前端。规范文档使用 ASF (Agentic Spec Forge) 框架。后端功能完整，前端已完成现代化改造（TanStack Query + 类型系统 + 通用组件）并接入错误上报链路。

## Commands

```bash
# 数据库：本地安装的 PostgreSQL 16 + Redis 7（不用 Docker）
# 确认服务在跑：pg_isready && redis-cli ping

# 安装依赖
cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
cd frontend && npm install

# 启动服务 (自动选择空闲端口，写入 .pids 文件，日志在 logs/ 目录)
# 后端端口范围 8000-8100，前端端口范围 3000-3100，启动后终端显示实际端口
./scripts/start_all.sh --dev      # 前后端一起启动，跳过认证 (SKIP_AUTH=true)
./scripts/start_all.sh            # 前后端一起启动，需要登录
./scripts/start_dev.sh            # 等同于 ./scripts/start_all.sh --dev

# 停止服务 (读 .pids 精确停止，兜底扫描端口范围)
./scripts/stop_all.sh

# 日志
# logs/backend_console.log   — 后端 uvicorn 输出
# logs/frontend_console.log  — 前端 vite 输出
# logs/api.log               — API 请求日志
# logs/error.log             — 错误日志

# 手动启动
cd backend && source venv/bin/activate && uvicorn app.main:app --reload --port 8000
cd frontend && npm run dev        # 默认端口 3000，strictPort=false 会自动递增

# 测试
cd backend && source venv/bin/activate && python -m pytest tests/ -v
cd backend && source venv/bin/activate && python -m pytest tests/test_customer.py -v          # 单个文件
cd backend && source venv/bin/activate && python -m pytest tests/test_customer.py::TestX -v   # 单个测试
cd backend && source venv/bin/activate && python -m pytest -m unit                            # 按 marker
cd frontend && npm run test                   # 全部
cd frontend && npx vitest run src/test/X.tsx  # 单个文件

# Lint
cd frontend && npm run lint && npm run type-check

# 初始化数据
cd backend && source venv/bin/activate && python scripts/seed_enhanced.py   # 最全的种子数据
cd backend && source venv/bin/activate && python scripts/seed_complete.py   # 幂等种子数据（可重复执行）
```

## Architecture

```
Frontend (React 18 + TypeScript 5.3 + Ant Design 5.12 + Vite 5 + TanStack Query 5)
  ↓ HTTP/REST (axios, baseURL=/api/v1, vite proxy /api → backend)
Backend (FastAPI + Pydantic 2.x + Python 3.11+)
  ↓ SQLAlchemy 2.0 async (asyncpg driver)
PostgreSQL 16 + Redis 7 (本地安装)
```

后端分层: `api/v1/ routers` → `services/` (class, 接收 AsyncSession) → `models/` (SQLAlchemy ORM) → `core/` (config, database, security)

前端分层: `pages/` → `hooks/useQueries.ts` (TanStack Query) → `services/api.ts` (typed axios) → `types/` (models + constants)

路由前缀: 各 router 自带 `/api/v1/xxx` 前缀，`main.py` 中 `include_router` 不再加前缀。

## Current Status

后端功能完整。前端已完成现代化改造与错误上报链路（ErrorBoundary + global handlers + sendBeacon 上报到 `/api/v1/logs/frontend`）。

## Key Patterns

- **Traceability**: 代码文件包含 `TRACE` 注释链接到需求，git commit 引用 SubPlan ID
- **Auth**: SMS 验证码登录 → JWT (HS256)，RBAC 权限控制。`SKIP_AUTH=true` 环境变量可跳过认证（仅 dev）
- **Auth user**: `get_current_user` 返回 `dict`（含 `sub`, `role`, `permissions`, `phone`, `team_id`），不是 ORM model
- **Frontend data fetching**: 全部通过 `src/hooks/useQueries.ts` 的自定义 hooks（基于 TanStack Query），不要直接在页面里写 useState + useEffect + api 调用
- **Frontend types**: 所有领域模型在 `src/types/models.ts`，状态/颜色映射在 `src/types/constants.ts`，API 返回类型在 `api.ts` 的泛型参数里。新增字段时前后端类型要同步
- **X-Request-ID**: 前端 axios interceptor 生成 `req-{timestamp}-{random}`，通过请求头传递，后端 middleware 记录到 api.log，可跨前后端关联同一请求
- **Frontend error reporting**: 前端 warn/error 批量上报到 `/api/v1/logs/frontend`，写入 `logs/frontend.log`，error 级别同时进入 `logs/error.log`
- **Test markers**: `@pytest.mark.unit`, `@pytest.mark.integration`, `@pytest.mark.e2e`, `@pytest.mark.slow`
- **Env config**: `backend/.env` 配置 `DATABASE_URL`, `REDIS_URL`, `JWT_SECRET`, `ENV`, `SKIP_AUTH`

## Subdirectory CLAUDE.md

- `backend/CLAUDE.md` — 后端详细指南（模块结构、模型关系、服务层 pattern、已知问题）
- `frontend/CLAUDE.md` — 前端详细指南（模块结构、组件体系、hooks、类型系统、已知问题）
