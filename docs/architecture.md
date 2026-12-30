# Universal Domain Agent

## System Architecture

### 1. Project Overview

Universal Domain Agent is a modular AI research assistant designed for AI research and technical intelligence.

It uses a central agent core, a configurable AI provider, approved tools, reusable research skills, persistent sessions, governance policies, and spending controls.

The current implementation uses Groq with the configured `openai/gpt-oss-20b` model.

### 2. Architecture Diagram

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

### 3. Architecture Components

| Component | Responsibility |
|---|---|
| Agent Core | Coordinates user requests, provider responses, and tool execution. |
| Provider Layer | Connects the agent to the Groq API. |
| Tool Registry | Validates and executes approved tools. |
| Research Skill | Provides reusable technical research functionality. |
| Session Manager | Saves and restores conversation history and usage information. |
| Governance Policy | Restricts approved providers, models, and tools. |
| Spend Controls | Tracks token usage and estimated API costs. |
| Metrics | Generates usage reports. |
| Audit Logging | Records tool execution events and blocked actions. |

### 4. Available Tools

1. `web_search` – Searches the web for technical information.
2. `calculate` – Performs mathematical calculations.

Tools are accessed through the centralized tool registry rather than being executed directly by the agent.

### 5. Request Execution Flow

1. The user submits a research question.
2. The agent loads the requested conversation session.
3. The governance layer validates the configured provider and model.
4. The agent estimates the potential request cost and checks the configured budget.
5. The Groq provider processes the request.
6. The model may request an approved tool.
7. The tool registry checks the requested tool and executes it.
8. Tool results are returned to the model for further processing.
9. The agent generates the final response.
10. Token usage and estimated costs are recorded.
11. Conversation history and usage information are saved.
12. Tool execution events are recorded in the audit log.

### 6. Security and Governance

The prototype implements the following controls:

- Provider and model allowlists.
- Approved tool execution through a centralized registry.
- Blocking of unauthorized tool requests.
- Audit logging of tool execution and blocked actions.
- Configurable maximum tool calls.
- Estimated per-run and per-session spending limits.
- API credentials loaded through environment configuration.

These controls provide a foundation for governed tool execution.

### 7. Session and Data Persistence

Conversation messages and usage information are stored in individual JSON session files under the `sessions/` directory.

Audit events and generated usage reports use the `reports/` directory.

The `.gitignore` file excludes private environment files, local session data, generated reports, and Python cache files from version control.

The current JSON-based storage is intended for a local prototype rather than concurrent production deployment.

### 8. Cost and Usage Monitoring

The `CostTracker` records input tokens, output tokens, total tokens, and estimated API costs.

The `BudgetGuard` checks estimated costs before provider requests and checks calculated usage against configured limits after execution.

Cost figures depend on configured pricing assumptions and should not be treated as official provider billing records.

### 9. Current Implementation and Limitations

**Implemented:**

- Groq provider integration.
- Centralized agent orchestration.
- Web search and calculator tools.
- Tool registry and governance checks.
- Reusable research skill.
- Persistent JSON sessions and usage information.
- Audit logging.
- Token tracking and estimated spending controls.
- Automated tests.

**Recommended future improvements:**

- Specialized subagents coordinated by an orchestrator.
- Interactive human approval for sensitive operations.
- Role-based access control and stronger authentication.
- Encrypted database-backed session storage.
- Session expiration and retention policies.
- Stronger prompt-injection and untrusted-content defenses.
- Production monitoring, timeouts, and bounded retry policies.

These improvements are proposed extensions and are not claimed as existing functionality.

### 10. Design Rationale

The modular architecture separates model interaction, tool execution, session management, governance, and cost monitoring.

This separation improves maintainability and makes individual components easier to test and extend. Centralized tool execution provides a consistent location for permission checks and audit records.

The design prioritizes controlled tool access, visibility into usage, and a practical path toward more advanced agent capabilities.

For a complete assessment of architecture decisions, risks, and governance recommendations, see [DESIGN_REVIEW.md](../DESIGN_REVIEW.md).
