# Title: Unscalable Enterprise DAST Tooling

**Description:** Large enterprises require DAST solutions that scale, validate real risk autonomously, and integrate seamlessly. Deploying mid-market or legacy scanners in massive environments causes operational friction, unmanageable scan times, and incomplete coverage across complex applications.

## Injection Point:
**Location:** Enterprise Application Portfolio
**Name:** Broad Attack Surface
**Payload:** N/A (Scalability Limitation)

## Matching Criteria:
**Method:** Enterprise Security Architecture Review
**Condition:** The organization struggles to scan its entire application portfolio frequently because the chosen DAST tool cannot handle the sheer volume, complex authentication mechanisms, and API structures.

## How to Detect? (Step-by-Step):
1. **Recon:** Evaluate the DAST scan coverage percentage against the total known enterprise asset inventory.
2. **Verification:** Measure the average time required to complete a full portfolio scan.
3. **Observation:** Scans take weeks to complete, frequently time-out, and require constant manual configuration tweaks to navigate enterprise Single Sign-On (SSO), proving the tool is unscalable.

## Generalization Pattern:
**Pattern:** Utilizing security testing technology that lacks the architectural resilience and automated validation capabilities required to operate reliably at global enterprise scale.
