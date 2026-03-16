from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
import pandas as pd
import io
from src.api.services.prediction_service import PredictionService
from src.core.logger import get_logger

logger = get_logger(__name__)
router = APIRouter()
prediction_service = PredictionService()

class URLRequest(BaseModel):
    url: str

@router.post("/predict")
async def predict_csv(file: UploadFile = File(...)):
    try:
        logger.info(f"Received batch prediction request for file: {file.filename}")
        content = await file.read()
        df = pd.read_csv(io.BytesIO(content))
        
        predictions = prediction_service.predict(df)
        return {"predictions": predictions}
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/predict_url")
async def predict_url(request: URLRequest):
    try:
        logger.info(f"Received single URL prediction request: {request.url}")
        predictions = prediction_service.predict_url(request.url)
        return {"predictions": predictions}
    except Exception as e:
        logger.error(f"URL prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
