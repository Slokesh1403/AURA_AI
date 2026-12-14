
from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)

from src.rag.vector_store import get_qdrant_client
from src.rag.collection_manager import COLLECTION_NAME
from src.rag.embedding_service import generate_single_embedding


# =====================================
# RETRIEVAL CONFIGURATION
# =====================================

DEFAULT_LIMIT = 5

MIN_RELEVANCE_SCORE = 0.35


# =====================================
# TEXT NORMALIZATION
# =====================================

def normalize_text(text: str) -> str:

    return " ".join(
        text.strip().lower().split()
    )


# =====================================
# SEARCH DOCUMENTS
# =====================================

def search_documents(
    query: str,
    limit: int = DEFAULT_LIMIT,
    industry: str | None = None,
    min_score: float = MIN_RELEVANCE_SCORE
) -> list:

    # Validate query
    if not query or not query.strip():

        raise ValueError(
            "Search query cannot be empty."
        )

    # Validate result limit
    if not isinstance(limit, int) or limit <= 0:

        raise ValueError(
            "Search limit must be a positive integer."
        )

    if limit > 100:

        raise ValueError(
            "Search limit cannot exceed 100."
        )

    # Validate relevance threshold
    if not isinstance(min_score, (int, float)):

        raise ValueError(
            "Minimum relevance score must be numeric."
        )

    if not 0 <= min_score <= 1:

        raise ValueError(
            "Minimum relevance score must be between 0 and 1."
        )

    # Generate query embedding
    query_vector = generate_single_embedding(
        query.strip()
    )

    # Connect to Qdrant
    client = get_qdrant_client()

    # Industry filter
    search_filter = None

    if industry and industry != "All Industries":

        search_filter = Filter(
            must=[
                FieldCondition(
                    key="industry",
                    match=MatchValue(
                        value=industry
                    )
                )
            ]
        )

    # Search Qdrant
    search_results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        query_filter=search_filter,
        limit=limit * 3,
        score_threshold=float(min_score),
        with_payload=True
    ).points

    # Process and rank results
    documents = []

    seen_chunks = set()

    for point in search_results:

        payload = point.payload or {}

        text = payload.get("text", "")

        filename = payload.get(
            "filename",
            "Unknown Document"
        )

        document_industry = payload.get(
            "industry",
            "General"
        )

        chunk_index = payload.get(
            "chunk_index",
            -1
        )

        score = float(point.score)

        # Ignore empty chunks
        if not text or not text.strip():

            continue

        # Remove duplicate chunks
        normalized_chunk = normalize_text(text)

        if normalized_chunk in seen_chunks:

            continue

        seen_chunks.add(normalized_chunk)

        # Store document result
        documents.append({

            "filename": filename,

            "industry": document_industry,

            "chunk_index": chunk_index,

            "text": text,

            "score": round(score, 4)

        })

        # Stop after collecting requested results
        if len(documents) >= limit:

            break

    # Return most relevant documents first
    documents.sort(
        key=lambda document: document["score"],
        reverse=True
    )

    return documents
