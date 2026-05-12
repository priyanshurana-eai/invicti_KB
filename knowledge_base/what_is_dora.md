# Title: Fragmented Operational Resilience (DORA Non-Compliance)

**Description:** The Digital Operational Resilience Act (DORA) unifies IT risk management across the EU financial sector. Organizations that treat cybersecurity, system availability, and third-party risk as isolated IT problems rather than unified operational resilience fail to comply with DORA mandates.

## Injection Point:
**Location:** Enterprise Risk Management Architecture
**Name:** IT Governance Silos
**Payload:** N/A (Regulatory / Resilience Flaw)

## Matching Criteria:
**Method:** Resilience Governance Audit
**Condition:** The organization manages application security separately from infrastructure availability and third-party vendor risk, lacking a unified testing and reporting framework.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the risk management structure of a financial entity operating in the EU.
2. **Verification:** Check if the results of application penetration tests are automatically correlated with the risk assessments of the third-party ICT providers hosting those applications.
3. **Observation:** The data is siloed. A critical vulnerability in an application is not reflected in the overall resilience score of the critical business function, violating DORA's holistic approach.

## Generalization Pattern:
**Pattern:** Managing digital risk in technical silos rather than establishing a unified, cross-functional resilience framework mandated by modern financial regulations.
