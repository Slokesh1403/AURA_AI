
import re


# =====================================
# TEXT NORMALIZATION
# =====================================

def normalize_text(text):

    if not isinstance(text, str):

        raise TypeError(
            "Input text must be a string."
        )

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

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


# =====================================
# SPLIT TEXT INTO CHUNKS
# =====================================

def split_text_into_chunks(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200
) -> list:

    if not text or not text.strip():
        return []

    if chunk_size <= 0:

        raise ValueError(
            "Chunk size must be greater than zero."
        )

    if overlap < 0:

        raise ValueError(
            "Overlap cannot be negative."
        )

    if overlap >= chunk_size:

        raise ValueError(
            "Overlap must be smaller than chunk size."
        )

    text = normalize_text(text)

    if not text:
        return []

    chunks = []

    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(
            start + chunk_size,
            text_length
        )

        # Avoid cutting words where possible
        if end < text_length:

            boundary = text.rfind(
                " ",
                start,
                end
            )

            if boundary > start:

                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= text_length:
            break

        next_start = end - overlap

        if next_start <= start:
            next_start = end

        start = next_start

    return chunks
