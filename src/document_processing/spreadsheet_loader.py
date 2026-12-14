
import io
from pathlib import Path

import pandas as pd


MAX_ROWS_PER_SHEET = 20000


def extract_csv(file_bytes):

    encodings = [
        "utf-8-sig",
        "utf-8",
        "cp1252",
        "latin-1"
    ]

    last_error = None

    for encoding in encodings:

        try:

            dataframe = pd.read_csv(
                io.BytesIO(file_bytes),
                encoding=encoding,
                sep=None,
                engine="python"
            )

            return dataframe

        except Exception as error:

            last_error = error

    raise ValueError(
        f"CSV extraction failed: {last_error}"
    )


def clean_dataframe(dataframe):

    dataframe = dataframe.dropna(
        how="all"
    )

    dataframe.columns = [
        str(column).strip()
        for column in dataframe.columns
    ]

    dataframe = dataframe.loc[
        :,
        ~dataframe.columns.str.match(
            r"^Unnamed"
        )
    ]

    dataframe = dataframe.fillna("")

    return dataframe


def extract_excel(file_bytes):

    try:

        sheets = pd.read_excel(
            io.BytesIO(file_bytes),
            sheet_name=None,
            engine="openpyxl"
        )

        if not sheets:

            raise ValueError(
                "Excel workbook contains no worksheets."
            )

        return sheets

    except Exception as error:

        raise ValueError(
            f"Excel extraction failed: {error}"
        ) from error


def dataframe_to_text(dataframe, sheet_name=None):

    dataframe = clean_dataframe(dataframe)

    if dataframe.empty:

        return "", 0, []

    total_rows = len(dataframe)

    dataframe = dataframe.head(
        MAX_ROWS_PER_SHEET
    )

    content = []

    if sheet_name:

        content.append(
            f"Worksheet: {sheet_name}"
        )

    content.append(
        "Columns: " + ", ".join(
            str(column)
            for column in dataframe.columns
        )
    )

    content.append(
        dataframe.to_csv(
            index=False
        )
    )

    return (
        "\n".join(content),
        total_rows,
        list(dataframe.columns)
    )


def extract_spreadsheet(filename, file_bytes):

    extension = Path(filename).suffix.lower()

    if not file_bytes:

        raise ValueError(
            "Spreadsheet file is empty."
        )

    if extension == ".csv":

        dataframe = extract_csv(file_bytes)

        text, rows, columns = dataframe_to_text(
            dataframe
        )

        if not text:

            raise ValueError(
                "CSV file contains no usable data."
            )

        return {
            "text": text,
            "rows": rows,
            "columns": columns,
            "sheets": []
        }

    if extension == ".xlsx":

        worksheets = extract_excel(file_bytes)

        text_parts = []
        total_rows = 0
        all_columns = []

        for sheet_name, dataframe in worksheets.items():

            sheet_text, rows, columns = dataframe_to_text(
                dataframe,
                sheet_name
            )

            if sheet_text:

                text_parts.append(sheet_text)

                total_rows += rows

                all_columns.extend(columns)

        extracted_text = "\n\n".join(
            text_parts
        )

        if not extracted_text:

            raise ValueError(
                "Excel workbook contains no usable data."
            )

        return {
            "text": extracted_text,
            "rows": total_rows,
            "columns": list(dict.fromkeys(all_columns)),
            "sheets": list(worksheets.keys())
        }

    raise ValueError(
        "Only CSV and XLSX spreadsheets are supported."
    )
