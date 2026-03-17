import mlflow
from src.core.config import settings
from src.core.logger import get_logger
from src.core.exceptions import BaseAppException

logger = get_logger(__name__)

class ModelLoader:
    def __init__(self):
        self.tracking_uri = settings.get("mlflow.tracking_uri")
        self.model_name = settings.get("mlflow.registered_model_name")
        mlflow.set_tracking_uri(self.tracking_uri)

    def load_latest_model(self, stage: str = "Staging"):
        try:
            from pathlib import Path
            root_path = Path(__file__).resolve().parents[3] # src/api/services/model_loader.py
            production_model_path = root_path / "models" / "latest_model"
            
            if production_model_path.exists():
                logger.info(f"Loading exported production model from {production_model_path}")
                return mlflow.pyfunc.load_model(str(production_model_path))
            
            logger.info(f"Exported model not found. Falling back to MLflow stage: {stage}")
            model_uri = f"models:/{self.model_name}/{stage}"
            model = mlflow.pyfunc.load_model(model_uri)
            return model
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise BaseAppException(f"Model loading failed: {e}")