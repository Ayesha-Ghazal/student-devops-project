terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_image" "app" {
  name = var.image_name
  build {
    context = "${path.module}/.."
  }
}

resource "docker_volume" "data" {
  name = "${var.container_name}-data"
}

resource "docker_container" "app" {
  name  = var.container_name
  image = docker_image.app.image_id
  ports {
    internal = 5000
    external = var.external_port
  }
  volumes {
    volume_name    = docker_volume.data.name
    container_path = "/data"
  }
}
