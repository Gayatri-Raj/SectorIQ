from sentence_transformers import SentenceTransformer

# Load the embedding model
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Convert a list of text chunks into numerical vectors.
    """

    embeddings = embedding_model.encode(
        texts,
        show_progress_bar=True
    )

    return embeddings.tolist()