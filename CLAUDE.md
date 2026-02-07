# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

B2B CRM system for software integrators (面向软件集成商). Monolithic FastAPI backend + React frontend. Spec uses ASF (Agentic Spec Forge) framework, spec is 100% complete but implementation is ~60%.

## Commands

```bash
# Database
docker-compose up -d              # Start PostgreSQL 16 + Redis 7
docker-compose down               # Stop

# Install
cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
cd frontend && npm install

# Run (recommended)
./start_all.sh --dev              # Both servers, skip auth (dev mode)
./start_all.sh                    # Both servers, requires login
./start_dev.sh                    # Both servers, auto port selection

# Run (manual)
cd backend && source venv/bin/activate && uvicorn app.main:app --reload --port 8000
cd frontend && npm run dev

# Test
cd backend && source venv/bin/activate && python -m pytest tests/ -v
cd backend && source venv/bin/activate && python -m pytest tests/test_customer.py -v          # single file
cd backend && source venv/bin/activate && python -m pytest tests/test_customer.py::TestX -v   # single test
cd backend && source venv/bin/activate && python -m pytest -m unit                            # by marker
cd frontend && npm run test                   # all
cd frontend && npx vitest run src/test/X.tsx  # single file

# Lint
cd frontend && npm run lint && npm run type-check

# Seed data
cd backend && source venv/bin/activate && python scripts/seed_enhanced.py   # most complete seed
cd backend && source venv/bin/activate && python scripts/seed_complete.py   # idempotent seed
```

## Architecture

```
Frontend (React 18 + TS + Ant Design + Vite)
  ↓ HTTP/REST (axios, baseURL=/api/v1)
Backend (FastAPI + Pydantic 2.x)
  ↓ SQLAlchemy 2.0 async (asyncpg)
PostgreSQL 16 + Redis 7 (docker-compose)
```

Backend layering: `api/v1/ routers` → `services/` → `models/` (SQLAlchemy ORM) → `core/` (config, db, security)

## Critical Known Bugs

1. **Frontend analytics API double prefix** - `api.ts` 中 `analyticsApi` 的路径已包含 `/api/v1/` 前缀，但 axios baseURL 也是 `/api/v1`，导致所有 analytics 请求 404
2. **Backend import errors** - `customer_service.py` 用了 `timezone` 但未 import；`reports.py` 用了 `select()` 但未 import
3. **Finance/Risk routes User model mismatch** - `finance.py` 和 `risk.py` import 的 `User` 是 Pydantic model，调用了不存在的 `has_permission()` 和 `is_admin`
4. **Status mapping inconsistency** - Backend customer status 用 `lead`，Frontend 期望 `potential`

## Spec vs Implementation Gaps

- **Opportunity/商机 model** - spec 定义了但完全未实现，sales pipeline 缺失
- **Alembic migrations** - `alembic/versions/` 为空，schema 靠 `create_all()` 创建
- **Frontend tests** - 仅 2 个 smoke test，几乎无覆盖
- **缺失的前端页面** - 无 finance/collections、risk alerts、sales pipeline 页面
- **非功能按钮** - ProductList 新建/上下架、QuoteList/OrderList 查看/新建 均无实际功能
- **Zustand** - 已安装但未使用，无全局状态管理
- **ESLint config** - 有依赖但无配置文件

## Key Patterns

- **Traceability**: 代码文件包含 `TRACE` 注释链接到需求，git commit 引用 SubPlan ID
- **Auth**: SMS 验证码登录 → JWT (HS256)，RBAC 权限控制。`SKIP_AUTH=true` 可跳过认证
- **Test markers**: `@pytest.mark.unit`, `@pytest.mark.integration`, `@pytest.mark.e2e`, `@pytest.mark.slow`
- **Env config**: `backend/.env` 配置 `DATABASE_URL`, `REDIS_URL`, `JWT_SECRET`, `ENV`

## Subdirectory CLAUDE.md

- `backend/CLAUDE.md` - 后端详细指南（模型关系、服务层、API 路由、已知 bug）
- `frontend/CLAUDE.md` - 前端详细指南（页面状态、API 调用、组件、已知 bug）
