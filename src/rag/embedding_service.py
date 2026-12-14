
from fastembed import TextEmbedding


# Load the embedding model
MODEL_NAME = "BAAI/bge-small-en-v1.5"

embedding_model = TextEmbedding(
    model_name=MODEL_NAME
)


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Convert text chunks into numerical vectors.
    """

    if not texts:
        return []

    if any(not text.strip() for text in texts):
        raise ValueError("Input texts cannot contain empty strings.")

    embeddings = embedding_model.embed(texts)

    return [
        embedding.tolist()
        for embedding in embeddings
    ]


def generate_single_embedding(text: str) -> list[float]:
    """
    Generate an embedding for a single text.
    """

    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    return generate_embeddings([text])[0]
