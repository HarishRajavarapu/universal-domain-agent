# Governance and Security Design

## 1. Overview

The governance layer controls which AI providers, models, and tools the agent is allowed to use.

## 2. Provider Allow-list

Currently approved provider:

- Groq

Other providers are rejected unless explicitly added to the policy.

## 3. Model Allow-list

Currently approved model:

- `openai/gpt-oss-20b`

Unapproved models cannot be initialized through the provider factory.

## 4. Tool Allow-list

Approved tools:

- `web_search`
- `calculate`

Tools outside this list are blocked.

## 5. Tool Execution Validation

Before execution, the Tool Registry:

1. Checks whether the requested tool is approved.
2. Checks whether the tool exists.
3. Executes the approved function.
4. Records the result in the audit log.

## 6. Audit Logging

Tool execution events are stored in:

`reports/audit_log.json`

Each event includes:

- Timestamp
- Tool name
- Execution status
- Error details, when applicable

## 7. Unauthorized Actions

Unauthorized tools are rejected with a `PermissionError`.

Blocked actions are recorded for later review.

## 8. Current Limitations

The current implementation uses an allow-list and automatic blocking. It does not yet provide interactive user approval for sensitive tool actions.

The official Claude Agent SDK hooks and callbacks are also pending integration.