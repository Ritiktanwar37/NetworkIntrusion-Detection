import mlflow
from mlflow.tracking import MlflowClient
from src.core.config import settings
from src.core.logger import get_logger

logger = get_logger(__name__)


class ModelRegistry:
    def __init__(self):
        self.client = MlflowClient()
        self.model_name = settings.get("mlflow.registered_model_name")

    def register_model(self, run_id, artifact_path="model"):
        model_uri = f"runs:/{run_id}/{artifact_path}"

        logger.info("Registering model in MLflow registry...")

        result = mlflow.register_model(
            model_uri=model_uri,
            name=self.model_name
        )

        return result.version

    def transition_model_stage(self, version, stage="Staging"):
        logger.info(f"Transitioning model version {version} to {stage}")

        self.client.transition_model_version_stage(
            name=self.model_name,
            version=version,
            stage=stage
        )