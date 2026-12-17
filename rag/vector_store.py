
import chromadb


def store_chunks(
    chunks: list[str],
    embeddings: list[list[float]],
    document_id: str,
    metadatas: list[dict],
    persist_directory: str = "data/chroma_db"
):
    """
    Store document chunks in ChromaDB.
    Existing chunks for the same document are replaced.
    """

    if not (len(chunks) == len(embeddings) == len(metadatas)):
        raise ValueError(
            "Chunks, embeddings and metadata must have equal lengths."
        )

    client = chromadb.PersistentClient(path=persist_directory)

    collection = client.get_or_create_collection(
        name="sectoriq_documents",
        metadata={"hnsw:space": "cosine"}
    )

    # Remove the previous version of this document, if present.
    collection.delete(
        where={"document_id": document_id}
    )

    if chunks:
        ids = [
            f"{document_id}_{metadata['chunk_index']}"
            for metadata in metadatas
        ]

        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

    print("Chunks stored successfully!")
    print("Total records in collection:", collection.count())

    return collection
