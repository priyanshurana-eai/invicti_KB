# Title: Shallow Cloud Security Coverage (CNAPP vs ASPM Gap)

**Description:** Organizations often conflate Cloud Native Application Protection Platforms (CNAPP) with deep Application Security Posture Management (ASPM). While CNAPP handles infrastructure and broad exposure, it often fails to validate true exploitability at the application layer, leaving hidden vulnerabilities unaddressed.

## Injection Point:
**Location:** Cloud Application Layer
**Name:** Deep Application Logic
**Payload:** N/A (Architectural Gap)

## Matching Criteria:
**Method:** Security Tooling Audit
**Condition:** The organization relies solely on CNAPP for application security without employing DAST or ASPM to validate payload-driven exploits.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify cloud environments relying entirely on infrastructure scanning (CSPM/CNAPP).
2. **Verification:** Attempt an application-layer attack (like complex XSS or Business Logic Abuse) that does not trigger basic cloud configuration alerts.
3. **Observation:** The cloud security platform shows a "secure" posture while the application remains actively exploitable from the outside.

## Generalization Pattern:
**Pattern:** Relying on infrastructure-focused security tools to protect complex, custom application logic, leading to a false sense of security regarding true exploitability.
