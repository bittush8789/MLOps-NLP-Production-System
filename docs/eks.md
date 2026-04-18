# AWS EKS (Elastic Kubernetes Service)

## 1. What it is
Amazon Elastic Kubernetes Service (EKS) is a managed Kubernetes service.

## 2. Why used in project
Running Kubernetes yourself is highly complex. EKS manages the K8s control plane (master nodes) automatically across multiple availability zones for high resilience.

## 3. Installation
```bash
brew tap weaveworks/tap
brew install weaveworks/tap/eksctl
```

## 4. Commands
```bash
eksctl create cluster -f cluster.yaml
aws eks update-kubeconfig --region ap-south-1 --name my-mlops-cluster
```

## 5. Configurations
```yaml
apiVersion: eksctl.io/v1alpha5
kind: ClusterConfig
metadata:
  name: my-mlops-cluster
  region: ap-south-1
managedNodeGroups:
  - name: standard-workers
    instanceType: m5.large
    desiredCapacity: 3
```

## 6. Best Practices
- Use Managed Node Groups to automate EC2 instance updates and provisioning.
- Use IRSA (IAM Roles for Service Accounts) to grant Pods access to AWS resources securely.

## 7. Troubleshooting
Cannot connect to cluster: Ensure your IAM user is mapped in the `aws-auth` ConfigMap.

## 8. Real Project Example
Our entire production environment runs on an EKS cluster. KServe, Prometheus, and our model APIs are all deployed onto EKS Managed Node Groups.
