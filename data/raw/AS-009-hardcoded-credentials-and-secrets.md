---
id: AS-009
title: Hardcoded Credentials and Secrets
owasp_category: A07:2021 - Identification and Authentication Failures
cwe: CWE-798
severity: High
source: CWE-798 (summary); OWASP Secrets Management Cheat Sheet (summary)
tags: secrets, credentials, api-keys, git
---
# Hardcoded Credentials and Secrets

Hardcoded credentials, API keys, or tokens in source code or configuration files can be extracted by anyone with repository access, and they often end up in version history even after deletion. Prevention: load secrets from environment variables or a secrets manager (for example HashiCorp Vault or a cloud KMS-backed store), add secret scanning to pre-commit hooks and CI (for example gitleaks or truffleHog), rotate any secret that was exposed, and keep .env files out of version control.
