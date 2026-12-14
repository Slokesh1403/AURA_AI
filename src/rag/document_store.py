
from uuid import uuid4
from datetime import datetime, timezone

from qdrant_client.models import PointStruct

from src.rag.vector_store import get_qdrant_client
from src.rag.collection_manager import COLLECTION_NAME
from src.rag.embedding_service import generate_embeddings


def store_document_chunks(
    filename: str,
    chunks: list[str],
    industry: str = "General"
):

    if not filename or not filename.strip():
        raise ValueError("Filename cannot be empty.")

    if not chunks:
        raise ValueError("No document chunks provided.")

    client = get_qdrant_client()

    vectors = generate_embeddings(chunks)

    upload_timestamp = datetime.now(
        timezone.utc
    ).isoformat()

    points = []

    for index, (chunk, vector) in enumerate(
        zip(chunks, vectors)
    ):

        points.append(
            PointStruct(
                id=str(uuid4()),
                vector=vector,
                payload={
                    "filename": filename,
                    "industry": industry,
                    "chunk_index": index,
                    "text": chunk,
                    "uploaded_at": upload_timestamp
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )

    return {
        "filename": filename,
        "industry": industry,
        "chunks_stored": len(points),
        "uploaded_at": upload_timestamp,
        "status": "success"
    }
