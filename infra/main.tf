terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {
  host = "npipe:////.//pipe//docker_engine"
}

# Docker network
resource "docker_network" "infraguard_network" {
  name = "infraguard-network"
}

# PostgreSQL image
resource "docker_image" "postgres" {
  name         = "postgres:16-alpine"
  keep_locally = true
}

# Quotes API image
resource "docker_image" "quotes_api" {
  name = "infraguard-quotes-api:${var.image_tag}"

  build {
    context = "${path.module}/../quotes-api"
    tag     = ["infraguard-quotes-api:${var.image_tag}"]
  }
}

# Web image
resource "docker_image" "web" {
  name = "infraguard-web:${var.image_tag}"

  build {
    context = "${path.module}/../web"
    tag     = ["infraguard-web:${var.image_tag}"]
  }
}

# Nginx image
resource "docker_image" "nginx" {
  name         = "nginx:alpine"
  keep_locally = true
}

# PostgreSQL container
resource "docker_container" "db" {
  name  = "infraguard-db"
  image = docker_image.postgres.image_id

  env = [
    "POSTGRES_DB=${var.postgres_db}",
    "POSTGRES_USER=${var.postgres_user}",
    "POSTGRES_PASSWORD=${var.postgres_password}"
  ]

  networks_advanced {
    name = docker_network.infraguard_network.name
  }

  volumes {
    volume_name    = docker_volume.postgres_data.name
    container_path = "/var/lib/postgresql/data"
  }

  restart = "unless-stopped"
}

# Persistent PostgreSQL volume
resource "docker_volume" "postgres_data" {
  name = "infraguard-postgres-data"
}

# Quotes API container
resource "docker_container" "quotes_api" {
  name  = "infraguard-quotes-api"
  image = docker_image.quotes_api.image_id

  env = [
    "DB_HOST=infraguard-db",
    "DB_PORT=5432",
    "DB_NAME=${var.postgres_db}",
    "DB_USER=${var.postgres_user}",
    "DB_PASSWORD=${var.postgres_password}"
  ]

  networks_advanced {
    name = docker_network.infraguard_network.name
  }

  depends_on = [docker_container.db]
  restart    = "unless-stopped"
}

# Web container
resource "docker_container" "web" {
  name  = "infraguard-web"
  image = docker_image.web.image_id

  env = [
    "QUOTES_URL=http://infraguard-nginx/api/quote"
  ]

  networks_advanced {
    name = docker_network.infraguard_network.name
  }

  depends_on = [docker_container.quotes_api]
  restart    = "unless-stopped"
}

# Nginx gateway container
resource "docker_container" "nginx" {
  name  = "infraguard-nginx"
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = var.app_port
  }

  networks_advanced {
    name = docker_network.infraguard_network.name
  }

  volumes {
    host_path      = abspath("${path.module}/../nginx/nginx.conf")
    container_path = "/etc/nginx/nginx.conf"
    read_only      = true
  }

  depends_on = [
    docker_container.web,
    docker_container.quotes_api
  ]

  restart = "unless-stopped"
}