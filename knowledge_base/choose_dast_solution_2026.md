# Title: Inadequate Dynamic Testing (Legacy DAST Limitations)

**Description:** Relying on legacy DAST solutions that cannot parse modern Single Page Applications (SPAs) or discover complex API structures leaves massive blind spots. Modern DAST must integrate with the broader AppSec platform and accurately validate vulnerabilities to prevent developer fatigue.

## Injection Point:
**Location:** Security Testing Pipeline
**Name:** Legacy Web Scanners
**Payload:** N/A (Tooling Deficiency)

## Matching Criteria:
**Method:** DAST Coverage Audit
**Condition:** The deployed DAST tool cannot effectively crawl JavaScript-heavy frameworks (React, Angular) or test authenticated API endpoints (REST, GraphQL).

## How to Detect? (Step-by-Step):
1. **Recon:** Review the scope of the current DAST scans.
2. **Verification:** Check if backend API endpoints powering the frontend SPA are being actively fuzzed during scans.
3. **Observation:** The scanner only tests the initial HTML load, completely missing the underlying API surface where the actual business logic vulnerabilities reside.

## Generalization Pattern:
**Pattern:** Utilizing outdated scanning technology that fails to comprehend modern web architecture, resulting in a false sense of security regarding external attack surface coverage.
