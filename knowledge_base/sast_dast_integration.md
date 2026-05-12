# Title: Disconnected SDLC Testing (SAST/DAST Silos)

**Description:** SAST finds potential code flaws early, while DAST verifies runtime exploitability. When organizations treat static and dynamic testing as competing or completely separate methodologies, they suffer from high alert noise, lack of exploitability context, and fundamentally weakened DevSecOps workflows.

## Injection Point:
**Location:** Application Lifecycle Security
**Name:** SAST / DAST Correlation Gap
**Payload:** N/A (Methodology Flaw)

## Matching Criteria:
**Method:** Remediation Workflow Analysis
**Condition:** The security program runs SAST in the IDE/Pipeline and DAST in staging, but never correlates the DAST runtime proofs back to the specific SAST code lines for developers.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the vulnerability remediation tickets assigned to developers.
2. **Verification:** Check if a runtime vulnerability ticket (from DAST) includes the exact file and line of code responsible (from SAST correlation).
3. **Observation:** Developers spend hours manually tracing a confirmed DAST exploit back through the codebase because the testing tools do not integrate to provide a unified root-cause analysis.

## Generalization Pattern:
**Pattern:** Operating security testing tools in silos, preventing the synthesis of static code context with dynamic runtime proof, severely bottlenecking remediation speed.
