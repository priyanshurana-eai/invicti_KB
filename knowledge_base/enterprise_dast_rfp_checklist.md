# Title: Flawed DAST Procurement (Feature Count vs Accuracy)

**Description:** When procuring enterprise DAST, evaluating vendors based on raw feature counts rather than core capabilities like accuracy, API coverage, and exploit validation leads to disastrous deployments. False positives and poor API parsing are massive hidden costs in large DAST rollouts.

## Injection Point:
**Location:** Security Tool Procurement / RFP
**Name:** Vendor Evaluation Criteria
**Payload:** N/A (Strategic Procurement Flaw)

## Matching Criteria:
**Method:** Security Architecture Review
**Condition:** The organization selects a DAST tool because it lists the most supported integrations and languages, but fails to test its actual detection accuracy and false-positive rate during a Proof of Concept (PoC).

## How to Detect? (Step-by-Step):
1. **Recon:** Review the criteria used to select the current DAST solution.
2. **Verification:** Determine if the DAST tool was subjected to a rigorous, live-fire PoC against the organization's most complex, authenticated API before purchase.
3. **Observation:** The tool was purchased based on a checklist, and in production, it fails to navigate the application's Single Sign-On (SSO) or generate actionable, validated alerts.

## Generalization Pattern:
**Pattern:** Prioritizing marketing feature checklists over rigorous, technical validation of a security tool's core accuracy and automation capabilities during procurement.
