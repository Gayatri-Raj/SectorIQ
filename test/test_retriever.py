
from rag.retriever import retrieve_documents


query = "What factors are driving electric vehicle adoption globally?"

results = retrieve_documents(
    query=query,
    n_results=5,
    sector="Automotive & Mobility"
)

print("\n===== RETRIEVAL RESULTS =====")
print("Query:", query)
print("Results found:", len(results))

for index, result in enumerate(results, start=1):
    print(f"\n--- Result {index} ---")
    print("Source:", result["source"])
    print("Sector:", result["sector"])
    print("Year:", result["publication_year"])
    print("Page:", result["page_number"])
    print("Distance:", round(result["distance"], 4))
    print("Content:")
    print(result["text"][:500])
