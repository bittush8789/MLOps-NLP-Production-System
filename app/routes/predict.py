from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import joblib
import os

router = APIRouter()

class PredictRequest(BaseModel):
    features: list[float]

class PredictResponse(BaseModel):
    prediction: float

try:
    model_path = os.getenv("MODEL_PATH", "models/model.pkl")
    model = joblib.load(model_path)
except Exception:
    model = None

@router.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    if not model:
        raise HTTPException(status_code=500, detail="Model not loaded")
    try:
        pred = model.predict([request.features])[0]
        return PredictResponse(prediction=pred)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
