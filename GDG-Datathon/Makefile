.PHONY: help install dev test lint format clean docker-build docker-up docker-down

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install dependencies
	pip install -r requirements.txt

dev: ## Install development dependencies
	pip install -r requirements.txt
	pip install -e .

test: ## Run tests
	pytest -v

test-cov: ## Run tests with coverage
	pytest --cov=app --cov-report=html tests/

lint: ## Run linting
	flake8 app/ tests/
	mypy app/

format: ## Format code
	black app/ tests/
	isort app/ tests/

clean: ## Clean up cache files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/

docker-build: ## Build Docker image
	docker-compose build

docker-up: ## Start Docker services
	docker-compose up -d

docker-down: ## Stop Docker services
	docker-compose down

docker-logs: ## View Docker logs
	docker-compose logs -f

docker-shell: ## Open shell in API container
	docker-compose exec api bash

setup-env: ## Copy environment template
	cp .env.example .env
	@echo "Please edit .env file with your configuration"

verify-setup: ## Verify project setup
	pytest tests/test_setup_verification.py -v

run-dev: ## Run development server
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

db-init: ## Initialize database with PostGIS
	docker-compose exec postgres psql -U agri_nexa -d agri_nexa_db -f /docker-entrypoint-initdb.d/init-db.sql

db-shell: ## Open database shell
	docker-compose exec postgres psql -U agri_nexa -d agri_nexa_db

redis-shell: ## Open Redis shell
	docker-compose exec redis redis-cli