---
id: AS-006
title: Server-Side Request Forgery (SSRF)
owasp_category: A10:2021 - Server-Side Request Forgery
cwe: CWE-918
severity: High
source: OWASP Top 10 2021; CWE-918 (summary)
tags: ssrf, network, cloud-metadata, url-validation
---
# Server-Side Request Forgery (SSRF)

SSRF happens when the server fetches a URL supplied by the user without validation, letting the attacker reach internal services, localhost, or cloud metadata endpoints such as 169.254.169.254. Impact can include credential theft from cloud metadata and access to internal admin panels. Prevention: allow-list destination hosts and schemes, resolve DNS and block private, loopback, and link-local IP ranges (also after redirects), disable unneeded URL schemes, enforce network segmentation, and require IMDSv2 or equivalent on cloud instances.
