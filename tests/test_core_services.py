
from src.document_processing.text_chunker import (
    normalize_text,
    split_text_into_chunks
)

from src.ai.industry_service import (
    get_available_industries,
    build_industry_prompt
)


def test_normalize_text():

    text = "  Aura AI   is   intelligent.  "

    result = normalize_text(text)

    assert isinstance(result, str)
    assert result.strip() == result
    assert "Aura AI" in result


def test_split_text_into_chunks():

    text = (
        "Aura AI is an intelligent assistant. "
        "It supports multiple industries. "
        "It uses artificial intelligence. "
        "It can analyze documents and datasets."
    )

    chunks = split_text_into_chunks(
        text,
        chunk_size=100,
        overlap=20
    )

    assert isinstance(chunks, list)
    assert len(chunks) > 0

    for chunk in chunks:

        assert isinstance(chunk, str)
        assert len(chunk) <= 100
        assert chunk.strip()


def test_available_industries():

    industries = get_available_industries()

    assert isinstance(industries, list)
    assert len(industries) > 0

    assert "Manufacturing" in industries
    assert "Healthcare" in industries
    assert "Finance" in industries


def test_manufacturing_industry_prompt():

    prompt = build_industry_prompt("Manufacturing")

    assert isinstance(prompt, str)
    assert len(prompt) > 0


def test_healthcare_industry_prompt():

    prompt = build_industry_prompt("Healthcare")

    assert isinstance(prompt, str)
    assert len(prompt) > 0

