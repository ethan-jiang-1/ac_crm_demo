# Backend Agent Notes

## Quick Commands
- Create venv and install deps: `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
- Run API (dev): `uvicorn app.main:app --reload --port 8000`
- Run tests (preferred): `backend/venv/bin/python -m pytest tests/ -v`

## Local Conventions
- Python: 4-space indentation; type hints encouraged.
- Database: async SQLAlchemy (`AsyncSession`) throughout services.
- API: do not duplicate `/api/v1` prefix in frontend endpoints.

## Testing
- pytest config: `backend/pytest.ini` includes coverage; use it unless instructed otherwise.
- If `python` is not on PATH, use `backend/venv/bin/python`.
