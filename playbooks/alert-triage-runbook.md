# Alert Triage Runbook

## Analyst Flow

1. Confirm alert name, source, time, user, host, and severity.
2. Pull raw events behind the alert.
3. Check whether the activity matches a known business process.
4. Pivot by user, host, source IP, process, and destination.
5. Identify impact: blocked, attempted, successful, or unknown.
6. Decide: close, tune, monitor, escalate, or contain.
7. Write a short analyst note with evidence and next action.

## Quality Bar

- Every alert should answer: who, what, when, where, why it matters, and what to do next.
- Every high severity alert should have containment guidance.
- Every noisy alert should have documented tuning options.

