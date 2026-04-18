# Docker

## 1. What it is
Docker is a platform for developing, shipping, and running applications inside lightweight, portable containers.

## 2. Why used in project
It packages our FastAPI prediction script and all Python dependencies into an immutable image. This ensures the model runs identically in GitHub Actions and on the AWS EKS cluster.

## 3. Installation
```bash
sudo apt-get install docker-ce docker-ce-cli containerd.io
```

## 4. Commands
```bash
docker build -t mlops-app:v1 .
docker run -p 8000:8000 mlops-app:v1
docker ps
```

## 5. Configurations
```yaml
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "src.serve:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 6. Best Practices
- Use lightweight base images (slim or alpine) to reduce ECR storage costs and image pull times.
- Do not run containers as root.
- Optimize layer caching by copying `requirements.txt` before the rest of the code.

## 7. Troubleshooting
Container exits with Code 1: Run `docker logs <container_id>` to view the application traceback.

## 8. Real Project Example
We containerize the model pulled from MLflow inside a FastAPI application, creating a standard inference image that KServe scales dynamically.
