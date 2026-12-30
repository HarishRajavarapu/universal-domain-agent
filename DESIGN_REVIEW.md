# Agent Architecture & Governance Review

**Project:** Universal Domain Agent  
**Repository:** https://github.com/HarishRajavarapu/universal-domain-agent  
**Review scope:** Current prototype architecture and recommended production improvements

## 1. Architecture

Universal Domain Agent is a tool-using AI research assistant designed for AI research and technical intelligence. It uses a modular architecture in which the agent core coordinates the AI provider, approved tools, session storage, governance policies, and cost monitoring.

The current implementation uses Groq as its AI provider, with `openai/gpt-oss-20b` as the configured model. The agent can use web search and calculator tools through a central tool registry.

**Architecture diagram**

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
    A --> M[Cost and Usage Monitor]
    A --> L[Audit Logging]
    S --> D[(JSON Session Storage)]
    M --> R[(Usage Reports)]
    L --> R
```

The modular design separates reasoning, tool execution, persistence, and governance. This makes individual components easier to test, maintain, and replace. The current system uses one agent core; specialized subagents are a possible future extension.

## 2. Session Management

The system assigns each conversation a unique session ID. The `SessionManager` stores conversation messages and usage information in individual JSON files under the `sessions/` directory.

The agent loads an existing session when its ID is provided and saves the updated conversation after a successful response. It also restores saved token and cost totals when a session is reopened. Failed requests restore the previous in-memory conversation state.

**Production improvements:** Replace local JSON storage with a database for concurrent access, add configurable session expiration, encrypt stored conversation data, and implement backup and recovery procedures. Access to sessions should be restricted to their authorized owners.

## 3. Skills and Reusability

The project includes a reusable research skill under `skills/research_skill/`. Its instructions are maintained in `SKILL.md`, while the skill implementation is kept separate from the main agent logic.

The tool registry provides a common execution interface for approved tools. This modular approach supports adding new capabilities without rewriting the agent core.

**Production improvements:** Define standard skill metadata, input/output schemas, versioning, and automated tests. Each skill should have documented permissions and clearly defined limits on the data and tools it can access.

## 4. Subagent Strategy

The current prototype uses a single agent rather than multiple independent subagents. This keeps execution straightforward and reduces coordination overhead.

For a larger production system, specialized subagents could be introduced for research, source verification, and report preparation. A central orchestrator would assign tasks, collect results, and validate the final response.

Subagents should receive only the permissions and context necessary for their assigned tasks. Their outputs should be checked before being combined. This strategy is proposed, not currently implemented.

## 5. Permission Model

The project uses an allowlist-based governance approach. The configured provider, model, and tool permissions restrict which capabilities the agent can use. The tool registry checks whether a requested tool is approved before executing it.

Unauthorized tool requests are blocked and recorded in the audit log. The current implementation supports approved web search and calculator tools.

**Production improvements:** Introduce role-based access control, user authentication, stronger tool argument validation, and least-privilege permissions. Sensitive actions should require explicit authorization. API credentials should be stored in a secrets manager rather than exposed in source code or logs.

## 6. Human Oversight

The current prototype does not implement an interactive human approval workflow for sensitive actions. Its existing governance controls block unauthorized tool execution and record audit events.

For production deployment, human approval should be required before consequential or irreversible operations, such as external submissions, financial transactions, or deletion of important data. Users should be able to review the proposed action, its arguments, and its expected impact before approving or rejecting it.

All approvals and rejections should be recorded for accountability.

## 7. Cost Management

The project includes a `CostTracker` and `BudgetGuard` to monitor token usage and estimated API costs. It supports configurable per-run and per-session spending limits.

Before provider requests, the agent estimates potential request costs and checks the configured budget. After a run, it records token usage, calculates estimated cost, and generates usage reports.

The current limits are configurable through environment settings, with defaults of **$0.01 per run** and **$0.05 per session**.

These are estimates based on configured pricing assumptions, not guaranteed provider billing limits. Production deployment should use verified provider pricing, reconcile estimates with actual usage, and enforce additional safeguards against unexpected spending.

## 8. Risk Analysis and Mitigation

| Risk | Mitigation |
|---|---|
| Prompt injection through external content | Treat retrieved content as untrusted, validate tool inputs, and restrict tool permissions. |
| Unauthorized tool execution | Maintain allowlists, apply least privilege, and audit blocked requests. |
| Exposure of API keys | Use environment-based secrets locally and a secrets manager in production. |
| Excessive API spending | Apply pre-request budget checks, usage tracking, and configurable limits. |
| Session data exposure | Restrict access, encrypt persistent data, and define retention policies. |
| Incorrect research results | Verify sources, distinguish evidence from generated conclusions, and retain source references. |
| Tool or provider failure | Add timeouts, bounded retries, error handling, and recovery monitoring. |

The design follows the principles of least privilege, accountability, transparency, and risk-based controls. Security and reliability should be evaluated continuously as the system gains new tools and capabilities.

## Conclusion

Universal Domain Agent provides a modular foundation for a governed AI research assistant. Its current implementation includes a central agent, Groq integration, approved tool execution, persistent sessions, audit logging, and estimated cost controls. The main production gaps are interactive human approval, specialized subagents, stronger identity and access management, secure database-backed persistence, and more comprehensive protection against untrusted inputs.

The recommended improvements provide a practical path from the current working prototype toward a more secure, scalable, and maintainable agent architecture.

## References

- [Anthropic Documentation](https://docs.anthropic.com/)
- [OWASP Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [AWS Well-Architected Machine Learning Lens](https://docs.aws.amazon.com/wellarchitected/latest/machine-learning-lens/welcome.html)
