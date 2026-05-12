# Title: Paper Compliance Weakness (Missing Verifiable Proof)

**Description:** Compliance frameworks (PCI DSS, ISO 27001, SOC 2) require demonstrable vulnerability management, not just documented intent. Relying on "paper compliance" without continuous DAST to provide audit-ready, real-world evidence of security leaves organizations vulnerable to severe audit failures.

## Injection Point:
**Location:** Compliance Auditing Process
**Name:** Static Security Documentation
**Payload:** N/A (Audit / Compliance Flaw)

## Matching Criteria:
**Method:** Audit Evidence Review
**Condition:** The organization claims compliance by showing security policies but cannot provide continuous, automated proof that their live applications are actively defending against OWASP Top 10 attacks.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the organization's ISO 27001 or SOC 2 evidence repository.
2. **Verification:** Ask for the dynamic security test results for all critical applications from the previous quarter.
3. **Observation:** The organization can only provide a single, manual pentest report from 11 months ago, proving they lack the continuous, verifiable evidence required by modern compliance standards.

## Generalization Pattern:
**Pattern:** Conflating the existence of security policies with the actual, continuous technical validation (DAST) required to prove those policies are working in production.
