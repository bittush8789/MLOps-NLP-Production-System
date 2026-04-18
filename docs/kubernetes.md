# Kubernetes

## 1. What it is
Kubernetes (K8s) is an open-source container orchestration system.

## 2. Why used in project
It manages our deployed Docker containers across multiple EC2 nodes, providing self-healing, rolling updates, and internal networking.

## 3. Installation
```bash
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl
sudo mv kubectl /usr/local/bin/
```

## 4. Commands
```bash
kubectl get nodes
kubectl apply -f k8s/deployment.yaml
kubectl logs -l app=mlops
```

## 5. Configurations
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-api
spec:
  replicas: 3
  template:
    spec:
      containers:
      - name: ml-api
        image: mlops-app:latest
```

## 6. Best Practices
- Always define CPU and Memory `requests` and `limits`.
- Use Namespaces to logically separate environments (e.g., `staging` vs `production`).

## 7. Troubleshooting
CrashLoopBackOff: Usually an application error. Use `kubectl describe pod` to check events.

## 8. Real Project Example
While KServe abstracts some Kubernetes complexities, K8s is the underlying engine that schedules our prediction Pods and ensures high availability.
