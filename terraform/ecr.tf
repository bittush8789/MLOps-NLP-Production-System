resource "aws_ecr_repository" "mlops_repo" {
  name                 = "mlops-app"
  image_tag_mutability = "MUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
}
