
from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue,
    FilterSelector
)

from src.rag.vector_store import get_qdrant_client
from src.rag.collection_manager import COLLECTION_NAME



def get_all_documents():

    client = get_qdrant_client()

    documents = {}

    offset = None

    while True:

        records, next_page_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=1000,
            offset=offset,
            with_payload=True,
            with_vectors=False
        )

        for record in records:

            payload = record.payload or {}

            filename = payload.get("filename", "Unknown")
            industry = payload.get("industry", "General")

            # Use filename and industry together
            # to distinguish documents with identical filenames.
            document_key = (filename, industry)

            if document_key not in documents:

                documents[document_key] = {
    "filename": filename,
    "industry": industry,
    "total_chunks": 0,
    "uploaded_at": payload.get("uploaded_at", "Unknown")
}

            documents[document_key]["total_chunks"] += 1

        if next_page_offset is None:
            break

        offset = next_page_offset

    return list(documents.values())


def get_document_count():

    documents = get_all_documents()

    return len(documents)


def delete_document(filename: str, industry: str):

    if not filename or not filename.strip():
        raise ValueError("Filename cannot be empty.")

    if not industry or not industry.strip():
        raise ValueError("Industry cannot be empty.")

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

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=FilterSelector(
            filter=document_filter
        ),
        wait=True
    )

    return {
        "filename": filename,
        "industry": industry,
        "status": "success"
    }
