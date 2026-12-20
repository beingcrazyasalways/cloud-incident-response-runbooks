"""Classify cloud support incidents from error/log text.

The classifier is intentionally transparent: every category has visible
keywords and a next check, so a support engineer can explain the triage.
"""
from __future__ import annotations

CATEGORIES = [
    {
        "name": "dns",
        "keywords": ["nxdomain", "dns", "name or service not known", "could not resolve", "cname"],
        "next_check": "Resolve the hostname, compare A/AAAA/CNAME with the expected target, and check TTL/recent DNS changes.",
    },
    {
        "name": "tls",
        "keywords": ["ssl", "tls", "certificate", "handshake", "cert expired"],
        "next_check": "Check certificate expiry, hostname match, HTTPS listener/binding and redirect rules.",
    },
    {
        "name": "database",
        "keywords": ["postgres", "neon", "connection slots", "could not connect", "database is locked", "deadlock"],
        "next_check": "Check database health, connection saturation, credentials/env name, network rules and long-running queries.",
    },
    {
        "name": "auth",
        "keywords": ["401", "403", "unauthorized", "forbidden", "invalid token", "session expired"],
        "next_check": "Confirm identity, role/permission, token expiry and whether the failure is one user or all users.",
    },
    {
        "name": "rate-limit",
        "keywords": ["429", "rate limit", "too many requests", "quota exceeded", "throttled"],
        "next_check": "Identify the limiting layer, affected route/user, retry behaviour and whether backoff is implemented.",
    },
    {
        "name": "deployment",
        "keywords": ["build failed", "deployment failed", "module not found", "env var", "environment variable"],
        "next_check": "Read the first build/runtime error, compare env var names with the target environment, and check the last successful deploy.",
    },
    {
        "name": "dependency",
        "keywords": ["resend", "upstash", "gemini", "timeout", "502", "503", "upstream"],
        "next_check": "Check the dependency health/status, timeout settings, fallback behaviour and whether retries are amplifying the fault.",
    },
]


def classify_incident(text: str, impact: str = "unknown") -> dict[str, str]:
    lowered = text.lower()
    for category in CATEGORIES:
        if any(keyword in lowered for keyword in category["keywords"]):
            return {
                "category": category["name"],
                "severity": severity(impact),
                "next_check": category["next_check"],
            }
    return {
        "category": "unknown",
        "severity": severity(impact),
        "next_check": "Capture exact error, timestamp, affected users, recent changes and one successful comparison case.",
    }


def severity(impact: str) -> str:
    value = impact.lower().strip()
    if value in {"all users", "production down", "data loss", "payments blocked"}:
        return "P1"
    if value in {"many users", "degraded", "partial outage"}:
        return "P2"
    if value in {"single user", "workaround available", "cosmetic"}:
        return "P3"
    return "P2"


def ticket_summary(text: str, impact: str = "unknown") -> str:
    result = classify_incident(text, impact)
    return (
        f"[{result['severity']}] category={result['category']} impact={impact}. "
        f"Next check: {result['next_check']}"
    )
