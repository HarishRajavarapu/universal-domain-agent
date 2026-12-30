# Universal Domain Agent

A modular, tool-using AI research assistant built with Python and Groq. The project demonstrates agent orchestration, reusable skills, governed tool execution, persistent sessions, audit logging, and estimated API cost controls.

## Project Overview

Universal Domain Agent accepts research questions, uses an AI model to reason about tasks, and invokes approved tools when needed. It is designed as an extensible prototype for exploring practical AI agent architecture and governance.

**Current provider:** Groq
**Configured model:** `openai/gpt-oss-20b`
**Language:** Python 3.12

## Features

| Capability | Description |
|---|---|
| AI research | Generates research responses through Groq. |
| Web search | Retrieves information using DuckDuckGo. |
| Calculator | Evaluates mathematical expressions safely. |
| Agent orchestration | Coordinates model requests and tool execution. |
| Reusable skills | Provides a modular research skill. |
| Session management | Saves and restores conversation history and usage. |
| Governance | Restricts providers, models, and tools to approved lists. |
| Audit logging | Records tool execution and blocked actions. |
| Spend controls | Applies estimated per-run and per-session cost limits. |
| Usage reporting | Tracks tokens and generates usage reports. |

## Architecture

The agent core coordinates the provider, governance policy, tool registry, session manager, and monitoring components.

```mermaid
flowchart TD
    U[User] --> A[Agent Core]
    A --> G[Governance Policy]
    G --> P[Groq Provider]
    P --> A
    A --> T[Tool Registry]
    T --> W[Web Search]
    T --> C[Calculator]
    W --> T
    C --> T
    T --> A
    A --> S[Session Manager]
    S --> D[(JSON Session Storage)]
    A --> M[Cost and Usage Monitor]
    M --> R[(Usage Reports)]
    A --> L[Audit Logging]
    L --> R
```

## Quick Start

### Requirements

- Python 3.12
- Groq API key
- Git

### Installation

```powershell
git clone https://github.com/HarishRajavarapu/universal-domain-agent.git
cd universal-domain-agent

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from the [Groq Console](https://console.groq.com/).

### Run the application

```powershell
python main.py
```

## Configuration

Settings are loaded from `.env`.

| Variable | Default | Purpose |
|---|---|---|
| `AI_PROVIDER` | `groq` | Provider selection. |
| `GROQ_API_KEY` | Required | Groq API credential. |
| `GROQ_MODEL` | `openai/gpt-oss-20b` | Configured model. |
| `MAX_TOKENS` | `2000` | Maximum response tokens. |
| `MAX_TOOL_CALLS` | `5` | Maximum tool calls per request. |
| `TEMPERATURE` | `0.3` | Response variability. |
| `MAX_COST_PER_RUN` | `0.01` | Estimated run-cost limit in USD. |
| `MAX_COST_PER_SESSION` | `0.05` | Estimated session-cost limit in USD. |
| `SESSION_STORAGE` | `sessions` | Session storage directory. |

Keep `.env` private. Never commit API keys or credentials.

## Available Tools

| Tool | Description |
|---|---|
| `web_search` | Searches for technical and research information. |
| `calculate` | Performs mathematical calculations. |

Example research prompt:

```text
Research recent developments in AI agents and summarize three findings with sources.
```

Example calculation prompt:

```text
Calculate (2400 * 15) / 100.
```

## Session Management

Each conversation receives a unique session ID. Conversation messages and usage information are persisted in JSON files.

- Continue a conversation using an existing session ID.
- Start a new conversation by creating a new session.
- Enter `exit` or `quit` to finish.

## Governance and Security

The prototype includes:

- Provider, model, and tool allowlists.
- Centralized tool execution through a registry.
- Blocking of unauthorized tool requests.
- Audit logging of tool execution events.
- Configurable tool-call limits.
- Estimated per-run and per-session spending controls.

**Current limitations:** Interactive human approval, specialized subagents, production-grade role-based access control, and database-backed encrypted session storage are not implemented. See the design review for proposed improvements.

## Cost Monitoring

The `CostTracker` records input tokens, output tokens, total usage, and estimated API costs.

The `BudgetGuard` checks configured limits before provider requests and after usage is calculated.

Cost figures are estimates based on configured pricing assumptions. They are not official provider billing records or guaranteed hard spending limits.

## Testing

Run the automated tests from the project root:

```powershell
python -m pytest -v
```

The current verified test result is **17 passed**.

## Project Structure

| Directory or file | Purpose |
|---|---|
| `agent/` | Agent orchestration and prompts. |
| `providers/` | AI provider interface and implementations. |
| `tools/` | Calculator, web search, and tool registry. |
| `skills/` | Reusable research skill. |
| `sessions/` | Persisted conversation sessions. |
| `governance/` | Provider, model, and tool policies. |
| `spend_controls/` | Budget checks and cost tracking. |
| `metrics/` | Usage reporting. |
| `reports/` | Audit and usage reports. |
| `tests/` | Automated test suite. |
| `docs/` | Architecture and feature documentation. |
| `DESIGN_REVIEW.md` | Agent architecture and governance assessment. |

## Documentation

- [Agent Architecture & Governance Review](DESIGN_REVIEW.md)
- [System Architecture](docs/architecture.md)
- [Governance Policies](docs/governance.md)
- [Sample Queries](docs/sample_queries.md)
- [Session Design](docs/session_design.md)
- [Spend Controls](docs/spend_controls.md)
- [Research Skill](skills/research_skill/SKILL.md)

## Project Status

This is an educational and demonstration prototype. Groq is the working AI provider. Production features described as recommendations in `DESIGN_REVIEW.md` are not claimed as implemented.

## References

- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Anthropic Documentation](https://docs.anthropic.com/)
- [AWS Well-Architected Machine Learning Lens](https://docs.aws.amazon.com/wellarchitected/latest/machine-learning-lens/welcome.html)

## License

For educational and project demonstration purposes.
