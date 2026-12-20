from functools import lru_cache

@lru_cache(maxsize=1)
def _get_embedding_model():
    # Load only when document retrieval is actually requested.
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """Convert text chunks into vectors using the existing MiniLM model."""
    if not texts:
        return []
    embeddings = _get_embedding_model().encode(texts, show_progress_bar=False)
    return embeddings.tolist()
