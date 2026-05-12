# Title: Undocumented External API Endpoints (Shadow APIs)

**Description:** Shadow APIs are hidden interfaces developed outside formal security oversight. Because they are unmanaged, they often completely lack authentication, rate limiting, and input validation, providing attackers with a direct, silent backdoor into backend databases.

## Injection Point:
**Location:** Unmapped Web Server Routes
**Name:** Undocumented API Endpoint
**Payload:** N/A (Architectural Exposure)

## Matching Criteria:
**Method:** Traffic Analysis / Directory Bruteforcing
**Condition:** The web server routes traffic to API endpoints that are not registered in the API Gateway or corporate WAF, completely bypassing standard security controls.

## How to Detect? (Step-by-Step):
1. **Recon:** Use an API discovery tool to analyze live traffic or brute-force common API directory structures (e.g., `/api/v1/internal`).
2. **Verification:** Attempt to access an undocumented endpoint without providing an authentication token.
3. **Observation:** The endpoint responds with sensitive JSON data, proving that it was deployed outside of the standard security governance process and lacks required authentication.

## Generalization Pattern:
**Pattern:** Expanding the application attack surface organically without enforcing strict architectural registration and routing through centralized security gateways.
