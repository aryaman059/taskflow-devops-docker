# TaskFlow API

A containerised task management REST API built with Python, Flask and PostgreSQL. The application uses Docker Compose to run the API and database as separate services.

## Architecture

- **Flask:** Provides the REST API.
- **Gunicorn:** Serves the Flask application.
- **PostgreSQL:** Stores task records.
- **Docker:** Packages the application and its dependencies.
- **Docker Compose:** Orchestrates the API and database services.
- **Docker Volume:** Persists PostgreSQL data across container recreation.

## Technology Stack

- Python 3.14
- Flask 3.1
- Gunicorn
- PostgreSQL 17
- Psycopg 3
- Docker
- Docker Compose

## Project Structure

```text
taskflow-devops-docker/
├── app/
│   ├── app.py
│   └── database.py
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

## Prerequisites

- Docker Desktop with WSL2 integration, or Docker Engine.
- Docker Compose.
- Git.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/aryaman059/taskflow-devops-docker.git
cd taskflow-devops-docker
```

### 2. Create the environment file

Create a `.env` file in the project root:

```env
DB_HOST=db
DB_NAME=taskflow
DB_USER=taskflow_user
DB_PASSWORD=taskflow_password
DB_PORT=5432
```

Do not commit the `.env` file. It is excluded through `.gitignore`.

### 3. Build and start the services

```bash
docker compose up -d --build
```

### 4. Check container status

```bash
docker compose ps
```

The PostgreSQL service should report as healthy, and the web service should be running.

### 5. Access the API

Open:

```text
http://localhost:5000/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/<id>` | Retrieve a specific task |
| PUT | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

### Example API Requests

Create a task:

```bash
curl -X POST http://localhost:5000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Learn Docker","description":"Practise containerisation"}'
```

Retrieve all tasks:

```bash
curl http://localhost:5000/tasks
```

Update a task:

```bash
curl -X PUT http://localhost:5000/tasks/1 \
-H "Content-Type: application/json" \
-d '{"title":"Learn Docker Compose","description":"Complete the project","completed":true}'
```

Delete a task:

```bash
curl -X DELETE http://localhost:5000/tasks/1
```

## Database Persistence

PostgreSQL data is stored in a named Docker volume called `postgres_data`.

This allows database records to survive PostgreSQL container restarts and recreation.

To inspect the volume:

```bash
docker volume ls
```

**Important:** Removing containers does not automatically remove the named volume. However, `docker compose down -v` removes the Compose-managed volume and its stored database data.

## Useful Docker Commands

Check running services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs
```

View web service logs:

```bash
docker compose logs web
```

Restart services:

```bash
docker compose restart
```

Stop and remove containers and network:

```bash
docker compose down
```

Rebuild and start:

```bash
docker compose up -d --build
```

## Project Goals

This project demonstrates practical understanding of:

- Docker image creation using Dockerfiles.
- Containerising a Python application.
- Multi-container orchestration using Docker Compose.
- Service-to-service networking.
- Environment variable configuration.
- PostgreSQL integration.
- Health checks and service dependencies.
- Persistent database storage using Docker volumes.
- Application deployment using Gunicorn.

## Author

GitHub: [aryaman059](https://github.com/aryaman059)
