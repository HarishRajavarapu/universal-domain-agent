# Spend Controls and Cost Monitoring

## 1. Overview

The agent includes spending controls to monitor estimated API costs and prevent excessive usage.

## 2. Token Tracking

The CostTracker records:

- Input tokens
- Output tokens
- Total tokens
- Estimated API cost

## 3. Cost Calculation

The current illustrative pricing configuration is:

- Input: $0.10 per million tokens
- Output: $0.50 per million tokens

Formula:

Input Cost = (Input Tokens / 1,000,000) × Input Rate

Output Cost = (Output Tokens / 1,000,000) × Output Rate

Total Cost = Input Cost + Output Cost

These rates are example configuration values and must be verified against current Groq pricing before reporting actual expenditure.

## 4. Budget Limits

The current configuration defines:

- Maximum cost per run: $0.01
- Maximum cost per session: $0.05

## 5. Budget Validation

The BudgetGuard checks whether estimated costs exceed configured limits.

If a limit is reached, the agent raises a `PermissionError`.

## 6. Usage Reports

Usage reports are generated in:

`reports/latest_usage_report.json`

They contain token counts and estimated costs.

## 7. Current Limitations

Session cost totals are currently maintained in memory and are not persisted across application restarts.

The current implementation checks actual estimated cost after model requests, so it does not guarantee that an API request will be prevented before exceeding its budget.