# Title: Operational Burnout (Alert Fatigue Vulnerability)

**Description:** The massive volume of unvalidated security alerts creates severe alert fatigue. This operational burden causes critical burnout within security teams, leading directly to human error where true, high-impact vulnerabilities are accidentally ignored or misclassified.

## Injection Point:
**Location:** Security Operations Center / DevSecOps
**Name:** Vulnerability Triage Workflow
**Payload:** N/A (Human / Process Failure)

## Matching Criteria:
**Method:** Remediation Operations Audit
**Condition:** The security team manages thousands of raw alerts daily without an automated validation layer (like Proof-Based DAST), forcing manual investigation for every finding.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the False Positive rate and the sheer volume of alerts generated daily by the security toolchain.
2. **Verification:** Cross-reference the "ignored" or "accepted risk" queue against known exploitable vulnerabilities.
3. **Observation:** A critical vulnerability was marked as a false positive or ignored simply because the overwhelmed analyst lacked the time to manually verify it among hundreds of noisy alerts.

## Generalization Pattern:
**Pattern:** Degrading the effectiveness of human security analysts by overwhelming them with unvalidated, theoretical security noise instead of proven, actionable risks.
