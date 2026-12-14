
from qdrant_client.models import (
    Distance,
    VectorParams
)

from src.rag.vector_store import get_qdrant_client


COLLECTION_NAME = "aura_knowledge_base"
VECTOR_SIZE = 384


def create_collection():

    client = get_qdrant_client()

    existing_collections = [
        collection.name
        for collection in client.get_collections().collections
    ]

    if COLLECTION_NAME in existing_collections:
        return f"Collection '{COLLECTION_NAME}' already exists."

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=VECTOR_SIZE,
            distance=Distance.COSINE
        )
    )

    return f"Collection '{COLLECTION_NAME}' created successfully."


def collection_exists():

    client = get_qdrant_client()

    existing_collections = [
        collection.name
        for collection in client.get_collections().collections
    ]

    return COLLECTION_NAME in existing_collections
