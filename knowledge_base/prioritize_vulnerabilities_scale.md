# Title: Prioritization Paralysis at Enterprise Scale

**Description:** At enterprise scale, vulnerability backlogs grow exponentially faster than remediation capacity. Prioritizing solely based on static severity (CVSS) fails. Without proof-backed vulnerability management and ASPM incorporating exploitability and business context, teams suffer from prioritization paralysis.

## Injection Point:
**Location:** Enterprise Vulnerability Backlog
**Name:** Unmanageable Volume
**Payload:** N/A (Process Bottleneck)

## Matching Criteria:
**Method:** Remediation Throughput Analysis
**Condition:** The security team cannot dictate what to fix first because all issues are rated "High" by static tools, and there is no runtime proof to differentiate real risk from theoretical risk.

## How to Detect? (Step-by-Step):
1. **Recon:** Audit the vulnerability backlog for systems rated as "Critical."
2. **Verification:** Check the process used to decide which Critical vulnerability a developer should fix today.
3. **Observation:** Developers lack clear, context-aware direction because the security tooling cannot prove which of the thousands of Critical vulnerabilities are actually reachable by an attacker.

## Generalization Pattern:
**Pattern:** Failing to scale vulnerability prioritization mechanisms by relying on raw severity scores instead of integrating runtime exploitability and business context.
