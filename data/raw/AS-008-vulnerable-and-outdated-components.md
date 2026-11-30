---
id: AS-008
title: Vulnerable and Outdated Components
owasp_category: A06:2021 - Vulnerable and Outdated Components
cwe: CWE-1104
severity: Medium
source: OWASP Top 10 2021; CWE-1104 (summary)
tags: dependencies, sca, supply-chain, patching
---
# Vulnerable and Outdated Components

Applications often depend on libraries and frameworks with known vulnerabilities. Attackers exploit public CVEs in outdated components. Prevention: maintain an inventory of components (SBOM), run software composition analysis (SCA) tools such as OWASP Dependency-Check, pip-audit, npm audit, or Dependabot in CI, remove unused dependencies, pin versions with lock files, and define an SLA for patching high-severity issues.
