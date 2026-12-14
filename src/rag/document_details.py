
from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)

from src.rag.vector_store import get_qdrant_client
from src.rag.collection_manager import COLLECTION_NAME


def get_document_chunks(filename: str, industry: str):

    if not filename or not industry:
        raise ValueError("Filename and industry are required.")

    client = get_qdrant_client()

    document_filter = Filter(
        must=[
            FieldCondition(
                key="filename",
                match=MatchValue(value=filename)
            ),
            FieldCondition(
                key="industry",
                match=MatchValue(value=industry)
            )
        ]
    )

    chunks = []
    offset = None

    while True:

        records, next_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            scroll_filter=document_filter,
            limit=100,
            offset=offset,
            with_payload=True,
            with_vectors=False
        )

        for record in records:

            payload = record.payload or {}

            chunks.append({
                "chunk_index": payload.get("chunk_index", 0),
                "text": payload.get("text", "")
            })

        if next_offset is None:
            break

        offset = next_offset

    chunks.sort(key=lambda item: item["chunk_index"])

    return chunks
