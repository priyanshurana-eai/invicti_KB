# Title: Blind Spot Data Exfiltration (Shadow API Risk)

**Description:** Shadow APIs present a hidden threat because they often interact directly with sensitive backend data without undergoing any security scrutiny. Because they evade traditional inventory and DAST testing efforts, they represent the path of least resistance for data exfiltration.

## Injection Point:
**Location:** Unmonitored API Endpoints
**Name:** Rogue Developer Endpoints
**Payload:** BOLA / SQLi payload targeting the undocumented endpoint.

## Matching Criteria:
**Method:** Attack Surface Mapping
**Condition:** Security testing only targets URLs and endpoints explicitly provided by the development team, failing to utilize automated, traffic-based API discovery to find hidden routes.

## How to Detect? (Step-by-Step):
1. **Recon:** Map the attack surface using active crawling and live traffic analysis.
2. **Verification:** Identify an endpoint used internally by developers for debugging that was accidentally pushed to production (e.g., `/api/debug/dump_users`).
3. **Observation:** The endpoint allows unauthenticated dumping of the entire user database because it was a "Shadow API" that completely bypassed the security testing pipeline.

## Generalization Pattern:
**Pattern:** Relying exclusively on manual documentation to define the testing scope rather than continuously and automatically discovering the true, live application attack surface.
