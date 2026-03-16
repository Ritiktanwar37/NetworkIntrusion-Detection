class BaseAppException(Exception):
    """Base exception for the application."""
    pass


class DatabaseException(BaseAppException):
    pass


class DataValidationException(BaseAppException):
    pass


class ModelTrainingException(BaseAppException):
    pass


class DriftDetectionException(BaseAppException):
    pass


class PredictionException(BaseAppException):
    pass