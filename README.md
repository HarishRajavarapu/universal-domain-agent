# Universal Domain-Specific AI Agent

An AI-powered research and technical intelligence agent designed to answer domain-specific questions, search the web, execute calculations, preserve conversation sessions, and enforce governance and spending limits.

## Project Overview

This project implements a domain-specific AI agent focused on Artificial Intelligence and technical research. It uses Groq as its current LLM provider and follows a modular architecture that separates the provider, agent, tools, sessions, governance, and spend controls.

## Features

- **AI-powered research:** Answers questions about AI, ML, LLMs, AI agents, and related technologies.
- **Web search:** Retrieves relevant information using DuckDuckGo.
- **Calculator tool:** Executes mathematical expressions safely.
- **Tool governance:** Restricts providers, models, and tools using allow-lists.
- **Session persistence:** Saves and restores conversation history across application restarts.
- **Spend controls:** Enforces configurable per-run and per-session cost limits.
- **Usage tracking:** Tracks input tokens, output tokens, and estimated API costs.
- **Audit logging:** Records tool execution attempts and results.
- **Reusable research skill:** Provides a reusable technical research capability.
- **Automated tests:** Includes tests for governance, sessions, spend controls, audit reports, and recovery.

## Technology Stack

- Python 3.12
- Groq API
- `openai/gpt-oss-20b`
- DuckDuckGo Search (`ddgs`)
- Pydantic
- python-dotenv
- Pytest

## Architecture

```text
Universal Domain-Specific AI Agent
│
├── agent/
│   ├── core.py
│   └── prompts.py
│
├── providers/
│   ├── base.py
│   ├── groq_provider.py
│   └── factory.py
│
├── tools/
│   ├── calculator.py
│   ├── web_search.py
│   └── registry.py
│
├── skills/
│   └── research_skill/
│       ├── skill.py
│       └── SKILL.md
│
├── sessions/
├── governance/
├── spend_controls/
├── metrics/
├── reports/
├── docs/
├── tests/
│
├── config.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd universal-domain-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Configure your Groq API key and model:

```env
AI_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

MAX_TOKENS=2000
MAX_TOOL_CALLS=5
TEMPERATURE=0.3

MAX_COST_PER_RUN=0.01
MAX_COST_PER_SESSION=0.05

SESSION_STORAGE=sessions
```

Obtain an API key from the Groq developer console:

https://console.groq.com/

**Never commit your `.env` file or expose your API key.**

### 5. Run the agent

```bash
python main.py
```

## Available Tools

| Tool | Description |
|---|---|
| `web_search` | Searches the web for technical information. |
| `calculate` | Evaluates mathematical expressions safely. |

The tool registry checks tool permissions before execution and records audit events.

## Example Queries

**Research query**

```text
Research recent developments in AI agents.
Summarize three important findings with sources.
```

**Calculator query**

```text
Use the calculate tool to evaluate:
(2400 * 15) / 100
```

**Session query**

```text
What did I ask you in our previous conversation?
```

## Governance and Security

The governance module maintains approved provider, model, and tool lists.

Current approved configuration:

- Provider: Groq
- Model: `openai/gpt-oss-20b`
- Tools: `web_search`, `calculate`

Unapproved providers, models, and tools are rejected.

## Session Management

The session manager stores conversation history and accumulated usage information in JSON files.

It supports:
- Creating and saving sessions.
- Restoring previous conversations.
- Restoring accumulated token and cost usage.
- Listing available sessions.
- Resetting conversation history and usage.

## Spend Controls and Metrics

The spend-control module tracks estimated API costs using configurable token pricing assumptions.

It supports:
- Maximum estimated cost per run.
- Maximum estimated cost per session.
- Token usage tracking.
- Usage report generation.
- Persistent session usage.

**Note:** Cost reports are estimates based on configured pricing assumptions, not official billing records. Verify current provider pricing before relying on the estimates.

## Audit and Usage Reports

Generated reports are stored locally:

- `reports/audit_log.json`
- `reports/latest_audit_report.json`
- `reports/latest_usage_report.json`

These files are generated during execution and are excluded from Git.

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The current test suite contains 17 automated tests covering governance, session persistence, spend controls, audit reporting, usage reporting, and agent error recovery.

## Documentation

Additional project documentation is available in `docs/`:

- `architecture.md`
- `governance.md`
- `sample_queries.md`
- `session_design.md`
- `spend_controls.md`

Reusable research skill documentation:

- `skills/research_skill/SKILL.md`

## Current Implementation Status and SDK Limitation

The current working implementation uses the Groq API through a modular provider interface.

The original assignment specifies the official Anthropic Claude Agent SDK for Python. The current Groq implementation does **not** satisfy that specific SDK requirement. An Anthropic provider adapter, official SDK integration, and SDK-specific hooks/callbacks still need to be implemented and tested when Anthropic API access is available.

This repository documents the current implementation transparently rather than claiming unsupported Claude SDK compliance.

## Future Improvements

- Implement the official Claude Agent SDK provider.
- Add SDK-based tool lifecycle hooks and callbacks.
- Expand the research skill with additional capabilities.
- Improve source verification and research quality.
- Add more domain-specific tools.

## License

For educational and project demonstration purposes.