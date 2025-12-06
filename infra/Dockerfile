# Multi-stage Dockerfile for Mental Health Classification API
# TODO: Customize based on your model requirements (baseline vs BERT needs different base images)
# WHY: Multi-stage build reduces final image size and improves security
# SECURITY: Use non-root user, minimal base images, scan for vulnerabilities

# Stage 1: Base image with Python
FROM python:3.9-slim as base

# TODO: Set working directory
# WHY: Consistent directory structure in container
# HINT: WORKDIR /app

# TODO: Install system dependencies if needed
# WHY: Some Python packages require system libraries
# HINT: RUN apt-get update && apt-get install -y --no-install-recommends \
#     build-essential \
#     && rm -rf /var/lib/apt/lists/*
# SECURITY: Remove package lists to reduce image size and attack surface

# Stage 2: Dependencies installation
FROM base as dependencies

# TODO: Copy requirements file
# WHY: Install Python dependencies
# HINT: COPY requirements.txt .

# TODO: Create virtual environment and install dependencies
# WHY: Isolated Python environment
# HINT: RUN python -m venv /opt/venv && \
#     /opt/venv/bin/pip install --upgrade pip && \
#     /opt/venv/bin/pip install --no-cache-dir -r requirements.txt
# SECURITY: Use --no-cache-dir to reduce image size

# TODO: Install spaCy model if needed (for PII masking)
# WHY: NER model for name detection
# HINT: RUN /opt/venv/bin/python -m spacy download en_core_web_sm
# SECURITY: Validate spaCy model source

# Stage 3: Production image
FROM base as production

# TODO: Copy virtual environment from dependencies stage
# WHY: Use pre-installed dependencies
# HINT: COPY --from=dependencies /opt/venv /opt/venv

# TODO: Set environment variables
# WHY: Configure Python and PATH
# HINT: ENV PATH="/opt/venv/bin:$PATH" \
#     PYTHONUNBUFFERED=1 \
#     PYTHONDONTWRITEBYTECODE=1

# TODO: Create non-root user
# WHY: Security best practice - don't run as root
# HINT: RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
# SECURITY: Use non-root user to limit damage if compromised

# TODO: Copy application code
# WHY: Need application files in container
# HINT: COPY src/ /app/src/
# HINT: COPY configs/ /app/configs/
# SECURITY: Use .dockerignore to exclude sensitive files

# TODO: Set working directory ownership
# WHY: Non-root user needs write access
# HINT: RUN chown -R appuser:appuser /app

# TODO: Switch to non-root user
# WHY: Run application as non-root
# HINT: USER appuser
# SECURITY: Critical for production security

# TODO: Expose API port
# WHY: Allow connections to API server
# HINT: EXPOSE 8000
# SECURITY: Document which port is exposed

# TODO: Health check
# WHY: Container orchestration can check if service is healthy
# HINT: HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
#     CMD curl -f http://localhost:8000/health || exit 1
# SECURITY: Health check should not expose sensitive information

# TODO: Default command to run API server
# WHY: Start inference API when container starts
# HINT: CMD ["uvicorn", "src.inference.server:app", "--host", "0.0.0.0", "--port", "8000"]
# SECURITY: Use explicit command, not shell form for better signal handling

# Stage 4: Development image (optional)
FROM dependencies as development

# TODO: Install development dependencies
# WHY: Tools for development and debugging
# HINT: COPY requirements-dev.txt . && /opt/venv/bin/pip install -r requirements-dev.txt

# TODO: Copy application code
# HINT: COPY . /app

# TODO: Set development environment variables
# HINT: ENV FLASK_ENV=development

