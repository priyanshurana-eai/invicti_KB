# Title: Workflow Disruption (Unintegrated DAST)

**Description:** When DAST is not integrated natively into developer tools (Jira, GitHub, Jenkins), vulnerability insights are siloed in security dashboards. This forces context switching, disrupts development velocity, and severely delays the remediation of real, exploitable risks.

## Injection Point:
**Location:** Developer Workflows / Issue Tracking
**Name:** Out-of-Band Vulnerability Reporting
**Payload:** N/A (Process Inefficiency)

## Matching Criteria:
**Method:** Developer Workflow Analysis
**Condition:** Developers must manually check a separate security portal or receive PDF reports via email to learn about vulnerabilities discovered in their code.

## How to Detect? (Step-by-Step):
1. **Recon:** Trace the process of a vulnerability being discovered by DAST.
2. **Verification:** Measure the time it takes for that vulnerability to become an actionable ticket in the developer's primary sprint board (e.g., Jira).
3. **Observation:** The process requires manual security team intervention, causing days of delay and stripping the finding of the immediate context the developer needs to fix it quickly.

## Generalization Pattern:
**Pattern:** Treating security remediation as an external, bolted-on process rather than integrating verified security insights directly into the native tools developers use daily.
