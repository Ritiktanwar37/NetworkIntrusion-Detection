from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, classification_report
from sklearn.pipeline import Pipeline
from src.core.logger import get_logger
from src.core.exceptions import ModelTrainingException
from src.core.config import settings
from src.models.tuner import ModelTuner

logger = get_logger(__name__)

class ModelTrainer:
    def __init__(self):
        self.test_size = settings.get("model.test_size")
        self.random_state = settings.get("model.random_state")

    def train(self, X, y, preprocessor):
        try:
            logger.info("Splitting dataset into train and test sets...")

            X_train, X_test, y_train, y_test = train_test_split(
                X, y,
                test_size=self.test_size,
                random_state=self.random_state,
                stratify=y
            )

            # Hyperparameter tuning
            tuner = ModelTuner()
            best_model, best_params = tuner.tune(X_train, y_train)

            logger.info("Creating and training best model within a Pipeline...")
            
            # Bundle preprocessing and model into a single Pipeline
            pipeline = Pipeline(steps=[
                ('preprocessor', preprocessor),
                ('classifier', best_model)
            ])

            pipeline.fit(X_train, y_train)

            # Evaluation
            logger.info("Evaluating pipeline model...")

            y_pred = pipeline.predict(X_test)

            accuracy = accuracy_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)

            logger.info(f"Accuracy: {accuracy}")
            logger.info(f"F1 Score: {f1}")

            logger.info("Classification Report:")
            logger.info("\n" + classification_report(y_test, y_pred))

            metrics = {
                "accuracy": accuracy,
                "f1_score": f1
            }

            return pipeline, metrics, best_params

        except Exception as e:
            logger.error(f"Model training failed: {e}")
            raise ModelTrainingException(str(e))