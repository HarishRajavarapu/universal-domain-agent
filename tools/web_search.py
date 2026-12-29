
from ddgs import DDGS


def web_search(query: str, max_results: int = 5) -> dict:
    """Search the web for relevant research information."""

    if not query.strip():
        return {
            "success": False,
            "error": "Search query cannot be empty."
        }

    try:
        results = DDGS().text(
            query,
            max_results=max_results
        )

        formatted_results = []

        for item in results:
            formatted_results.append({
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", "")
            })

        return {
            "success": True,
            "query": query,
            "results_count": len(formatted_results),
            "results": formatted_results
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }

