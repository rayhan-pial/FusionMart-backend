FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PDM_CHECK_UPDATE=false

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install PDM
RUN pip install --no-cache-dir pdm

# Copy PDM files
COPY pyproject.toml pdm.lock* /app/

# Install dependencies using PDM
RUN pdm install --prod --no-lock --no-editable

# Copy project files
COPY . /app/

# Expose port 8000
EXPOSE 8000

# Set working directory (we're already in the right place since Dockerfile is with manage.py)
WORKDIR /app

# Run migrations and start server
CMD ["sh", "-c", "pdm run python manage.py migrate && pdm run python manage.py runserver 0.0.0.0:8000"]