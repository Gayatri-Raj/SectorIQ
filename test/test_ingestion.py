
from rag.ingestion import ingest_pdf


result = ingest_pdf(
    pdf_path="data/documents/GlobalEVOutlook2026.pdf",
    sector="Electric Vehicles",
    publication_year=2026
)

print("\n===== TEST RESULT =====")
print(result)
