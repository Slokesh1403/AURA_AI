
from qdrant_client.models import PayloadSchemaType

from src.rag.vector_store import get_qdrant_client
from src.rag.collection_manager import COLLECTION_NAME


def create_payload_indexes():

    client = get_qdrant_client()

    fields = ["industry", "filename"]

    for field in fields:

        client.create_payload_index(
            collection_name=COLLECTION_NAME,
            field_name=field,
            field_schema=PayloadSchemaType.KEYWORD,
            wait=True
        )

        print(f"Index created or verified for: {field}")


if __name__ == "__main__":

    try:
        create_payload_indexes()

        print("All payload indexes are ready.")

    except Exception as error:
        print(f"Index creation failed: {error}")
