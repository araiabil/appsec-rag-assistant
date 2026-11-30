---
id: AS-003
title: Broken Access Control and Insecure Direct Object References (IDOR)
owasp_category: A01:2021 - Broken Access Control
cwe: CWE-639
severity: High
source: OWASP Top 10 2021; CWE-639 (summary)
tags: access-control, idor, authorization, api
---
# Broken Access Control and Insecure Direct Object References (IDOR)

Broken access control means users can act outside their intended permissions. IDOR is a common form: the application uses a user-supplied identifier (for example /api/invoices/1234) to access an object without checking that the current user owns it. Attackers enumerate IDs to read other users' data. Prevention: enforce authorization on every request on the server side, check object ownership and not only the user's role, use indirect or unguessable identifiers in addition to (not instead of) authorization checks, and deny by default.
