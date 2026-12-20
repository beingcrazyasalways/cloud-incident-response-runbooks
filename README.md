# Cloud Incident Response Runbooks

A practical cloud-support project by Suryansh Thakur: a tested incident classifier plus runbooks for the platforms used in real SMB deployments — Vercel, Neon Postgres, GitHub Pages, Resend and Upstash Redis.

## Why this exists
Cloud support is not only fixing the fault; it is proving which layer failed, limiting user impact, and handing over evidence that the next engineer can act on. This repo turns that workflow into code and checklists.

## What is included
- `incident_classifier.py` — classifies log/error text into DNS, TLS, database, auth, rate-limit, deployment or dependency incidents
- `test_incident_classifier.py` — unit tests
- `sample_logs.json` — fictional sample incidents for practice
- `RUNBOOKS.md` — first-response checks for Vercel, Neon, GitHub Pages, Resend and Upstash
- `POSTMORTEM-TEMPLATE.md` — blameless incident write-up template
- `ARCHITECTURE.md` — support workflow and evidence model

## Run the tests
```bash
python3 -m unittest test_incident_classifier.py
```

## Example
```python
from incident_classifier import classify_incident

print(classify_incident("Neon: remaining connection slots are reserved", impact="many users"))
```

## Support principles
- Impact first: who is affected, since when, and is data at risk?
- One layer at a time: DNS → TLS → edge/hosting → app → database → dependency.
- Evidence over vibes: timestamps, status codes, health checks, first error and recent changes.
- No secret values in tickets. Secret names and rotation times are enough.
