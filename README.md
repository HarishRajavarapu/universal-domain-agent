# Universal Domain-Specific AI Agent

An interactive AI research assistant for AI and technical topics. It can search the web, calculate values, save conversation sessions, and apply tool governance and estimated cost limits.

## Contents

- [Features](#features)
- [Quick start](#quick-start)
- [Configuration](#configuration)
- [How to use](#how-to-use)
- [Project structure](#project-structure)
- [Reports and tests](#reports-and-tests)
- [Documentation](#documentation)
- [Implementation status](#implementation-status)

## Features

| Capability | Description |
|---|---|
| Research | Uses the Groq API to answer technical questions. |
| Web search | Retrieves information through DuckDuckGo. |
| Calculator | Evaluates mathematical expressions safely. |
| Sessions | Saves and restores conversation history and usage. |
| Governance | Restricts providers, models, and tools to approved lists. |
| Spend controls | Enforces estimated per-run and per-session cost limits. |
| Audit and usage | Records tool activity and generates usage reports. |

## Quick start

### Requirements

- Python 3.12
- A Groq API key

### Install

```powershell
git clone https://github.com/HarishRajavarapu/universal-domain-agent.git
cd universal-domain-agent
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `GROQ_API_KEY` to your key. Get a key from the [Groq Console](https://console.groq.com/).

Start the agent:

```powershell
python main.py
```

## Configuration

The application loads settings from `.env`. The defaults below match `.env.example`.

| Variable | Default | Purpose |
|---|---|---|
| `AI_PROVIDER` | `groq` | Provider selection. |
| `GROQ_API_KEY` | (required) | API key for Groq. |
| `GROQ_MODEL` | `openai/gpt-oss-20b` | Model used by the provider. |
| `MAX_TOKENS` | `2000` | Maximum response tokens. |
| `MAX_TOOL_CALLS` | `5` | Maximum tool calls per request. |
| `TEMPERATURE` | `0.3` | Response variability. |
| `MAX_COST_PER_RUN` | `0.01` | Estimated run-cost limit in USD. |
| `MAX_COST_PER_SESSION` | `0.05` | Estimated session-cost limit in USD. |
| `SESSION_STORAGE` | `sessions` | Directory used for session data. |

Keep `.env` private; it contains credentials and should not be committed.

## How to use

On startup, choose an existing session ID to continue or press Enter to create a new session. Enter a question at the prompt. Type `exit` or `quit` to finish; the session is saved.

Available tools:

| Tool | Use |
|---|---|
| `web_search` | Search the web for technical information. |
| `calculate` | Perform a mathematical calculation. |

Example prompts:

```text
Research recent developments in AI agents and summarize three findings with sources.
```

```text
Use the calculate tool to evaluate (2400 * 15) / 100.
```

## Project structure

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

## Reports and tests

Usage and cost figures are estimates based on configured pricing assumptions, not official billing records. Verify provider pricing before relying on them.

Generated reports include:

- `reports/audit_log.json`
- `reports/latest_audit_report.json`
- `reports/latest_usage_report.json`

Run the test suite with:

```powershell
python -m pytest -v
```

## Documentation

- [Architecture](docs/architecture.md)
- [Governance](docs/governance.md)
- [Sample queries](docs/sample_queries.md)
- [Session design](docs/session_design.md)
- [Spend controls](docs/spend_controls.md)
- [Research skill](skills/research_skill/SKILL.md)

## Implementation status

The working provider is Groq. Claude settings exist, but the Claude provider and official Anthropic Claude Agent SDK integration are not implemented. Do not treat this project as satisfying requirements that specifically require that SDK.

## License

For educational and project demonstration purposes.
