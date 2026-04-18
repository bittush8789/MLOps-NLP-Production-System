output "cluster_endpoint" {
  value = aws_eks_cluster.mlops.endpoint
}
output "ecr_repository_url" {
  value = aws_ecr_repository.mlops_repo.repository_url
}
