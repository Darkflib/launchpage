# Minimal, fast, non-root
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

# system deps for timezonefinder (pure-Python) and . (bundled), plus tzdata
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential tzdata \
    && rm -rf /var/lib/apt/lists/*

# Install uv (Universal Venv) and upgrade pip to latest
RUN pip install --upgrade pip uv==0.13.10

WORKDIR /app
# Install exactly the audited production dependency versions.
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-install-project

# Copy project after dependencies are installed to leverage Docker cache
COPY app ./app
COPY web ./web

EXPOSE 8000
USER 65532:65532
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
