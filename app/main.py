from fastapi import FastAPI
from app.routes import predict

app = FastAPI(title="MLOps Production API", description="High-performance model serving API")

app.include_router(predict.router)

@app.get("/health")
def health_check():
    return {"status": "healthy"}
