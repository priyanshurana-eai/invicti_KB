# Title: Neglected Security Fundamentals (The Root of Breaches)

**Description:** While organizations worry about zero-days and exotic nation-state attacks, the vast majority of breaches stem from mundane, preventable failures: misconfigurations, unpatched known vulnerabilities, and weak credentials. Failing to master the basics leads to repeated, high-profile compromises.

## Injection Point:
**Location:** Fundamental Security Controls
**Name:** Configuration / Patch Management
**Payload:** Exploit kits targeting known 1-day vulnerabilities (N-days).

## Matching Criteria:
**Method:** Posture & Patch Management Audit
**Condition:** The organization invests heavily in advanced threat hunting but struggles to maintain a comprehensive asset inventory or patch critical externally facing systems within SLA.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the external attack surface for known vulnerable software versions.
2. **Verification:** Check the vulnerability management backlog for critical issues older than 30 days.
3. **Observation:** Critical systems are running outdated, vulnerable software because basic patch management processes are broken.

## Generalization Pattern:
**Pattern:** Over-indexing on advanced, exotic threat modeling while consistently failing to execute on basic security hygiene and fundamental vulnerability management.
