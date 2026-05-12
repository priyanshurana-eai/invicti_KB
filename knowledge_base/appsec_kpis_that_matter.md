# Title: Misaligned Application Security KPIs (False Positive Inflation)

**Description:** Organizations frequently rely on activity-based metrics (e.g., total vulnerabilities found, scan counts) rather than outcome-based metrics (e.g., validated exploitability, MTTR). This misalignment creates a false sense of security, leads to alert fatigue, and wastes developer time on non-exploitable, theoretical findings, while critical runtime risks remain unaddressed.

## Injection Point:
**Location:** Security Dashboards / KPI Reporting Tools
**Name:** Vulnerability Metrics / Severity Scores
**Payload:** Unvalidated, theoretical, or false-positive findings generated primarily by static analysis tools (SAST/SCA) without runtime validation.

## Matching Criteria:
**Method:** Reporting & Metrics Analysis
**Condition:** The organization's Key Performance Indicators (KPIs) are driven primarily by raw finding volume and static CVSS severity, rather than proof-based validation or runtime reachability (DAST).

## How to Detect? (Step-by-Step):
1. **Recon:** Review the organization's AppSec KPI dashboards. Look for metrics that solely track "number of vulnerabilities discovered" or "scans executed," which measure effort rather than risk reduction.
2. **Verification:** Check if the organization tracks advanced outcome metrics like "Exploitability Rate" or "Validation Rate". Evaluate whether the Mean Time to Remediate (MTTR) is artificially inflated due to developers spending time investigating false positives.
3. **Observation:** Note if the security team reports high "scan coverage" and "finding volumes," but the actual *Vulnerability Escape Rate* (the percentage of flaws first discovered in live production) remains high, indicating the pre-production KPIs are failing to reflect true risk reduction.

## Generalization Pattern:
**Pattern:** Any reporting, dashboarding, or governance structure that measures security success by the volume of alerts generated (effort) rather than the reduction of validated, exploitable flaws (outcomes). This pattern invariably leads to organizational misalignment, slow remediation cycles, and severe developer burnout.
