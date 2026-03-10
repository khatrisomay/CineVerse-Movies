variable "project_name" {
  description = "Prefix used for AWS resource names."
  type        = string
  default     = "cineverse"
}

variable "aws_region" {
  description = "AWS region for all resources."
  type        = string
  default     = "eu-north-1"
}

variable "instance_type" {
  description = "EC2 instance type for app hosting."
  type        = string
  default     = "t3.small"
}

variable "key_name" {
  description = "Optional existing EC2 key pair name for SSH access."
  type        = string
  default     = "cineverse"
}

variable "allowed_cidr_blocks" {
  description = "CIDR blocks allowed to access app ports and SSH."
  type        = list(string)
  default     = ["0.0.0.0/0"]
}

variable "image_tag" {
  description = "Image tag to push to ECR and deploy on EC2."
  type        = string
  default     = "latest"
}

variable "backend_env_file_base64" {
  description = "Base64-encoded backend .env file content written on EC2 as /opt/cineverse/backend.env."
  type        = string
  default     = ""
  sensitive   = true
}
