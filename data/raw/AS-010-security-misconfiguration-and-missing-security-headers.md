---
id: AS-010
title: Security Misconfiguration and Missing Security Headers
owasp_category: A05:2021 - Security Misconfiguration
cwe: CWE-693
severity: Low
source: OWASP Top 10 2021; OWASP Secure Headers Project (summary)
tags: headers, configuration, hsts, csp, hardening
---
# Security Misconfiguration and Missing Security Headers

Security misconfiguration includes default accounts, verbose error messages with stack traces, unnecessary features enabled, and missing HTTP security headers. Recommended headers: Content-Security-Policy to limit script sources, Strict-Transport-Security to enforce HTTPS, X-Content-Type-Options: nosniff, and frame protection via frame-ancestors in CSP or X-Frame-Options. Prevention also includes a repeatable hardening process for all environments, disabling debug mode in production, and generic error pages for users.
