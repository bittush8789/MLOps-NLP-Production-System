# Complete End-to-End Implementation & Setup Guide

This document covers the absolute end-to-end process from installing the required tools on your local machine to provisioning the AWS infrastructure and deploying the model to KServe.

## Phase 1: Tool Installations & Prerequisites
Before starting, ensure your local development environment has the necessary DevOps/MLOps tools installed:

1. **AWS CLI & Authentication**: 
   - Install: `curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" && unzip awscliv2.zip && sudo ./aws/install`
   - Setup: Run `aws configure` to link your AWS account.
2. **Terraform** (For Infrastructure):
   - Install: `sudo apt-get update && sudo apt-get install -y terraform`
3. **Kubectl & eksctl** (For Kubernetes):
   - Install `kubectl`: `curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl" && sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl`
   - Install `eksctl`: `curl --silent --location "https://github.com/weaveworks/eksctl/releases/latest/download/eksctl_$(uname -s)_amd64.tar.gz" | tar xz -C /tmp && sudo mv /tmp/eksctl /usr/local/bin`
4. **Helm** (For Monitoring Stacks):
   - Install: `curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash`

## Phase 2: Infrastructure Provisioning (Terraform)
We use Terraform to spin up the entire AWS backbone (EKS cluster, S3 Buckets, ECR repository).

```bash
cd terraform/
terraform init
terraform plan
terraform apply --auto-approve
# After completion, connect kubectl to your new EKS cluster:
aws eks update-kubeconfig --name mlops-cluster --region ap-south-1
```

## Phase 3: Data Versioning & Model Training
Next, we prepare our data using DVC and train our model using MLflow.

```bash
# 1. Setup local python environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Track data using DVC and push to the newly created S3 bucket
dvc init
dvc add data/raw.csv
dvc remote add -d s3-storage s3://mlops-data-bucket-prod/data
dvc push

# 3. Train the model (Metrics and artifacts will be logged locally via SQLite)
python -m src.train
```

## Phase 4: Containerization & AWS ECR Push
Package the FastAPI server and the trained model into a Docker container.

```bash
# 1. Build the Docker Image
docker build -t mlops-app:latest .

# 2. Authenticate Docker with AWS ECR
aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin <AWS_ACCOUNT_ID>.dkr.ecr.ap-south-1.amazonaws.com

# 3. Tag and Push the image
docker tag mlops-app:latest <AWS_ACCOUNT_ID>.dkr.ecr.ap-south-1.amazonaws.com/mlops-app:latest
docker push <AWS_ACCOUNT_ID>.dkr.ecr.ap-south-1.amazonaws.com/mlops-app:latest
```

## Phase 5: Kubernetes & KServe Model Deployment
With our cluster running and image hosted in ECR, we deploy the model for highly scalable inference.

```bash
# 1. Create the model namespace
kubectl create namespace churn-model

# 2. Deploy the Service Account for S3 access (IRSA)
kubectl apply -f kserve/serviceaccount.yaml

# 3. Deploy the KServe InferenceService
# This will spin up Knative pods that automatically scale based on traffic
kubectl apply -f kserve/inference.yaml

# Check the status of your deployed model API
kubectl get inferenceservices -n churn-model
```

## Phase 6: Monitoring & Observability Setup
Finally, install Prometheus and Grafana using Helm to monitor the API latency and predict drift.

```bash
# Install the kube-prometheus-stack
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace -f monitoring/prometheus-values.yaml

# Port-forward Grafana to your local machine to view dashboards
kubectl port-forward svc/monitoring-grafana 8080:80 -n monitoring
```
