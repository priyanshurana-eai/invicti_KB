# Title: Over-Reliance on RASP (Neglected Code Hygiene)

**Description:** Runtime Application Self-Protection (RASP) provides valuable in-app runtime defense. However, treating RASP as a crutch and failing to fix the underlying vulnerabilities in the source code leaves the application fundamentally brittle and susceptible to novel bypass techniques.

## Injection Point:
**Location:** Application Source Code
**Name:** Underlying Vulnerabilities (e.g., Injection Flaws)
**Payload:** Exploits designed to bypass specific RASP rulesets.

## Matching Criteria:
**Method:** Deep Source Code Analysis / DAST Testing
**Condition:** The organization implements RASP to block attacks but simultaneously stops prioritizing the remediation of the underlying root-cause vulnerabilities.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify applications protected by RASP where the vulnerability backlog has stagnated.
2. **Verification:** Temporarily disable the RASP module in a staging environment and run a DAST scan.
3. **Observation:** The application is riddled with critical vulnerabilities (e.g., SQLi, XSS) that rely entirely on the RASP layer to prevent exploitation.

## Generalization Pattern:
**Pattern:** Using runtime protection mechanisms as a permanent substitute for secure coding practices and root-cause vulnerability remediation.
