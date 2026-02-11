# Repository Guidelines

## Project Structure & Module Organization
- `backend/app/`: FastAPI service with `api/v1/`, `services/`, `models/`, `core/`, `auth/`, `middleware/`.
- `backend/tests/`: pytest suite (see `backend/pytest.ini`).
- `frontend/src/`: React app (`pages/`, `components/`, `services/`, `utils/`).
- `frontend/src/test/`: Vitest tests (e.g., `smoke.test.tsx`).
- `mobile/`: React Native placeholder.
- `spec/`, `_sys/`, `_exec_specs/`: ASF/ExecSpec docs and execution artifacts.
- `scripts/`, `logs/`: seed/diagnostic scripts and runtime logs.

## Build, Test, and Development Commands
- `./scripts/start_all.sh --dev`: start backend + frontend with `SKIP_AUTH=true` (auto ports).
- `./scripts/start_all.sh`: start both services with auth enabled.
- `./scripts/start_all_tmux.sh --dev`: start services in tmux (persistent background).
- `./scripts/stop_all_tmux.sh`: stop tmux-managed services.
- `./scripts/stop_all.sh`: stop processes using `.pids`.
- `cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
- `cd frontend && npm install`
- `cd backend && uvicorn app.main:app --reload --port 8000`
- `cd frontend && npm run dev`
- `cd backend && python -m pytest tests/ -v`
- If `python` is not on PATH, use `backend/venv/bin/python` (for example: `backend/venv/bin/python -m pytest backend/tests/test_quote_utils.py -q`).
- `cd frontend && npm run test`
- `cd frontend && npm run lint && npm run type-check`
- Seed data (rich scenario): `cd backend && source venv/bin/activate && python scripts/seed_enhanced.py`
- Seed data (basic, idempotent): `cd backend && source venv/bin/activate && python scripts/seed_data.py seed`

## Coding Style & Naming Conventions
- Python: 4-space indentation, type hints encouraged, async SQLAlchemy via `AsyncSession`.
- React/TS: 2-space indentation; components in `PascalCase`, pages grouped by feature under `frontend/src/pages/`.
- API base: frontend uses `/api/v1` via `frontend/src/services/api.ts`—do not duplicate the prefix in endpoints.
- Traceability: add `TRACE:` comments in core files and reference WS/GOAL IDs in commits when applicable.
- Linters/formatters: backend deps include `black`, `isort`, `flake8`, `mypy` (no repo config yet); frontend has ESLint deps but no config—align with existing code until config is added.

## Testing Guidelines
- Backend: pytest + pytest-asyncio; naming is `test_*.py`, `Test*` classes; use markers like `-m unit`.
- Frontend: Vitest; add tests in `frontend/src/test/*.test.tsx` or adjacent to components if needed.
- Coverage is expected for new logic; note that some modules currently carry tech-debt gaps.

## Commit & Pull Request Guidelines
- Commit style follows a loose Conventional Commits pattern: `feat|fix|docs|refactor|update` with optional scope, e.g. `feat(backend): WS04 QUOT ...`.
- Include WS/GOAL identifiers in the subject or body when work maps to ExecSpec slices.
- PRs should describe changes, list tests run, and include UI screenshots for frontend changes. Link to relevant spec/ExecSpec items when possible.

## Configuration & Logs
- Backend settings live in `backend/.env` (`DATABASE_URL`, `REDIS_URL`, `JWT_SECRET`, `SKIP_AUTH`).
- Frontend error reporting endpoint: `POST /api/v1/logs/frontend` (warn/error batches).
- Logs are written under `logs/` (`api.log`, `error.log`, `database.log`, `frontend.log`, `backend_console.log`, `frontend_console.log`).
