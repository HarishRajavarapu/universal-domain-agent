# Technical Research Skill

## Name
`technical_research`

## Purpose
A reusable research skill for gathering information about Artificial Intelligence and related technical topics.

## Supported Topics
- Artificial Intelligence (AI)
- Machine Learning (ML)
- Deep Learning (DL)
- Large Language Models (LLMs)
- AI Agents and Agentic Workflows
- Generative AI and RAG
- AI tools, frameworks, and technical developments

## Capabilities
1. Accepts a technical research query.
2. Searches the web using DuckDuckGo.
3. Returns up to five search results.
4. Provides result titles, URLs, and snippets.
5. Reports success or failure in a structured response.

## Implementation
The skill is implemented in `skill.py` using the reusable `ResearchSkill` class and the `web_search` tool.

## Usage

```python
from skills.research_skill.skill import ResearchSkill

skill = ResearchSkill()

result = skill.execute(
    "Recent developments in AI agents"
)

print(result)
```

## Input
A non-empty research query as a string.

## Output
A dictionary containing:
- `success`: Whether the search succeeded.
- `query`: The original search query.
- `results_count`: Number of results returned.
- `results`: Search result titles, URLs, and snippets.

## Limitations
Search results are external information and should be checked against their original sources before being used as verified facts.