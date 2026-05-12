# Title: Fragmented Vulnerability Tracing (DAST-to-SAST Gap)

**Description:** DevOps teams face pressure balancing speed with security. Traditional DAST finds exploitable runtime risks but lacks clear code locations, forcing developers into manual, time-consuming tracing that delays remediation and increases the exposure window.

## Injection Point:
**Location:** Remediation Workflow / CI-CD Pipeline
**Name:** Disconnected Security Testing
**Payload:** N/A (Process Vulnerability)

## Matching Criteria:
**Method:** Workflow Analysis
**Condition:** DAST and SAST tools operate in silos without automated correlation, requiring developers to manually map runtime exploits back to specific lines of source code.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the DevSecOps pipeline. Are DAST and SAST results presented in separate dashboards without clear cross-referencing?
2. **Verification:** Track a confirmed DAST finding (e.g., SQLi) and measure the Mean Time to Remediate (MTTR). Check if developers struggle to locate the vulnerable code block.
3. **Observation:** Remediation takes days/weeks due to manual tracing, indicating a critical gap in testing integration.

## Generalization Pattern:
**Pattern:** Any security workflow where dynamic runtime findings are isolated from static code analysis, creating a bottleneck that severely impacts remediation speed.
