# Makefile for Common Development Tasks
# TODO: Customize targets based on your workflow
# WHY: Standardized commands for common tasks
# SECURITY: Validate all commands are safe, never execute untrusted code

.PHONY: help setup install test lint format clean train serve docker-build docker-up docker-down

# Default target
help:
	@echo "Available targets:"
	@echo "  make setup          - Set up development environment"
	@echo "  make install        - Install dependencies"
	@echo "  make test           - Run test suite"
	@echo "  make lint           - Run linters"
	@echo "  make format         - Format code"
	@echo "  make clean          - Clean temporary files"
	@echo "  make train          - Train model"
	@echo "  make serve          - Start API server"
	@echo "  make docker-build   - Build Docker image"
	@echo "  make docker-up      - Start services with Docker Compose"
	@echo "  make docker-down    - Stop Docker Compose services"

# TODO: Set up development environment
# WHY: One-command environment setup
# SECURITY: Validate Python version and permissions
setup:
	python --version
	# TODO: Create virtual environment
	# python -m venv venv
	# TODO: Activate virtual environment (note: requires manual activation)
	# source venv/bin/activate  # On Windows: venv\Scripts\activate
	# TODO: Upgrade pip
	# pip install --upgrade pip
	@echo "Virtual environment setup complete. Activate with: source venv/bin/activate"

# TODO: Install dependencies
# WHY: Install required packages
# SECURITY: Pin dependency versions, use trusted sources
install:
	pip install -r requirements.txt
	# TODO: Install development dependencies if separate file exists
	# pip install -r requirements-dev.txt
	# TODO: Install spaCy model for PII masking
	python -m spacy download en_core_web_sm
	@echo "Dependencies installed"

# TODO: Run tests
# WHY: Verify code works correctly
# SECURITY: Tests should use only synthetic data
test:
	pytest tests/ -v
	# TODO: Run with coverage
	# pytest tests/ --cov=src --cov-report=html
	@echo "Tests completed"

# TODO: Run linters
# WHY: Check code quality
# SECURITY: Linters help catch security issues
lint:
	flake8 src/ tests/ webapp/ --max-line-length=100
	# TODO: Run security linter
	# bandit -r src/
	@echo "Linting completed"

# TODO: Format code
# WHY: Consistent code style
# SECURITY: Code formatting doesn't change functionality
format:
	black src/ tests/ webapp/
	isort src/ tests/ webapp/
	@echo "Code formatted"

# TODO: Clean temporary files
# WHY: Remove generated files
# SECURITY: Be careful not to delete important files
clean:
	find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -r {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -r {} + 2>/dev/null || true
	rm -rf htmlcov/ .coverage coverage.xml 2>/dev/null || true
	@echo "Cleaned temporary files"

# TODO: Train model (example command)
# WHY: Train model with configuration
# SECURITY: Validate config paths, never use production data in development
train:
	python src/train.py --config configs/training.yaml
	# TODO: Add model type option
	# python src/train.py --config configs/training.yaml --model baseline
	@echo "Training completed"

# TODO: Start API server
# WHY: Run inference API locally
# SECURITY: Use development configuration, not production
serve:
	uvicorn src.inference.server:app --host 0.0.0.0 --port 8000 --reload
	# TODO: Add reload for development (remove in production)
	@echo "API server started at http://localhost:8000"

# TODO: Start Streamlit webapp
# WHY: Run web interface locally
# SECURITY: Use development API URL
webapp:
	streamlit run webapp/streamlit_app.py
	@echo "Webapp started at http://localhost:8501"

# TODO: Build Docker image
# WHY: Create containerized application
# SECURITY: Scan image for vulnerabilities after building
docker-build:
	docker build -f infra/Dockerfile -t mental-health-classifier:latest .
	@echo "Docker image built"

# TODO: Start services with Docker Compose
# WHY: Run all services together
# SECURITY: Use development configuration
docker-up:
	docker-compose -f infra/docker-compose.yml up -d
	@echo "Services started"

# TODO: Stop Docker Compose services
# WHY: Clean shutdown of services
# SECURITY: Graceful shutdown preserves data
docker-down:
	docker-compose -f infra/docker-compose.yml down
	@echo "Services stopped"

# TODO: View Docker logs
# WHY: Debug containerized services
# SECURITY: Don't log sensitive information
docker-logs:
	docker-compose -f infra/docker-compose.yml logs -f

# TODO: Run tests in Docker
# WHY: Test in containerized environment
# SECURITY: Use test configuration
docker-test:
	docker-compose -f infra/docker-compose.yml run --rm api pytest tests/
	@echo "Docker tests completed"

