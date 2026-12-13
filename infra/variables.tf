variable "app_port" {
  description = "Port exposed by the Nginx gateway"
  type        = number
  default     = 8080
}

variable "image_tag" {
  description = "Local Docker image tag"
  type        = string
  default     = "week4"
}

variable "postgres_db" {
  type    = string
  default = "quotesdb"
}

variable "postgres_user" {
  type    = string
  default = "quotesuser"
}

variable "postgres_password" {
  type      = string
  sensitive = true
  default   = "LocalDev_ChangeMe_2026"
}