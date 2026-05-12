# Title: Testing Bottlenecks (Over-Reliance on Manual Pentesting)

**Description:** While manual pentesting is vital for deep logic flaws, relying on it exclusively—without scalable DAST or Agentic automation—creates severe testing bottlenecks. This leaves applications unverified between release cycles, allowing vulnerabilities to persist in production.

## Injection Point:
**Location:** Release Cycle
**Name:** Infrequent Manual Security Testing
**Payload:** N/A (Process Flaw)

## Matching Criteria:
**Method:** Testing Cadence Review
**Condition:** Applications are updated frequently (e.g., CI/CD) but are only security-tested during annual or bi-annual manual pentests.

## How to Detect? (Step-by-Step):
1. **Recon:** Compare the software deployment frequency with the security testing frequency.
2. **Verification:** Deploy a known vulnerability to a staging environment between manual pentest cycles.
3. **Observation:** The vulnerability remains undetected until the next manual review, highlighting a massive exposure window.

## Generalization Pattern:
**Pattern:** Failing to integrate automated, scalable dynamic testing (DAST) into fast-moving release pipelines, creating unacceptable gaps between manual security reviews.
