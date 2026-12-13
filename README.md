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

## Week 3 — Nginx Gateway & Handling Failures

### Overview
Added an Nginx reverse proxy as the single entry point for the InfraGuard microservices application.

### Architecture
- Nginx: Routes incoming traffic on port `8080`.
- Web: Flask frontend, accessible through Nginx.
- Quotes API: Flask REST API, accessible through `/api/`.
- PostgreSQL: Persistent database using a Docker named volume.

### Key Implementations
- Added a custom `nginx.conf` reverse proxy configuration.
- Removed direct host port mappings from Web and Quotes API.
- Published only Nginx on port `8080`.
- Added restart policies and healthchecks.
- Configured Web to handle API connection failures with a friendly message.
- Added JSON validation for empty quotes (HTTP 400).
- Added database error handling (HTTP 500).
- Verified successful quote creation (HTTP 201).
- Tested API failure, database failure, and service recovery.

### Run the Project

```bash
docker compose up --build -d
```

Open: `http://localhost:8080`

Check services:

```bash
docker compose ps
```

Stop the project:

```bash
docker compose down
```

### Technologies
Docker, Docker Compose, Nginx, Python, Flask, PostgreSQL, Git, and GitHub.

