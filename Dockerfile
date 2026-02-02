# Stage 1: Build dependencies
FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip setuptools wheel
RUN pip install "pdm>=2.22.4"

WORKDIR /app

COPY pyproject.toml pdm.lock /app/

ENV PDM_VENV_IN_PROJECT=1

RUN pdm install --prod --no-editable

# Stage 2: Runtime
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Only runtime deps (no build tools)
RUN apt-get update && apt-get install -y \
    libpq5 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# # Copy installed python packages from builder
# COPY --from=builder /root/.local /root/.local
# COPY --from=builder /usr/local /usr/local

# ENV PATH="/root/.local/bin:$PATH"

WORKDIR /app

# Copy project
COPY . /app/

COPY --from=builder /app/.venv /app/.venv

ENV PATH="/app/.venv/bin:$PATH"


EXPOSE 8000

# Run Django
# CMD ["pdm", "run", "python", "manage.py", "runserver", "0.0.0.0:8000"]
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]