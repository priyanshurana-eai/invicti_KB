# Title: Unvalidated AppSec Risk Measurement (ROI Tracking Failure)

**Description:** Security leadership (CISOs) often struggle to demonstrate Application Security (AppSec) ROI because they rely on fragmented tools and unvalidated findings. When security programs measure theoretical risk (raw scan outputs) rather than validated, exploitable vulnerabilities, they fail to prove actual risk reduction. This leads to wasted operational overhead, poor developer productivity, and inability to justify security investments to the board.

## Injection Point:
**Location:** C-Suite Reporting / Vulnerability Management Systems
**Name:** ROI / AppSec Metrics Dashboards
**Payload:** Hypothetical vulnerabilities, fragmented visibility data, and unverified raw scan outputs.

## Matching Criteria:
**Method:** Program Audit / Executive Reporting Review
**Condition:** ROI and risk metrics are calculated using the raw number of vulnerabilities discovered across siloed tools, without hard evidence of runtime exploitability (e.g., lacking Proof-Based DAST validation).

## How to Detect? (Step-by-Step):
1. **Recon:** Audit the CISO dashboard or board-level reporting metrics. Check if the "Total Vulnerabilities" or "Risk Exposure" trends are derived entirely from unvalidated SAST/SCA findings.
2. **Verification:** Evaluate the operational efficiency metrics (e.g., triage time, manual validation time). High manual validation times and high false-positive rates indicate a critical lack of automated, proof-based scanning.
3. **Observation:** Note if the security team spends excessive time manually verifying false positives, and whether the organization is struggling to demonstrate a clear, measurable reduction in the actual *exploitable attack surface* over time.

## Generalization Pattern:
**Pattern:** Any enterprise security program that fails to consolidate security data and relies on unvalidated, theoretical vulnerabilities to measure ROI. This systemic flaw results in skewed risk metrics, inefficient resource allocation, and a fundamental inability to prove business value.
