# Sample Queries and Expected Agent Capabilities

The following examples demonstrate the intended capabilities of the Universal Domain-Specific AI Agent.

## 1. Technical Explanation

**Query:**

What is an AI agent, and how does it work?

**Expected capability:**

Explain AI agents, their components, reasoning, tools, and execution cycle.

## 2. Web Research

**Query:**

Research the latest developments in large language models.

**Expected capability:**

Use the web_search tool to retrieve relevant technical information and summarize the findings.

## 3. Mathematical Analysis

**Query:**

Calculate the percentage increase from 800 to 1000.

**Expected capability:**

Use the calculate tool to compute the result.

**Expected result:**

25%

## 4. Combined Research and Calculation

**Query:**

Research AI agent adoption and calculate a percentage increase using figures I provide.

**Expected capability:**

Use web_search for research and calculate for mathematical analysis.

## 5. Session Persistence

**Query:**

Continue my previous research conversation.

**Expected capability:**

Restore conversation history when the existing session ID is supplied.

## 6. Governance Validation

**Test:**

Attempt to execute an unapproved tool.

**Expected capability:**

Reject the operation and record the blocked action in the audit log.

## 7. Spend Monitoring

**Test:**

Generate a usage report after an agent run.

**Expected capability:**

Record input tokens, output tokens, total tokens, and estimated cost.