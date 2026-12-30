# Governance and Security Design

## 1. Overview

The governance layer controls which AI providers, models, and tools the Universal Domain Agent is permitted to use.

The project follows an allowlist-based security approach. A centralized tool registry validates requested tool execution and records audit events.

## 2. Provider Allowlist

Currently approved provider:

- Groq

Other providers are rejected unless explicitly added to the governance policy and supported by the provider configuration.

## 3. Model Allowlist

Currently approved model:

- `openai/gpt-oss-20b`

Unapproved models cannot be initialized through the provider factory.

## 4. Tool Allowlist

Approved tools:

- `web_search`
- `calculate`

Tools outside the approved list are blocked.

## 5. Tool Execution Validation

Before executing a requested tool, the Tool Registry:

1. Checks whether the requested tool is approved.
2. Checks whether the tool exists in the registry.
3. Executes the approved function.
4. Records the execution result in the audit log.

This centralized approach provides a consistent location for tool permission checks.

## 6. Audit Logging

Tool execution events are recorded in:

`reports/audit_log.json`

Audit events include:

- Timestamp
- Tool name
- Execution status
- Error details, when applicable

The audit log helps identify successful operations, blocked requests, and execution failures.

## 7. Unauthorized Actions

Unauthorized tool requests are rejected with a `PermissionError`.

Blocked actions are recorded for later review. This prevents tools outside the configured allowlist from being executed through the registry.

## 8. Spending Controls

The project includes configurable spending controls:

- Maximum estimated cost per run.
- Maximum estimated cost per session.
- Pre-request estimated cost checks.
- Post-request usage and cost recording.

These controls help reduce unexpected API usage. Estimated costs are not guaranteed provider billing limits.

## 9. Security Principles

The design follows these principles:

- **Least privilege:** Expose only approved tools.
- **Centralized validation:** Route tool execution through the registry.
- **Accountability:** Record tool execution and blocked requests.
- **Configuration security:** Keep API credentials outside source code.
- **Cost awareness:** Monitor usage and apply configurable budgets.

## 10. Current Limitations and Future Improvements

The current prototype uses automatic allowlist-based blocking. It does not yet implement interactive human approval for sensitive actions.

Other recommended improvements include:

- Role-based access control and user authentication.
- Stronger tool argument and output validation.
- Interactive approval for consequential actions.
- Encrypted database-backed session storage.
- Protection against prompt injection and untrusted external content.
- Secure audit retention and monitoring.

These are proposed production improvements, not currently implemented features.

## Conclusion

The current governance implementation provides a foundation for controlled AI tool execution through provider, model, and tool allowlists, centralized validation, audit logging, and spending controls.

Future improvements should strengthen identity management, human oversight, data protection, and defenses against untrusted inputs.
