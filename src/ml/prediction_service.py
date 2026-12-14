
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import (
    RandomForestClassifier,
    RandomForestRegressor
)
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def detect_problem_type(target):
    """
    Automatically identify classification or regression.
    """

    if (
        target.dtype == "object"
        or str(target.dtype) == "category"
        or str(target.dtype) == "bool"
    ):
        return "classification"

    if target.nunique() <= 20:
        return "classification"

    return "regression"


def prepare_prediction_data(dataframe, target_column):
    """
    Validate the dataset and separate features from target.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise ValueError("Please provide a valid Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("The dataset is empty.")

    if target_column not in dataframe.columns:
        raise ValueError("Selected target column does not exist.")

    if len(dataframe) < 10:
        raise ValueError("At least 10 rows are required for training.")

    cleaned_data = dataframe.dropna(subset=[target_column]).copy()

    if cleaned_data.empty:
        raise ValueError("The target column contains no usable values.")

    if cleaned_data[target_column].nunique() < 2:
        raise ValueError("The target column must contain at least two unique values.")

    X = cleaned_data.drop(columns=[target_column])
    y = cleaned_data[target_column]

    if X.empty:
        raise ValueError("The dataset needs at least one feature column.")

    # Remove columns containing only missing values.
    X = X.dropna(axis=1, how="all")

    if X.empty:
        raise ValueError("No usable feature columns were found.")

    return X, y


def train_prediction_model(dataframe, target_column):
    """
    Train a Random Forest classification or regression model.
    """

    X, y = prepare_prediction_data(
        dataframe,
        target_column
    )

    problem_type = detect_problem_type(y)

    numeric_columns = X.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_columns = X.select_dtypes(
        exclude=["number"]
    ).columns.tolist()

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="most_frequent")
            ),
            (
                "encoder",
                OneHotEncoder(handle_unknown="ignore")
            )
        ]
    )

    transformers = []

    if numeric_columns:
        transformers.append(
            ("numeric", numeric_pipeline, numeric_columns)
        )

    if categorical_columns:
        transformers.append(
            ("categorical", categorical_pipeline, categorical_columns)
        )

    preprocessor = ColumnTransformer(
        transformers=transformers
    )

    if problem_type == "classification":
        model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            class_weight="balanced"
        )
    else:
        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model)
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    if problem_type == "classification":
        score = accuracy_score(y_test, predictions)
        score_name = "Accuracy"
    else:
        score = r2_score(y_test, predictions)
        score_name = "R2 Score"

    return {
        "model": pipeline,
        "problem_type": problem_type,
        "target_column": target_column,
        "features": X.columns.tolist(),
        "score": round(float(score), 4),
        "score_name": score_name,
        "training_rows": len(X_train),
        "testing_rows": len(X_test)
    }


def predict_values(training_result, new_data):
    """
    Generate predictions using a trained model.
    """

    if not training_result or "model" not in training_result:
        raise ValueError("A trained model is required.")

    if not isinstance(new_data, pd.DataFrame):
        raise ValueError("New data must be a Pandas DataFrame.")

    required_features = training_result["features"]

    missing_features = [
        column
        for column in required_features
        if column not in new_data.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing required columns: {missing_features}"
        )

    input_data = new_data[required_features]

    predictions = training_result["model"].predict(input_data)

    return pd.DataFrame({
        "Prediction": predictions
    })
