# AWS ECR (Elastic Container Registry)

## 1. What it is
Amazon Elastic Container Registry (ECR) is a fully managed container registry.

## 2. Why used in project
It securely stores our Docker images. Because EKS and ECR are both AWS services, integrating them is seamless and highly secure.

## 3. Installation
```bash
Managed via AWS.
```

## 4. Commands
```bash
aws ecr create-repository --repository-name mlops-app
aws ecr get-login-password | docker login --username AWS --password-stdin account.dkr.ecr.region.amazonaws.com
docker push account.dkr.ecr.region.amazonaws.com/mlops-app
```

## 5. Configurations
```yaml
resource "aws_ecr_repository" "mlops_repo" {
  name                 = "mlops-app"
  image_scanning_configuration {
    scan_on_push = true
  }
}
```

## 6. Best Practices
- Enable 'scan on push' to automatically detect vulnerabilities in your Docker images.
- Implement lifecycle policies to delete untagged or extremely old images to save costs.

## 7. Troubleshooting
Authentication fails: Ensure you run `aws ecr get-login-password` and your IAM user has `ecr:GetAuthorizationToken`.

## 8. Real Project Example
After GitHub Actions successfully builds and tests the FastAPI model container, it pushes the image to ECR. KServe then pulls this image onto the EKS cluster.
