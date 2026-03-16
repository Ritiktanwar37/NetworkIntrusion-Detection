from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


class DataTransformer:
    def __init__(self, target_column: str):
        self.target_column = target_column
        self.preprocessor = None

    def get_preprocessor(self, X):
        numerical_cols = X.select_dtypes(include=["int64", "float64"]).columns
        categorical_cols = X.select_dtypes(include=["object"]).columns

        preprocessor = ColumnTransformer(
            transformers=[
                ("num", StandardScaler(), numerical_cols),
                ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
            ]
        )
        return preprocessor

    def fit_transform(self, df):
        X = df.drop(columns=[self.target_column])
        y = df[self.target_column].map({-1: 0, 1: 1})
        
        self.preprocessor = self.get_preprocessor(X)
        X_transformed = self.preprocessor.fit_transform(X)
        return X_transformed, y

    def transform(self, df):
        X = df.drop(columns=[self.target_column])
        return self.preprocessor.transform(X)