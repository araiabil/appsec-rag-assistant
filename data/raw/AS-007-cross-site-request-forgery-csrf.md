---
id: AS-007
title: Cross-Site Request Forgery (CSRF)
owasp_category: A01:2021 - Broken Access Control
cwe: CWE-352
severity: Medium
source: OWASP Top 10 2021; CWE-352 (summary)
tags: csrf, cookies, session, state-changing
---
# Cross-Site Request Forgery (CSRF)

CSRF tricks a logged-in user's browser into sending a state-changing request to a site where the user is authenticated, for example a money transfer triggered from a malicious page. Prevention: use anti-CSRF tokens tied to the session for state-changing requests, set SameSite cookie attributes (Lax or Strict), require re-authentication for critical actions, and verify the Origin or Referer header. Many modern frameworks provide CSRF protection that should be kept enabled.
