
from tools.web_search import web_search


class ResearchSkill:
    """Reusable skill for AI and technical research."""

    name = "technical_research"

    description = (
        "Search the web for AI, Machine Learning, "
        "LLMs, and technical information."
    )

    def execute(self, query: str) -> dict:
        """Execute a technical research query."""

        result = web_search(
            query=query,
            max_results=5
        )

        return result
