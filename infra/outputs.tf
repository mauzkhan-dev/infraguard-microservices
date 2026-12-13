output "application_url" {
  description = "InfraGuard application URL"
  value       = "http://localhost:${var.app_port}"
}

output "docker_network" {
  description = "Created Docker network"
  value       = docker_network.infraguard_network.name
}