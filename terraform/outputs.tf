output "ecr_repository_urls" {
  value = {
    backend  = aws_ecr_repository.repo["backend"].repository_url
    frontend = aws_ecr_repository.repo["frontend"].repository_url
    admin    = aws_ecr_repository.repo["admin"].repository_url
  }
}

output "ec2_public_ip" {
  value = aws_instance.app.public_ip
}

output "ec2_public_dns" {
  value = aws_instance.app.public_dns
}
