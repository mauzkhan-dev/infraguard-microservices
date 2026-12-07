# InfraGuard – Microservices with Docker

A beginner-friendly microservices project built using Python Flask and Docker.

## Project Overview

This project contains two independent services:

- **Quotes API:** Returns random quotes in JSON format.
- **Web Service:** Fetches quotes from the API and displays them on a webpage.

## Architecture

```text
       Browser
          |
          v
     Web Service
      Port 8080
          |
          | HTTP Request
          | QUOTES_URL
          v
      Quotes API
      Port 5000
```

Both containers communicate through a custom Docker bridge network named `infraguard`.

## Technologies Used

- Python & Flask
- Docker
- Docker Networking
- Git & GitHub

## Docker Images

- `quotes-api:1.0`
- `web:1.0`

## Run the Project

Create the Docker network:

```bash
docker network create infraguard
```

Run Quotes API:

```bash
docker run -d --name quotes-api \
  --network infraguard quotes-api:1.0
```

Run Web Service:

```bash
docker run -d --name web \
  --network infraguard \
  -p 8080:8080 \
  -e QUOTES_URL=http://quotes-api:5000/quote \
  web:1.0
```

Open in your browser:

```text
http://localhost:8080
```

## Author

Built as part of the SkillMe DevOps Internship – Week 1.


## Week 2 - Docker Compose Setup

### Project Overview

Infraguard is a Docker Compose-based microservices project consisting of three services:

- **Web:** Flask application that displays random quotes and provides a quote submission form.
- **Quotes API:** Flask REST API that retrieves and stores quotes.
- **Database:** PostgreSQL database for persistent quote storage.

### Technologies Used

- Docker
- Docker Compose
- Python
- Flask
- PostgreSQL
- HTML and CSS

### Environment Setup

Create a `.env` file in the project root using `.env.example` as a reference.

Add your database credentials:

- POSTGRES_DB
- POSTGRES_USER
- POSTGRES_PASSWORD

### Run the Project

Start all services:

```bash
docker compose up --build -d
```

Check service status:

```bash
docker compose ps
```

Open the web application:

http://localhost:8080

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /quote | Retrieve a random quote |
| POST | /quote | Add a new quote |
| GET | /health | Check API health |

### Database Persistence

PostgreSQL uses a named Docker volume called `postgres_data` to preserve quotes when containers are stopped and recreated.

Stop services:

```bash
docker compose down
```

Restart services:

```bash
docker compose up --build -d
```

The database data remains available because the named volume is preserved.

