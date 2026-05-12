# Title: EU AI Act Regulatory Violation (Unverified AI Deployments)

**Description:** The EU AI Act requires organizations to demonstrate verifiable security for applications integrating AI systems. Deploying AI capabilities without embedding continuous security testing and risk governance into development workflows constitutes a direct violation of this landmark regulation.

## Injection Point:
**Location:** AI Application Governance
**Name:** Regulatory Compliance Gap
**Payload:** N/A (Compliance / Governance Flaw)

## Matching Criteria:
**Method:** EU AI Act Compliance Audit
**Condition:** The organization develops or utilizes AI systems but cannot provide automated, dynamic proof that these systems are secure against manipulation or data leakage.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the compliance documentation regarding the deployment of high-risk AI systems in the EU market.
2. **Verification:** Request the historical DAST and penetration testing records specifically targeting the AI components of the application.
3. **Observation:** The organization cannot produce the required security validation records, rendering their AI application non-compliant and subject to heavy regulatory fines.

## Generalization Pattern:
**Pattern:** Treating AI integrations as experimental features exempt from standard regulatory and application security compliance rigor.
