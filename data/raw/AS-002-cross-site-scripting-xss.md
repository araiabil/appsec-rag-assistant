---
id: AS-002
title: Cross-Site Scripting (XSS)
owasp_category: A03:2021 - Injection
cwe: CWE-79
severity: High
source: OWASP Top 10 2021; CWE-79 (summary)
tags: xss, browser, output-encoding, javascript
---
# Cross-Site Scripting (XSS)

Cross-Site Scripting occurs when an application includes untrusted data in a web page without proper encoding, and the browser executes it as script. It can be reflected, stored, or DOM-based. Impact includes session theft, actions on behalf of the user, and content manipulation. Prevention: context-aware output encoding (HTML, attribute, JavaScript, URL), using frameworks that auto-escape by default and avoiding unsafe sinks such as innerHTML, a restrictive Content Security Policy, and HttpOnly cookies.
