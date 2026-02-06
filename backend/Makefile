# Backend Makefile

.PHONY: test migrate revision shell

test:
	python -m pytest tests/ -v --cov=app --cov-report=term-missing

migrate:
	alembic upgrade head

revision:
	alembic revision --autogenerate -m "$(msg)"

shell:
	ipython
