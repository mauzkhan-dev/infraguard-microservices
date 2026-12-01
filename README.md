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
