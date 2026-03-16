import yaml
import pandas as pd
from src.core.logger import get_logger
from src.core.exceptions import DataValidationException

logger = get_logger(__name__)


class SchemaValidator:
    def __init__(self, schema_path: str = "configs/schema.yaml"):
        self.schema_path = schema_path
        self.schema = self._load_schema()

    def _load_schema(self):
        try:
            with open(self.schema_path, "r") as f:
                schema = yaml.safe_load(f)
            return schema["columns"]
        except Exception as e:
            raise DataValidationException(f"Failed to load schema: {str(e)}")

    def validate(self, df: pd.DataFrame):
        logger.info("Starting schema validation...")

        schema_columns = self.schema.keys()

        # 1️⃣ Column presence check
        missing_columns = [col for col in schema_columns if col not in df.columns]
        if missing_columns:
            raise DataValidationException(
                f"Missing columns: {missing_columns}"
            )

        # 2️⃣ Data type validation
        for column, expected_type in self.schema.items():
            if column not in df.columns:
                continue

            if not self._check_dtype(df[column], expected_type):
                raise DataValidationException(
                    f"Column '{column}' expected type {expected_type}, "
                    f"but got {df[column].dtype}"
                )

        logger.info("Schema validation passed successfully.")
        return True

    def _check_dtype(self, series: pd.Series, expected_type: str):
        type_map = {
            "int": "int64",
            "int64": "int64",
            "float": "float64",
            "float64": "float64",
            "str": "object",
            "bool": "bool"
        }

        expected_pd_type = type_map.get(expected_type)

        if expected_pd_type is None:
            raise DataValidationException(
                f"Unsupported type in schema: {expected_type}"
            )

        return series.dtype == expected_pd_type