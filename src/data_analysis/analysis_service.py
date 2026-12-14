
import pandas as pd
import numpy as np
import plotly.express as px


def load_dataset(uploaded_file):

    if uploaded_file is None:
        raise ValueError("Please upload a dataset.")

    filename = uploaded_file.name.lower()

    if filename.endswith(".csv"):
        dataframe = pd.read_csv(uploaded_file)

    elif filename.endswith(".xlsx"):
        dataframe = pd.read_excel(uploaded_file)

    else:
        raise ValueError("Only CSV and XLSX files are supported.")

    if dataframe.empty:
        raise ValueError("The uploaded dataset is empty.")

    dataframe.columns = [
        str(column).strip()
        for column in dataframe.columns
    ]

    return dataframe


def get_dataset_overview(dataframe):

    if dataframe is None or dataframe.empty:
        raise ValueError("No dataset available for analysis.")

    numeric_columns = dataframe.select_dtypes(
        include=np.number
    ).columns.tolist()

    categorical_columns = dataframe.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    missing_values = dataframe.isnull().sum()

    duplicate_rows = int(
        dataframe.duplicated().sum()
    )

    return {
        "total_rows": int(dataframe.shape[0]),
        "total_columns": int(dataframe.shape[1]),
        "total_cells": int(dataframe.size),
        "missing_cells": int(dataframe.isnull().sum().sum()),
        "duplicate_rows": duplicate_rows,
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "missing_by_column": {
            str(column): int(value)
            for column, value in missing_values.items()
        },
        "memory_usage_mb": round(
            dataframe.memory_usage(deep=True).sum()
            / (1024 * 1024),
            2
        )
    }


def get_descriptive_statistics(dataframe):

    numeric_data = dataframe.select_dtypes(
        include=np.number
    )

    if numeric_data.empty:
        return pd.DataFrame()

    return numeric_data.describe().round(2)


def get_categorical_summary(dataframe):

    categorical_columns = dataframe.select_dtypes(
        include=["object", "category", "bool"]
    ).columns

    summary = {}

    for column in categorical_columns:

        mode = dataframe[column].mode()

        summary[str(column)] = {
            "unique_values": int(
                dataframe[column].nunique()
            ),
            "most_common": str(
                mode.iloc[0]
            ) if not mode.empty else "N/A"
        }

    return summary


def get_data_quality_report(dataframe):

    overview = get_dataset_overview(dataframe)

    insights = []

    if overview["missing_cells"] > 0:
        insights.append(
            f"Dataset contains {overview['missing_cells']} missing cells."
        )
    else:
        insights.append("No missing values detected.")

    if overview["duplicate_rows"] > 0:
        insights.append(
            f"Found {overview['duplicate_rows']} duplicate rows."
        )
    else:
        insights.append("No duplicate rows detected.")

    if not overview["numeric_columns"]:
        insights.append("No numerical columns detected.")

    if not overview["categorical_columns"]:
        insights.append("No categorical columns detected.")

    quality_score = max(
        0,
        100
        - (
            overview["missing_cells"]
            / max(overview["total_cells"], 1)
        ) * 100
        - (
            overview["duplicate_rows"]
            / max(overview["total_rows"], 1)
        ) * 100
    )

    return {
        "overview": overview,
        "insights": insights,
        "quality_score": round(quality_score, 2)
    }


# =====================================
# INTERACTIVE PLOTLY CHART GENERATION
# =====================================

def generate_interactive_chart(
    dataframe,
    chart_type,
    x_column=None,
    y_column=None
):

    if dataframe is None or dataframe.empty:
        raise ValueError("No dataset available for visualization.")

    if x_column and x_column not in dataframe.columns:
        raise ValueError("Invalid X-axis column.")

    if y_column and y_column not in dataframe.columns:
        raise ValueError("Invalid Y-axis column.")

    if chart_type == "Histogram":

        if not x_column:
            raise ValueError("Select a column for the histogram.")

        figure = px.histogram(
            dataframe,
            x=x_column,
            title=f"Distribution of {x_column}",
            template="plotly_white"
        )

    elif chart_type == "Bar Chart":

        if not x_column:
            raise ValueError("Select an X-axis column.")

        if y_column:

            figure = px.bar(
                dataframe,
                x=x_column,
                y=y_column,
                title=f"{y_column} by {x_column}",
                template="plotly_white"
            )

        else:

            counts = (
                dataframe[x_column]
                .astype(str)
                .value_counts()
                .reset_index()
            )

            counts.columns = [x_column, "Count"]

            figure = px.bar(
                counts,
                x=x_column,
                y="Count",
                title=f"Count by {x_column}",
                template="plotly_white"
            )

    elif chart_type == "Line Chart":

        if not x_column or not y_column:
            raise ValueError("Select both X and Y columns.")

        figure = px.line(
            dataframe,
            x=x_column,
            y=y_column,
            markers=True,
            title=f"{y_column} over {x_column}",
            template="plotly_white"
        )

    elif chart_type == "Scatter Plot":

        if not x_column or not y_column:
            raise ValueError("Select both X and Y columns.")

        figure = px.scatter(
            dataframe,
            x=x_column,
            y=y_column,
            title=f"{y_column} vs {x_column}",
            template="plotly_white"
        )

    elif chart_type == "Pie Chart":

        if not x_column:
            raise ValueError("Select a category column.")

        counts = (
            dataframe[x_column]
            .astype(str)
            .value_counts()
            .reset_index()
        )

        counts.columns = [x_column, "Count"]

        figure = px.pie(
            counts,
            names=x_column,
            values="Count",
            title=f"Distribution of {x_column}"
        )

    else:

        raise ValueError("Unsupported chart type.")

    figure.update_layout(
        autosize=True,
        margin=dict(
            l=30,
            r=30,
            t=60,
            b=30
        )
    )

    return figure
