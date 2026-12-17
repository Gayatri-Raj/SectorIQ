
import chromadb

from rag.embeddings import generate_embeddings


def retrieve_documents(
    query: str,
    n_results: int = 5,
    persist_directory: str = "data/chroma_db",
    sector: str | None = None,
    publication_year: int | None = None,
    document_id: str | None = None,
    context_window: int = 0
) -> list[dict]:

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if n_results < 1:
        raise ValueError("n_results must be at least 1.")

    client = chromadb.PersistentClient(path=persist_directory)

    collection = client.get_collection(
        name="sectoriq_documents"
    )

    total_records = collection.count()

    if total_records == 0:
        return []

    query_embedding = generate_embeddings([query])[0]

    conditions = []

    if sector:
        conditions.append({"sector": sector})

    if publication_year is not None:
        conditions.append({"publication_year": publication_year})

    if document_id:
        conditions.append({"document_id": document_id})

    where_filter = None

    if len(conditions) == 1:
        where_filter = conditions[0]
    elif len(conditions) > 1:
        where_filter = {"$and": conditions}

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, total_records),
        where=where_filter,
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_documents = []

    for rank, chunk_id in enumerate(results["ids"][0]):

        metadata = results["metadatas"][0][rank]

        retrieved_documents.append({
            "text": results["documents"][0][rank],
            "source": metadata.get("source", "Unknown"),
            "document_id": metadata.get("document_id", "Unknown"),
            "sector": metadata.get("sector", "Unknown"),
            "publication_year": metadata.get(
                "publication_year", "Unknown"
            ),
            "page_number": metadata.get("page_number", "Unknown"),
            "chunk_index": metadata.get("chunk_index", -1),
            "distance": results["distances"][0][rank],
            "is_match": True,
            "retrieval_rank": rank + 1
        })

    return retrieved_documents
