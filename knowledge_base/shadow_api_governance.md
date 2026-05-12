# Title: Ungoverned Shadow API Exposure

**Description:** APIs developed outside formal documentation and security oversight (Shadow APIs) bypass WAFs, API Gateways, and regular security testing. Because these endpoints are invisible to the security team, they remain completely exposed to attackers.

## Injection Point:
**Location:** Unmapped API Attack Surface
**Name:** Shadow APIs
**Payload:** N/A (Governance Blind Spot)

## Matching Criteria:
**Method:** API Discovery Audit
**Condition:** Applications deploy new API endpoints without a mandatory mechanism to automatically update the central API registry or trigger DAST scanning on the new routes.

## How to Detect? (Step-by-Step):
1. **Recon:** Perform an automated API discovery scan using live traffic analysis and compare the output to the official OpenAPI/Swagger documentation.
2. **Verification:** Identify a newly discovered endpoint (e.g., `/api/v2/beta/users`) that is absent from the documentation.
3. **Observation:** The endpoint accepts external requests and accesses backend databases but has never undergone security testing or access control review.

## Generalization Pattern:
**Pattern:** Allowing development velocity to outpace automated discovery and governance, resulting in undocumented attack surfaces.
