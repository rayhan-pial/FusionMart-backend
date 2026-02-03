# FusionLiving - E-commerce Backend

A Django REST Framework-based e-commerce backend application built with modern Python tooling.

## 🚀 Features

- RESTful API built with Django REST Framework
- PostgreSQL database
- PDM for dependency management
- Docker support for easy deployment
- Environment-based configuration

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.12
- PostgreSQL
- PDM (Python Development Master)
- Docker (optional, for containerized deployment)

## 🛠️ Installation & Setup

### Method 1: Local Development Setup

#### 1. Clone the Repository

```bash
git clone https://github.com/rayhan-pial/FusionMart-backend.git
cd <repository-name>
cd Ecommerce
```

#### 2. Install PDM

If you don't have PDM installed:

```bash
pip install pdm
```

#### 3. Install Dependencies

```bash
pdm install
```

This will create a virtual environment and install all required packages.

#### 4. Set Up PostgreSQL Database

Create a PostgreSQL database for the project:

#### 5. Configure Environment Variables

Create a `.env` file in the `Ecommerce` directory:

```env
SECRET_KEY=
ALLOWED_HOSTS=
FRONTEND_URL=

PGDATABASE=
PGUSER=
PGPASSWORD=
PGHOST=
PGPORT=
```

**Important:** Change the `SECRET_KEY` and database credentials according to your setup.

#### 6. Run Migrations

```bash
pdm run python manage.py migrate
```

#### 7. Create Superuser (Optional)

```bash
pdm run python manage.py createsuperuser
```

#### 8. Run the Development Server

```bash
pdm run python manage.py runserver
```

The API will be available at `http://localhost:8000`

---

### Method 2: Docker Setup

Docker provides a containerized environment, making deployment consistent across different systems.

#### 1. Clone the Repository

```bash
git clone https://github.com/rayhan-pial/FusionMart-backend.git
cd <repository-name>
cd Ecommerce
```

#### 2. Configure Environment Variables for Docker

Update your `.env` file with Docker-compatible settings:

```env
SECRET_KEY=
ALLOWED_HOSTS=
FRONTEND_URL=

PGDATABASE=
PGUSER=
PGPASSWORD=
PGHOST="host.docker.internal"  # Important: Use this for Docker
PGPORT=
```

**Note:** `PGHOST="host.docker.internal"` allows the Docker container to connect to PostgreSQL running on your host machine.

**For Linux users:** If `host.docker.internal` doesn't work, use one of these alternatives:

- `PGHOST="172.17.0.1"` (Docker bridge network)
- Your machine's IP address (e.g., `PGHOST="192.168.1.100"`)

#### 3. Build the Docker Image

```bash
docker build -t fusionliving .
```

This will:

- Create a Docker image named `fusionliving`
- Install all dependencies using PDM
- Copy your project files into the image

#### 4. Run the Docker Container

**Basic run:**

```bash
docker run -p 8000:8000 fusionliving
```

**Run with auto-cleanup (recommended):**

```bash
docker run --rm -p 8000:8000 fusionliving
```

**Run in detached mode (background):**

```bash
docker run -d --name fusionliving_app -p 8000:8000 fusionliving
```

**For Linux users (if needed):**

```bash
docker run --rm -p 8000:8000 --add-host=host.docker.internal:host-gateway fusionliving
```

The API will be available at `http://localhost:8000`
