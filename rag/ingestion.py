
from pathlib import Path

from rag.pdf_loader import extract_pages_from_pdf
from rag.text_splitter import split_pages_into_chunks
from rag.embeddings import generate_embeddings
from rag.vector_store import store_chunks


def ingest_pdf(
    pdf_path: str,
    sector: str,
    publication_year: int,
    persist_directory: str = "data/chroma_db"
):
    """
    Ingest a PDF report into SectorIQ's vector database.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    document_id = pdf_path.stem.lower().replace(" ", "_")

    print(f"\nIngesting: {pdf_path.name}")

    # 1. Extract pages
    print("\nExtracting PDF text...")
    pages = extract_pages_from_pdf(str(pdf_path))

    if not pages:
        raise ValueError("No extractable text found in the PDF.")

    # 2. Split pages into chunks
    print("\nSplitting pages into chunks...")
    chunks = split_pages_into_chunks(pages)

    if not chunks:
        raise ValueError("No chunks were generated.")

    print("Total chunks:", len(chunks))

    # 3. Generate embeddings
    print("\nGenerating embeddings...")
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    # 4. Prepare metadata
    metadatas = []

    for chunk in chunks:
        metadatas.append({
            "document_id": document_id,
            "source": pdf_path.name,
            "sector": sector,
            "publication_year": publication_year,
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"]
        })

    # 5. Store in ChromaDB
    print("\nStoring chunks in ChromaDB...")

    collection = store_chunks(
        chunks=texts,
        embeddings=embeddings,
        document_id=document_id,
        metadatas=metadatas,
        persist_directory=persist_directory
    )

    print("\n===== INGESTION COMPLETE =====")
    print("Document:", pdf_path.name)
    print("Sector:", sector)
    print("Publication year:", publication_year)
    print("Chunks ingested:", len(chunks))
    print("Total records in database:", collection.count())

    return {
        "document_id": document_id,
        "filename": pdf_path.name,
        "sector": sector,
        "publication_year": publication_year,
        "chunks_ingested": len(chunks)
    }
