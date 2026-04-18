# AWS IAM (Identity and Access Management)

## 1. What it is
AWS Identity and Access Management (IAM) provides fine-grained access control across all of AWS.

## 2. Why used in project
Security is paramount. We use IAM to ensure GitHub Actions can only push to ECR, and our EKS Pods can only read from specific S3 buckets.

## 3. Installation
```bash
Managed via AWS.
```

## 4. Commands
```bash
aws iam create-role --role-name mlops-eks-role --assume-role-policy-document file://trust.json
aws iam attach-role-policy --role-name mlops-eks-role --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess
```

## 5. Configurations
```yaml
{
  "Version": "2012-10-17",
  "Statement": [{
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::my-mlops-bucket/*"
  }]
}
```

## 6. Best Practices
- Principle of Least Privilege: Only grant exact permissions needed.
- Use IRSA (IAM Roles for Service Accounts) in EKS so individual Pods get permissions, rather than granting permissions to the entire EC2 node.

## 7. Troubleshooting
Service cannot access AWS resource: Check AWS CloudTrail logs to see exactly which IAM permission was denied.

## 8. Real Project Example
Our MLflow Tracking server running on EKS needs to save artifacts. We use IAM (IRSA) to grant the MLflow Kubernetes Service Account write access to our S3 bucket.
