# KServe

## 1. What it is
KServe is a highly scalable, standard model inference platform on Kubernetes.

## 2. Why used in project
It abstracts the complexity of scaling ML models. It provides out-of-the-box features like scale-to-zero, canary rollouts, traffic splitting, and GPU scheduling that native K8s lacks.

## 3. Installation
```bash
kubectl apply -f https://github.com/kserve/kserve/releases/download/v0.8.0/kserve.yaml
```

## 4. Commands
```bash
kubectl apply -f kserve/inference-service.yaml
kubectl get inferenceservices
kubectl describe inferenceservice my-model
```

## 5. Configurations
```yaml
apiVersion: serving.kserve.io/v1beta1
kind: InferenceService
metadata:
  name: mlops-model
spec:
  predictor:
    containers:
    - image: 123456789012.dkr.ecr.region.amazonaws.com/mlops-app:latest
      ports:
      - containerPort: 8000
```

## 6. Best Practices
- Take advantage of Knative's scale-to-zero to save EC2 costs on low-traffic models.
- Perform canary deployments by adjusting traffic percentage routing in the InferenceService spec.

## 7. Troubleshooting
Model won't scale up: Check Knative Autoscaler logs and ensure your cluster has enough compute resources.

## 8. Real Project Example
Instead of a standard Kubernetes Deployment, we deploy our FastAPI container inside a KServe `InferenceService`, gaining automatic request-based scaling and zero-downtime rollouts.
