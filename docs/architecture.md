# Universal Domain-Specific AI Agent
## System Architecture

### 1. Project Overview

The Universal Domain-Specific AI Agent is an AI-powered research assistant designed for AI Research and Technical Intelligence.

It uses a configurable AI provider, approved tools, reusable research skills, persistent sessions, governance policies, and spending controls.

### 2. Architecture Components

- **Agent Core:** Coordinates user requests, model responses, and tool execution.
- **Provider Layer:** Connects the agent to supported AI providers. The current implementation uses Groq.
- **Tool Registry:** Registers and executes approved tools.
- **Research Skill:** Provides reusable technical research functionality.
- **Session Manager:** Saves and restores conversation history.
- **Governance:** Controls approved providers, models, and tools.
- **Spend Controls:** Tracks token usage and estimated API costs.
- **Metrics:** Generates usage reports.
- **Audit Logging:** Records tool execution and blocked actions.

### 3. Available Tools

1. `web_search` – Searches the web for technical information.
2. `calculate` – Performs safe mathematical calculations.

### 4. Request Flow

1. The user submits a research question.
2. The agent loads the conversation session.
3. Governance validates the configured provider and model.
4. The AI provider processes the request.
5. The model may request an approved tool.
6. The Tool Registry validates and executes the tool.
7. Tool results are returned to the model.
8. The agent generates the final response.
9. Token usage and estimated costs are recorded.
10. Conversation history and audit information are persisted.

### 5. Security and Governance

- Only approved providers and models are permitted.
- Only approved tools can execute.
- Unauthorized tool requests are blocked.
- Tool actions are recorded in an audit log.
- Per-run and per-session spending limits are configured.

### 6. Persistence

Conversation messages are stored as JSON files in the `sessions` directory.

Tool audit records and generated reports are stored in the `reports` directory.

### 7. Current Implementation Status

The current working implementation uses Groq.

The original assignment requires the official Anthropic Claude Agent SDK. That integration remains a future implementation and must be completed before claiming full compliance with that specific requirement.