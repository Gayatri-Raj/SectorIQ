from rag.embeddings import generate_embeddings
from rag.vector_store import store_chunks

sample_texts = [
    "Electric vehicle sales are increasing",
    "The global market for electric vehicles is expanding"
]
embeddings = generate_embeddings(sample_texts)
collection = store_chunks(
    chunks = sample_texts,
    embeddings = embeddings,
    source_name = "test_document"
)
print('\nStored documents:')
print(collection.get(
    include = ['documents','metadatas']
))
