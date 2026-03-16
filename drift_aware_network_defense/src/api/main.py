from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import uvicorn
import os
import sys
from pathlib import Path

# Add project root to sys.path to allow imports from 'src'
root_path = Path(__file__).resolve().parents[2]
sys.path.append(str(root_path))

from src.api.routes import predict
from src.core.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(title="Network Security Analysis API")

# Include routes
app.include_router(predict.router, prefix="/api")

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
