
from pathlib import Path

from rag.ingestion import ingest_pdf


def ingest_pdf_folder(
    folder_path: str,
    document_metadata: dict
) -> dict:
    """
    Ingest all PDFs in a folder using supplied document metadata.

    document_metadata format:
    {
        "report.pdf": {
            "sector": "Energy",
            "publication_year": 2026
        }
    }
    """

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder}")

    pdf_files = sorted(folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found.")
        return {"successful": [], "failed": [], "skipped": []}

    successful = []
    failed = []
    skipped = []

    print(f"Found {len(pdf_files)} PDF file(s).")

    for pdf_path in pdf_files:
        filename = pdf_path.name

        metadata = document_metadata.get(filename)

        if metadata is None:
            print(f"\nSkipping {filename}: metadata not provided.")
            skipped.append(filename)
            continue

        try:
            result = ingest_pdf(
                pdf_path=str(pdf_path),
                sector=metadata["sector"],
                publication_year=int(metadata["publication_year"])
            )

            successful.append(result)

        except Exception as error:
            print(f"\nFailed to ingest {filename}: {error}")
            failed.append({
                "filename": filename,
                "error": str(error)
            })

    summary = {
        "successful": successful,
        "failed": failed,
        "skipped": skipped
    }

    print("\n===== BATCH INGESTION SUMMARY =====")
    print("Successful:", len(successful))
    print("Failed:", len(failed))
    print("Skipped:", len(skipped))

    return summary
