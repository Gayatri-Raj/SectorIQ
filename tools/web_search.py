
import json
from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain_core.tools import tool

load_dotenv()

tavily_search = TavilySearch(max_results=5)

@tool
def search_web(query: str) -> str:
    """
    Search the web for current information about industries,
    companies, markets, technologies, and business developments.

    Args:
        query: The search query.

    Returns:
        Search results containing titles, URLs, content and dates.
    """

    results = tavily_search.invoke({"query": query})

    return json.dumps(results, indent=2, ensure_ascii=False)
