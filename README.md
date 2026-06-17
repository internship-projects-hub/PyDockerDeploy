# PyDockerDeploy

PyDockerDeploy is a containerized FastAPI application designed for easy deployment and development using Docker and Docker Compose. It integrates PostgreSQL for persistent data storage and provides a production-ready backend setup.

## Features

* FastAPI backend
* Dockerized application
* Docker Compose orchestration
* PostgreSQL database integration
* Environment variable configuration
* Automatic service networking
* Health checks and container management
* Scalable deployment structure

## Tech Stack

* Python
* FastAPI
* Docker
* Docker Compose
* PostgreSQL
* SQLAlchemy
* Uvicorn

## Project Structure

```text
PyDockerDeploy/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── schemas.py
│   └── routes.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
│
└── README.md
```

## Architecture

```text
Client
   │
   ▼
FastAPI Container
   │
   ▼
PostgreSQL Container
```

## Docker Setup

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### docker-compose.yml

```yaml
version: '3.9'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - db
    environment:
      DATABASE_URL: postgresql://postgres:password@db:5432/appdb

  db:
    image: postgres:16
    environment:
      POSTGRES_DB: appdb
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
```

## Installation

Clone repository:

```bash
git clone https://github.com/your-username/pydockerdeploy.git
cd pydockerdeploy
```

Build containers:

```bash
docker-compose build
```

Start services:

```bash
docker-compose up -d
```

View running containers:

```bash
docker ps
```

Stop services:

```bash
docker-compose down
```

## API Documentation

After deployment:

```text
http://localhost:8000/docs
```

Interactive Swagger documentation will be available.

## Environment Variables

```env
DATABASE_URL=postgresql://postgres:password@db:5432/appdb
```

## Future Improvements

* CI/CD pipeline integration
* Nginx reverse proxy
* HTTPS support
* Redis caching
* Automated database migrations
* Kubernetes deployment
* Monitoring and logging

## Learning Outcomes

* FastAPI development
* Docker containerization
* Docker Compose orchestration
* PostgreSQL integration
* Environment configuration
* Backend deployment workflows

## License

MIT License.
