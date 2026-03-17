import mlflow
import mlflow.xgboost
from src.core.config import settings
from src.core.logger import get_logger

logger = get_logger(__name__)


class MLflowTracker:
    def __init__(self):
        self.tracking_uri = settings.get("mlflow.tracking_uri")
        self.experiment_name = settings.get("mlflow.experiment_name")

        mlflow.set_tracking_uri(self.tracking_uri)
        mlflow.set_experiment(self.experiment_name)

    def start_run(self):
        return mlflow.start_run()

    def log_params(self, params: dict):
        mlflow.log_params(params)

    def log_metrics(self, metrics: dict):
        mlflow.log_metrics(metrics)

    def log_model(self, model, artifact_path="model"):
        import mlflow.sklearn
        mlflow.sklearn.log_model(model, artifact_path)

    def save_model(self, model, path):
        import mlflow.sklearn
        import shutil
        import os
        if os.path.exists(path):
            shutil.rmtree(path)
        mlflow.sklearn.save_model(model, path)
        logger.info(f"Model saved locally to {path}")

    def end_run(self):
        mlflow.end_run()