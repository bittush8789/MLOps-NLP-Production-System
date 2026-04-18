# 🚀 Enterprise MLOps Production Platform

**Author:** Bittu Sharma

## 1. Project Overview
This project is an end-to-end, highly scalable MLOps platform built for production. It automates model training, continuous integration/delivery (CI/CD), and serverless model inference using AWS EKS, KServe, and MLflow.

## 2. Architecture Diagram
```mermaid
graph TD
    A[Data in S3] -->|DVC Pull| B(GitHub Actions CI)
    B -->|Train| C[MLflow]
    B -->|Build Image| D[(AWS ECR)]
    D -->|Deploy| E[AWS EKS + KServe]
    E -->|Predictions| F[Prometheus/Grafana]
    F -.->|Alert| B
```

## 3. Tools Used
- **Python / FastAPI**: Core APIs.
- **DVC**: S3 Data Versioning.
- **MLflow**: Experiment Tracking.
- **Docker & K8s**: Container Orchestration.
- **KServe**: Serverless inference and Canary rollouts.
- **AWS (EKS, ECR, S3, IAM)**: Cloud infrastructure.
- **Terraform**: Infrastructure as Code (IaC).
- **GitHub Actions / Jenkins**: Automated CI/CD.
- **Prometheus & Grafana**: System & Data drift observability.

## 4. Folder Structure
```text
repo/
 ┣ app/                 # FastAPI routes and main entrypoint
 ┣ src/                 # Training, evaluation, and retrain scripts
 ┣ data/                # Data storage
 ┣ deployment/          # Deployment configs
 ┣ k8s/                 # Kubernetes and KServe manifests
 ┣ helm/                # Helm chart for application
 ┣ monitoring/          # Prometheus, Grafana, and Loki configs
 ┣ terraform/           # IaC using Terraform
 ┣ docs/                # Individual tool documentation
 ┣ scripts/             # Utility bash scripts
 ┣ .github/workflows/   # CI/CD pipelines
 ┣ Dockerfile           # Production serving Dockerfile
 ┣ docker-compose.yml   # Local development stack
 ┣ requirements.txt     # Python dependencies
 ┗ README.md            # You are here
```

## 5. End-to-End Implementation Guide

For the complete, step-by-step installation and deployment guide (including Terraform, KServe, and monitoring), please see:
👉 **[implementations-projects.md](implementations-projects.md)**

## 6. Quick Start (Local Run)
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 7. Quick Start (Docker)
```bash
docker build -t mlops-app .
docker-compose up -d
```

## 6. CI/CD & Retraining Workflow
Once the manual setup is verified, the entire pipeline becomes fully automated via **GitHub Actions**:
1. Every code push to `main` triggers `.github/workflows/ci.yml`.
2. The CI pipeline runs `pytest`, pulls the latest S3 data via `dvc pull`, trains the model via `src.train`, and logs everything to MLflow.
3. The CD pipeline (`cd.yml`) automatically builds the new Docker image, pushes it to ECR, and updates the `InferenceService` on the EKS cluster.
4. Weekly, the `retrain.yml` action checks for data drift and triggers automated retraining.

## 12. Resume Explanation
- Architected a cloud-native MLOps platform on AWS EKS, deploying highly scalable machine learning prediction APIs using KServe.
- Engineered automated CI/CD pipelines via GitHub Actions and Jenkins, reducing deployment time by 85%.
- Implemented data lineage using DVC and AWS S3, ensuring 100% reproducibility.
- Designed comprehensive observability stacks using Prometheus and Grafana for automated drift detection.

## 13. Interview Answers
**Why KServe?** KServe abstracts K8s complexities and provides scale-to-zero, canary rollouts, and GPU serving natively.
**Why MLflow?** MLflow acts as a centralized model registry, ensuring we only deploy approved models.
**Why Terraform?** It provides reproducible, version-controlled AWS infrastructure creation.
