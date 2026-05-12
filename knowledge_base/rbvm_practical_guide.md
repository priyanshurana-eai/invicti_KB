# Title: CVSS-Driven Prioritization Failure (Lack of RBVM)

**Description:** Not all vulnerabilities pose the same risk. Relying strictly on static severity scores (CVSS) without considering runtime exploitability, exposure, and business context (Risk-Based Vulnerability Management) causes teams to waste resources on theoretical flaws while real risks are ignored.

## Injection Point:
**Location:** Vulnerability Prioritization Matrix
**Name:** Severity Scoring System
**Payload:** N/A (Risk Management Flaw)

## Matching Criteria:
**Method:** Remediation Prioritization Audit
**Condition:** Vulnerabilities are patched purely based on CVSS "High/Critical" labels without validating if the flaw is actually reachable or exploitable in the deployed environment.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the vulnerability remediation queue.
2. **Verification:** Check if high-severity flaws in unreachable internal admin panels are prioritized over medium-severity flaws in internet-facing APIs.
3. **Observation:** Remediation resources are misallocated, fixing non-exploitable CVSS "Criticals" while leaving actively exploitable lower-severity paths open.

## Generalization Pattern:
**Pattern:** Failing to integrate environmental context and proof of exploitability into vulnerability prioritization, leading to inefficient and dangerous remediation strategies.
