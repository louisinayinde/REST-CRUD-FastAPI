# Makefile for FastAPI CRUD project

.PHONY: help install dev test lint format clean docker-build docker-up docker-down init-db

# Default target
help:
	@echo "Available commands:"
	@echo "  install     - Install dependencies"
	@echo "  dev         - Run development server"
	@echo "  test        - Run tests"
	@echo "  lint        - Run linters"
	@echo "  format      - Format code"
	@echo "  clean       - Clean cache files"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-up   - Start Docker containers"
	@echo "  docker-down - Stop Docker containers"
	@echo "  init-db     - Initialize database"
	@echo "  migration   - Create new migration"
	@echo "  migrate     - Apply migrations"

# Development
install:
	pip install -r requirements.txt

dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Testing
test:
	pytest tests/ -v

test-coverage:
	pytest tests/ --cov=app --cov-report=html --cov-report=term

# Code quality
lint:
	flake8 app/ tests/
	mypy app/

format:
	black app/ tests/
	isort app/ tests/

# Database
init-db:
	python scripts/init_db.py

migration:
	alembic revision --autogenerate -m "$(msg)"

migrate:
	alembic upgrade head

migrate-down:
	alembic downgrade -1

# Docker
docker-build:
	docker build -t fastapi-crud .

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

# Monitoring (requires prometheus profile)
docker-monitoring:
	docker-compose --profile monitoring up -d

# Cleanup
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	rm -rf dist/
	rm -rf build/
