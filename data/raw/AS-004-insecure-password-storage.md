---
id: AS-004
title: Insecure Password Storage
owasp_category: A02:2021 - Cryptographic Failures
cwe: CWE-916
severity: High
source: OWASP Top 10 2021; OWASP Password Storage Cheat Sheet (summary)
tags: passwords, hashing, cryptography, storage
---
# Insecure Password Storage

Storing passwords in plain text, with reversible encryption, or with fast unsalted hashes (MD5, SHA-1, plain SHA-256) allows attackers to recover passwords after a database leak. Recommended practice: hash passwords with a slow, memory-hard or adaptive algorithm such as Argon2id (preferred), scrypt, bcrypt, or PBKDF2 with a high iteration count; use a unique random salt per password (handled automatically by these libraries); never log or return password hashes or plain passwords.
