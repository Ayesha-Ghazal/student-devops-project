variable "image_name" {
  type    = string
  default = "student-app-tf:latest"
}

variable "container_name" {
  type    = string
  default = "student-app-tf"
}

variable "external_port" {
  type    = number
  default = 5001
}
