
from rag.batch_ingestion import ingest_pdf_folder

document_metadata = {
    "GlobalEVOutlook2026.pdf": {
        "sector": "Automotive & Mobility",
        "publication_year": 2026
    }
}

result = ingest_pdf_folder(
    folder_path="data/documents",
    document_metadata=document_metadata
)

print("\nFinal result:")
print(result)
