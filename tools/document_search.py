import json

from langchain_core.tools import tool


@tool
def search_documents(
    query: str,
    sector: str = "",
    publication_year: int = 0
) -> str:
    """
    Search SectorIQ's internal PDF knowledge base when the local
    ChromaDB and embedding model are available.
    """
    try:
        # Import the local vector database and embedding stack only when
        # this tool is actually called. They are intentionally excluded
        # from the lightweight serverless API deployment.
        from rag.retriever import retrieve_documents

        results = retrieve_documents(
            query=query,
            n_results=5,
            sector=sector if sector else None,
            publication_year=publication_year if publication_year > 0 else None,
            context_window=1
        )

        if not results:
            return json.dumps({
                "status": "no_results",
                "message": "No relevant document evidence found."
            }, indent=2)

        evidence = []
        for result in results:
            evidence.append({
                "source": result["source"],
                "document_id": result["document_id"],
                "sector": result["sector"],
                "publication_year": result["publication_year"],
                "page": result["page_number"],
                "chunk_index": result["chunk_index"],
                "retrieval_type": (
                    "direct_match" if result["is_match"]
                    else "neighbouring_context"
                ),
                "similarity_distance": result["distance"],
                "content": result["text"]
            })

        return json.dumps({
            "status": "success",
            "query": query,
            "evidence_count": len(evidence),
            "instructions": (
                "Use this evidence to answer the research question. "
                "Cite document names and page numbers. Do not invent "
                "facts absent from the evidence."
            ),
            "evidence": evidence
        }, indent=2, ensure_ascii=False)

    except ImportError:
        return json.dumps({
            "status": "unavailable",
            "message": (
                "Internal document retrieval is not enabled in this "
                "serverless deployment. Continue with web research and "
                "clearly state when internal document evidence is unavailable."
            )
        }, indent=2, ensure_ascii=False)
    except Exception as error:
        return json.dumps({
            "status": "error",
            "message": str(error)
        }, indent=2, ensure_ascii=False)
