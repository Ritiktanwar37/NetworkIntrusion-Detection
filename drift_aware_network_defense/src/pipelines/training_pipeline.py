from src.data.ingestion import DataIngestion
from src.data.validation import SchemaValidator
from src.data.transformation import DataTransformer
from src.models.trainer import ModelTrainer
from src.mlflow_utils.tracker import MLflowTracker
from src.mlflow_utils.registry import ModelRegistry
from src.core.logger import get_logger
from src.core.exceptions import BaseAppException

logger = get_logger(__name__)


class TrainingPipeline:
    def __init__(self):
        self.ingestion = DataIngestion()
        self.validator = SchemaValidator()
        self.tracker = MLflowTracker()
        self.registry = ModelRegistry()

    def run(self):
        try:
            logger.info("Starting training pipeline...")

            # 1️⃣ Ingest
            df = self.ingestion.fetch_data()

            # 2️⃣ Validate
            self.validator.validate(df)

            # 3️⃣ Preprocessing Setup
            transformer = DataTransformer(target_column="Result")
            X = df.drop(columns=["Result"])
            y = df["Result"].map({-1: 0, 1: 1})
            preprocessor = transformer.get_preprocessor(X)

            # 4️⃣ Train (Pipeline will handle fit_transform internally)
            trainer = ModelTrainer()
            model_pipeline, metrics, best_params = trainer.train(X, y, preprocessor)

            # 5️⃣ MLflow tracking
            with self.tracker.start_run() as run:
                run_id = run.info.run_id

                self.tracker.log_params(best_params)
                self.tracker.log_metrics(metrics)
                self.tracker.log_model(model_pipeline)

            # 6️⃣ Register model
            version = self.registry.register_model(run_id)

            # 7️⃣ Promote to Staging
            self.registry.transition_model_stage(version, stage="Staging")
            
            # 8️⃣ Export for Production (Render fix)
            from pathlib import Path
            root_path = Path(__file__).resolve().parents[2]
            production_model_path = root_path / "models" / "latest_model"
            self.tracker.save_model(model_pipeline, str(production_model_path))

            logger.info("Training pipeline completed successfully.")

        except BaseAppException as e:
            logger.error(f"Pipeline failed: {str(e)}")
            raise

        except Exception as e:
            logger.error("Unexpected pipeline error")
            raise