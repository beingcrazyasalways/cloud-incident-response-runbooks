# Support workflow architecture

```text
User report / alert
  -> impact + scope
  -> classify symptom (DNS, TLS, hosting, app, DB, dependency)
  -> run layer-specific checks
  -> mitigate or escalate with evidence
  -> verify recovery with health checks
  -> postmortem and prevention action
```

## Evidence model
Every incident note should answer five questions:
1. What did the user see?
2. When did it start?
3. Which layer failed first?
4. What check proved that?
5. What changed to recover service?

## Why classification matters
A database connection error, a DNS NXDOMAIN and a rate-limit 429 can all look like “the site is down” to a user. Classification prevents random fixes, protects data, and routes the ticket to the right owner faster.
