from rag.pdf_loader import extract_text_from_pdf
from rag.text_splitter import split_text
from rag.embeddings import generate_embeddings
from rag.vector_store import store_chunks

pdf_path = 'data/documents/GlobalEVOutlook2026.pdf'

source_name = 'GlobalEVOutlook2026'

print('Extracting PDF text...')
text = extract_text_from_pdf(pdf_path)

print('\nSplitting text...')
chunks = split_text(text)
print('Total chunks:',len(chunks))

print('\nGenerating embeddings...')
embeddings = generate_embeddings(chunks)
print('Total embeddings:',len(embeddings))

print('\nStoring everything in ChromaDB...')
collection = store_chunks(
    chunks = chunks,
    embeddings = embeddings,
    source_name = source_name
)

print("\n===== RAG Ingestion complete =====")
print("Total stored documents:",collection.count())