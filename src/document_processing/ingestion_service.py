
from pathlib import Path

from src.document_processing.document_loader import (
    validate_document,
    extract_document_text
)

from src.document_processing.spreadsheet_loader import (
    extract_spreadsheet
)

from src.document_processing.text_chunker import (
    split_text_into_chunks
)


CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def ingest_uploaded_file(uploaded_file):

    if uploaded_file is None:

        raise ValueError(
            "Please upload a document."
        )

    filename = getattr(
        uploaded_file,
        "name",
        None
    )

    if not filename:

        raise ValueError(
            "Uploaded document must have a filename."
        )

    file_bytes = uploaded_file.getvalue()

    extension = validate_document(
        filename,
        file_bytes
    )

    spreadsheet_metadata = {
        "rows": 0,
        "columns": [],
        "sheets": []
    }

    if extension in [".csv", ".xlsx"]:

        spreadsheet_result = extract_spreadsheet(
            filename,
            file_bytes
        )

        extracted_text = spreadsheet_result["text"]

        spreadsheet_metadata = {
            "rows": spreadsheet_result["rows"],
            "columns": spreadsheet_result["columns"],
            "sheets": spreadsheet_result["sheets"]
        }

    else:

        extracted_text = extract_document_text(
            filename,
            file_bytes
        )

    if not extracted_text or not extracted_text.strip():

        raise ValueError(
            "No readable content was extracted."
        )

    chunks = split_text_into_chunks(
        extracted_text,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP
    )

    if not chunks:

        raise ValueError(
            "No usable document chunks were generated."
        )

    return {

        "filename": filename,

        "file_type": extension.replace(".", "").upper(),

        "text": extracted_text,

        "characters": len(extracted_text),

        "words": len(extracted_text.split()),

        "chunks": chunks,

        "total_chunks": len(chunks),

        "chunk_size": CHUNK_SIZE,

        "chunk_overlap": CHUNK_OVERLAP,

        "rows": spreadsheet_metadata["rows"],

        "columns": spreadsheet_metadata["columns"],

        "sheets": spreadsheet_metadata["sheets"],

        "status": "processed"

    }
