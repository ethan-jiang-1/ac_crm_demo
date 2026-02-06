# CRM Project Makefile
# TRACE: STRUCT-001

.PHONY: help install backend frontend test test-backend test-frontend db-start db-stop clean

help:
	@echo "CRM Project Commands:"
	@echo "  make install       - Install all dependencies"
	@echo "  make backend       - Start backend server"
	@echo "  make frontend      - Start frontend dev server"
	@echo "  make test          - Run all tests"
	@echo "  make test-backend  - Run backend tests only"
	@echo "  make test-frontend - Run frontend tests only"
	@echo "  make db-start      - Start PostgreSQL and Redis"
	@echo "  make db-stop       - Stop PostgreSQL and Redis"
	@echo "  make clean         - Clean up temporary files"

install:
	@echo "Installing backend dependencies..."
	cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

backend:
	cd backend && source venv/bin/activate && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	cd frontend && npm run dev

test: test-backend test-frontend

test-backend:
	cd backend && source venv/bin/activate && python -m pytest tests/ -v

test-frontend:
	cd frontend && npm run test

db-start:
	docker-compose up -d
	@echo "Waiting for services to be ready..."
	@sleep 5
	@docker-compose ps

db-stop:
	docker-compose down

db-logs:
	docker-compose logs -f

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name ".coverage" -delete 2>/dev/null || true
