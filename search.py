
from duckduckgo_search import DDGS
from config import MAX_SEARCH_RESULTS

def search_web(query: str):
    """Search the web using DuckDuckGo."""
    results = []
    with DDGS() as ddgs:
        for item in ddgs.text(query, max_results=MAX_SEARCH_RESULTS):
            results.append({
                "title": item.get("title", ""),
                "body": item.get("body", ""),
                "url": item.get("href", "")
            })
    return results
