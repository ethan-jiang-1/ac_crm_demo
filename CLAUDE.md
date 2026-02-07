# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

B2B CRM system for software integrators with distributed sales team management. Features customer management, product catalog, quoting, order management, finance tracking, risk management, analytics, and AI-powered sales assistance.

## Commands

### Database
```bash
docker-compose up -d    # Start PostgreSQL and Redis
docker-compose down     # Stop database services
```

### Development
```bash
./start_all.sh          # Start both servers (requires login)
./start_all.sh --dev    # Start both servers (skip auth, dev mode)
./start_dev.sh          # Start both with auto port selection

# Or manually:
cd backend && source venv/bin/activate && uvicorn app.main:app --reload --port 8000
cd frontend && npm run dev
```

### Install Dependencies
```bash
cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
cd frontend && npm install
```

### Testing
```bash
# Backend (pytest)
make test-backend                              # Run all backend tests
cd backend && source venv/bin/activate && python -m pytest tests/test_customer.py -v  # Single file
cd backend && source venv/bin/activate && python -m pytest tests/test_customer.py::test_create_customer -v  # Single test
cd backend && source venv/bin/activate && python -m pytest -m unit  # Run by marker (unit/integration/e2e/slow)

# Frontend (vitest)
make test-frontend                             # Run all frontend tests
cd frontend && npm run test:watch              # Watch mode
cd frontend && npx vitest run src/test/App.test.tsx  # Single file
```

### Linting & Type Checking
```bash
cd frontend && npm run lint                    # ESLint
cd frontend && npm run type-check              # TypeScript check
```

## Architecture

### Backend (FastAPI + SQLAlchemy)
```
backend/app/
├── api/v1/        # FastAPI routers (customer, product, quoting, order, finance, risk, analytics)
├── services/      # Business logic layer
├── models/        # SQLAlchemy ORM models
├── core/          # Config, database, security, logging
├── auth/          # SMS-based authentication
└── middleware/    # Request/response logging
```

### Frontend (React + TypeScript)
```
frontend/src/
├── pages/         # Page components (Login, Dashboard, Customers, Products, Quotes, Orders, Analytics)
├── components/    # Reusable components (Layout, DiagnosticPanel)
├── services/      # API client (axios) and diagnostics
└── utils/         # Utility functions
```

### Data Flow
Frontend (React) → HTTP/REST → Backend API (FastAPI) → SQLAlchemy ORM → PostgreSQL + Redis cache

### API Base URL
`/api/v1` - All endpoints prefixed with this path. API docs at http://localhost:8000/docs

## Key Patterns

### Traceability
All code files include `TRACE` comments linking to requirements. Git commits reference SubPlan IDs.

### Authentication
SMS-based login with JWT tokens (HS256). Role-based access control (RBAC).

### Testing Strategy
70/20/10 test pyramid (unit/integration/E2E). Markers: `@pytest.mark.unit`, `@pytest.mark.integration`, `@pytest.mark.e2e`, `@pytest.mark.slow`

### Environment
Configuration via `.env` file. Key variables: `DATABASE_URL`, `REDIS_URL`, `JWT_SECRET`, `ENV` (dev/prod).

## Known Issues

Async testing infrastructure has issues with asyncpg connection pools and TestClient. See `TECH_DEBT_TESTING.md` for details.
