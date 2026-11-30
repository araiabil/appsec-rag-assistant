---
id: AS-001
title: SQL Injection
owasp_category: A03:2021 - Injection
cwe: CWE-89
severity: High
source: OWASP Top 10 2021; CWE-89 (summary)
tags: injection, sql, database, input-validation
---
# SQL Injection

SQL injection happens when untrusted input is concatenated into a SQL query, so the attacker can change the query logic. Typical impact includes reading or modifying data, bypassing authentication, and in some databases executing OS commands. Prevention: use parameterized queries or prepared statements for all data values, use an ORM safely (avoid raw string building inside it), validate input against an allow-list where possible, and apply least privilege to the database account. Escaping alone is not a reliable defense.
