---
id: AS-005
title: Identification and Authentication Failures
owasp_category: A07:2021 - Identification and Authentication Failures
cwe: CWE-307
severity: Medium
source: OWASP Top 10 2021; CWE-307 (summary)
tags: authentication, brute-force, mfa, session
---
# Identification and Authentication Failures

Authentication weaknesses include no protection against brute force or credential stuffing, weak or default credentials, missing multi-factor authentication for sensitive actions, predictable or long-lived session identifiers, and exposing session IDs in URLs. Prevention: rate limit and lock out login attempts with backoff, enforce MFA for privileged accounts, regenerate session IDs after login, set session timeouts, and use a vetted identity provider or framework instead of custom authentication code.
