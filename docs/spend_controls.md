# Spend Controls and Cost Monitoring

## 1. Overview

Universal Domain Agent includes spending controls to monitor estimated API costs and reduce excessive usage.

The implementation uses a CostTracker and BudgetGuard.

## 2. Token Tracking

The CostTracker records:

- Input tokens.
- Output tokens.
- Total tokens.
- Estimated API cost.

Usage information is restored from saved session data when an existing session is reopened.

## 3. Cost Calculation

The current illustrative pricing configuration is:

- Input: $0.10 per million tokens.
- Output: $0.50 per million tokens.

Formula:

Input Cost = (Input Tokens / 1,000,000) × Input Rate

Output Cost = (Output Tokens / 1,000,000) × Output Rate

Total Cost = Input Cost + Output Cost

These are example configuration values. They must be verified against current Groq pricing before reporting actual expenditure.

## 4. Budget Limits

The current configuration defines:

- Maximum cost per run: $0.01.
- Maximum cost per session: $0.05.

These values can be configured through environment settings.

## 5. Budget Validation

The BudgetGuard performs budget checks at multiple stages:

1. Checks the existing session budget before processing a request.
2. Estimates the potential cost of a provider request.
3. Checks the estimated request cost against configured limits before sending the request.
4. Records token usage after provider execution.
5. Checks the calculated run and session costs against the configured limits.

If a limit is reached, the agent raises a `PermissionError`.

## 6. Usage Reports

Usage reports are generated in:

`reports/latest_usage_report.json`

They contain token counts and estimated costs.

## 7. Persistence

The CostTracker maintains usage totals during execution.

The agent saves usage information with the session and restores it when the same session is reopened.

## 8. Limitations and Future Improvements

Cost calculations are estimates based on configured pricing assumptions. They are not guaranteed provider billing limits.

A provider request may incur charges even if the post-request budget check subsequently rejects the run.

Recommended improvements include:

- Verify pricing against the provider's current rates.
- Reconcile estimated costs with actual billing information.
- Add alerts when spending approaches configured limits.
- Monitor cumulative usage across sessions.
- Add stronger controls for concurrent requests.
