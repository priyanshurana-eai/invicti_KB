# Title: Output-Driven vs Outcome-Driven AppSec

**Description:** Organizations that focus on deploying isolated "point tools" rather than unified platforms suffer from high noise and poor developer experience. The market is shifting toward "outcome-driven" platforms (like unified DAST-first ASPM) that focus on low noise and faster time-to-fix.

## Injection Point:
**Location:** AppSec Tooling Strategy
**Name:** Point Tool Sprawl
**Payload:** High volumes of unvalidated alerts.

## Matching Criteria:
**Method:** Remediation Metrics Audit
**Condition:** Security teams measure success by the number of scans run or vulnerabilities found, rather than the Mean Time to Remediate (MTTR) and developer satisfaction.

## How to Detect? (Step-by-Step):
1. **Recon:** Analyze the security team's KPIs.
2. **Verification:** Interview the engineering team regarding their experience with security tickets.
3. **Observation:** Developers report high friction and "alert fatigue," proving the AppSec program is output-driven rather than outcome-driven.

## Generalization Pattern:
**Pattern:** Valuing the generation of security alerts (output) over the efficient, validated resolution of actual risk (outcome).
