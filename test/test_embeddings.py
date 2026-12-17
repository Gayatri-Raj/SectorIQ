from rag.embeddings import generate_embeddings

sample_texts = [
    "Electric vehicle sales are increasing globally.",
    "The global market for electric cars is expanding."
]

embeddings = generate_embeddings(sample_texts)

print("Number of embeddings:", len(embeddings))
print("Dimensions of first embedding:", len(embeddings[0]))
print("\nFirst embedding (first 10 values):")
print(embeddings[0][:10])