# AWS (Amazon Web Services)

## 1. What it is
Amazon Web Services (AWS) is a comprehensive cloud platform.

## 2. Why used in project
AWS provides the fundamental infrastructure for our entire MLOps platform, including compute (EKS/EC2), storage (S3), container registries (ECR), and security (IAM).

## 3. Installation
```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

## 4. Commands
```bash
aws configure
aws sts get-caller-identity
```

## 5. Configurations
```yaml
[default]
region = ap-south-1
output = json
```

## 6. Best Practices
- Use Infrastructure as Code (Terraform) to provision AWS resources reproducibly.
- Utilize Cost Explorer and billing alerts to monitor EKS and EC2 costs.

## 7. Troubleshooting
CLI commands hang or timeout: Check outbound network access and ensure the region is correctly specified.

## 8. Real Project Example
We use AWS as the backbone for the project: S3 stores DVC data, ECR stores Docker images, and EKS runs our KServe ML endpoints.
