
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder,
    LabelEncoder
)
from sklearn.impute import SimpleImputer

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor


def compare_prediction_models(
    dataframe,
    target_column,
    test_size=0.2,
    random_state=42
):
    if dataframe is None or dataframe.empty:
        raise ValueError("Dataset is empty.")

    if target_column not in dataframe.columns:
        raise ValueError("Target column does not exist.")

    if len(dataframe) < 10:
        raise ValueError(
            "At least 10 rows are required for model evaluation."
        )

    data = dataframe.dropna(subset=[target_column]).copy()

    X = data.drop(columns=[target_column])
    y = data[target_column]

    if X.empty:
        raise ValueError("No feature columns available.")

    if y.nunique() < 2:
        raise ValueError("Target column must contain at least 2 values.")

    classification = (
        y.dtype == "object"
        or y.dtype.name == "category"
        or y.dtype == "bool"
        or y.nunique() <= 10
    )

    if classification:
        problem_type = "classification"

        label_encoder = LabelEncoder()
        y = label_encoder.fit_transform(y.astype(str))

        class_counts = pd.Series(y).value_counts()

        if class_counts.min() < 2:
            raise ValueError(
                "Each target class must contain at least 2 records."
            )

        stratify = y if class_counts.min() >= 2 else None

        if len(data) * test_size < len(class_counts):
            raise ValueError(
                "Test dataset is too small for all target classes."
            )

        models = {
            "Logistic Regression": LogisticRegression(max_iter=1000),
            "Random Forest": RandomForestClassifier(
                n_estimators=100,
                random_state=random_state
            ),
            "Decision Tree": DecisionTreeClassifier(
                random_state=random_state
            ),
            "K-Nearest Neighbors": KNeighborsClassifier(
                n_neighbors=3
            )
        }

    else:
        problem_type = "regression"
        stratify = None

        models = {
            "Linear Regression": LinearRegression(),
            "Random Forest": RandomForestRegressor(
                n_estimators=100,
                random_state=random_state
            ),
            "Decision Tree": DecisionTreeRegressor(
                random_state=random_state
            ),
            "K-Nearest Neighbors": KNeighborsRegressor(
                n_neighbors=3
            )
        }

    numeric_columns = X.select_dtypes(
        include=np.number
    ).columns.tolist()

    categorical_columns = X.select_dtypes(
        exclude=np.number
    ).columns.tolist()

    transformers = []

    if numeric_columns:
        numeric_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])

        transformers.append(
            ("numeric", numeric_pipeline, numeric_columns)
        )

    if categorical_columns:
        categorical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ])

        transformers.append(
            ("categorical", categorical_pipeline, categorical_columns)
        )

    preprocessor = ColumnTransformer(
        transformers=transformers
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=stratify
    )

    results = []

    for model_name, model in models.items():

        try:
            pipeline = Pipeline([
                ("preprocessor", preprocessor),
                ("model", model)
            ])

            pipeline.fit(X_train, y_train)

            predictions = pipeline.predict(X_test)

            if problem_type == "classification":

                metrics = {
                    "Accuracy": round(
                        accuracy_score(y_test, predictions), 4
                    ),
                    "Precision": round(
                        precision_score(
                            y_test,
                            predictions,
                            average="weighted",
                            zero_division=0
                        ), 4
                    ),
                    "Recall": round(
                        recall_score(
                            y_test,
                            predictions,
                            average="weighted",
                            zero_division=0
                        ), 4
                    ),
                    "F1 Score": round(
                        f1_score(
                            y_test,
                            predictions,
                            average="weighted",
                            zero_division=0
                        ), 4
                    )
                }

                primary_score = metrics["Accuracy"]

            else:

                mse = mean_squared_error(y_test, predictions)

                metrics = {
                    "MAE": round(
                        mean_absolute_error(y_test, predictions), 4
                    ),
                    "MSE": round(mse, 4),
                    "RMSE": round(np.sqrt(mse), 4),
                    "R2 Score": round(
                        r2_score(y_test, predictions), 4
                    )
                }

                primary_score = metrics["R2 Score"]

            results.append({
                "Model": model_name,
                "Problem Type": problem_type,
                **metrics,
                "_score": primary_score
            })

        except Exception as error:
            results.append({
                "Model": model_name,
                "Problem Type": problem_type,
                "Error": str(error),
                "_score": None
            })

    successful_results = [
        result for result in results
        if result["_score"] is not None
    ]

    if not successful_results:
        raise RuntimeError(
            "All models failed. Check your dataset."
        )

    successful_results.sort(
        key=lambda result: result["_score"],
        reverse=(problem_type == "classification")
    )

    best_model = successful_results[0]["Model"]

    results_dataframe = pd.DataFrame(results)

    results_dataframe = results_dataframe.drop(
        columns=["_score"]
    )

    return {
        "problem_type": problem_type,
        "results": results_dataframe,
        "best_model": best_model,
        "training_rows": len(X_train),
        "testing_rows": len(X_test)
    }

