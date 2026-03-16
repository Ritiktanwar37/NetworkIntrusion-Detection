from sklearn.model_selection import RandomizedSearchCV
from xgboost import XGBClassifier
from src.core.logger import get_logger
from src.core.exceptions import ModelTrainingException
from src.core.config import settings

logger = get_logger(__name__)


class ModelTuner:
    def __init__(self):
        self.param_grid = settings.get("hyperparameters")
        self.random_state = settings.get("model.random_state")

    def tune(self, X_train, y_train):
        try:
            logger.info("Starting hyperparameter tuning...")

            model = XGBClassifier(
                random_state=self.random_state,
                use_label_encoder=False,
                eval_metric="logloss"
            )

            search = RandomizedSearchCV(
                estimator=model,
                param_distributions=self.param_grid,
                n_iter=5,
                scoring="f1",
                cv=3,
                verbose=1,
                n_jobs=-1
            )

            search.fit(X_train, y_train)

            logger.info(f"Best parameters found: {search.best_params_}")

            return search.best_estimator_, search.best_params_

        except Exception as e:
            logger.error("Hyperparameter tuning failed")
            raise ModelTrainingException(str(e))