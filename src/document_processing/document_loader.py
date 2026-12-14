
import io
import re
from pathlib import Path

from pypdf import PdfReader
from docx import Document


SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".csv",
    ".xlsx"
}

MAX_FILE_SIZE_MB = 25


def validate_document(filename, file_bytes):

    if not filename:
        raise ValueError("Document filename is required.")

    extension = Path(filename).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:

        raise ValueError(
            f"Unsupported file format: {extension}. "
            "Upload PDF, DOCX, TXT, CSV or XLSX files."
        )

    if not file_bytes:
        raise ValueError("Uploaded document is empty.")

    max_size = MAX_FILE_SIZE_MB * 1024 * 1024

    if len(file_bytes) > max_size:

        raise ValueError(
            f"File exceeds the maximum size of {MAX_FILE_SIZE_MB} MB."
        )

    return extension


def clean_document_text(text):

    if not text:
        return ""

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(
        r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]",
        "",
        text
    )

    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    return text.strip()


def extract_pdf_text(file_bytes):

    try:

        reader = PdfReader(
            io.BytesIO(file_bytes)
        )

        if reader.is_encrypted:

            result = reader.decrypt("")

            if result == 0:

                raise ValueError(
                    "Password-protected PDFs are not supported."
                )

        pages = []

        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):

            page_text = clean_document_text(
                page.extract_text() or ""
            )

            if page_text:

                pages.append(
                    f"[Page {page_number}]\n{page_text}"
                )

        extracted_text = "\n\n".join(pages)

        if not extracted_text:

            raise ValueError(
                "No readable text found in PDF. "
                "Scanned PDFs may require OCR."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:

        raise ValueError(
            f"PDF extraction failed: {error}"
        ) from error


def extract_docx_text(file_bytes):

    try:

        document = Document(
            io.BytesIO(file_bytes)
        )

        content = []

        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:
                content.append(text)

        for table_number, table in enumerate(
            document.tables,
            start=1
        ):

            content.append(
                f"\n[Table {table_number}]"
            )

            for row in table.rows:

                cells = [
                    cell.text.strip().replace("\n", " ")
                    for cell in row.cells
                ]

                content.append(
                    " | ".join(cells)
                )

        extracted_text = clean_document_text(
            "\n\n".join(content)
        )

        if not extracted_text:

            raise ValueError(
                "No readable text found in DOCX document."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:

        raise ValueError(
            f"DOCX extraction failed: {error}"
        ) from error


def extract_txt_text(file_bytes):

    encodings = [
        "utf-8-sig",
        "utf-8",
        "cp1252",
        "latin-1"
    ]

    for encoding in encodings:

        try:

            text = file_bytes.decode(encoding)

            text = clean_document_text(text)

            if not text:

                raise ValueError(
                    "TXT document contains no readable text."
                )

            return text

        except UnicodeDecodeError:
            continue

    raise ValueError(
        "Unable to decode TXT document."
    )


def extract_document_text(filename, file_bytes):

    extension = validate_document(
        filename,
        file_bytes
    )

    if extension == ".pdf":
        return extract_pdf_text(file_bytes)

    if extension == ".docx":
        return extract_docx_text(file_bytes)

    if extension == ".txt":
        return extract_txt_text(file_bytes)

    raise ValueError(
        "Use the spreadsheet ingestion service for CSV and XLSX files."
    )
