# MLflow

## 1. What it is
MLflow is an open-source platform to manage the ML lifecycle, including experimentation, reproducibility, deployment, and a central model registry.

## 2. Why used in project
It centralizes all our experiment metrics, parameters, and artifacts in one dashboard, making it easy to compare models and register the best one for deployment to EKS.

## 3. Installation
```bash
pip install mlflow boto3 psycopg2-binary
```

## 4. Commands
```bash
mlflow ui
mlflow server --backend-store-uri postgresql://user:pass@mydb:5432/mlflow --default-artifact-root s3://my-mlops-bucket/artifacts --host 0.0.0.0
```

## 5. Configurations
```yaml
export MLFLOW_TRACKING_URI=http://mlflow-server.mlops.svc.cluster.local:5000
export MLFLOW_EXPERIMENT_NAME=production-model
```

## 6. Best Practices
- Use an RDS PostgreSQL database backend and S3 artifact root for production.
- Autolog metrics using `mlflow.autolog()`.
- Use the Model Registry to manage staging/production state transitions.

## 7. Troubleshooting
Artifact upload fails: Ensure the training pod has IAM permissions to write to the S3 artifact bucket.

## 8. Real Project Example
Inside our Python training script, we use `mlflow.start_run()` to track hyperparameters. The final model is registered to the MLflow Registry, which GitHub Actions pulls during the Docker build.
