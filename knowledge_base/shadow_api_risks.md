# Title: Shadow API Exposure (General Risk)
**Description:** Shadow APIs are undocumented or unmanaged endpoints that expand the attack surface. They often lack proper patching, monitoring, authentication, and compliance oversight. Because they evade official inventory and governance, they create dangerous blind spots that attackers can exploit to access sensitive data, bypass security controls, and perform lateral movement without triggering typical alerts.

## Injection Point:
**Location:** Any undocumented API Path, Query, or Header
**Name:** Undocumented Endpoint (e.g., legacy, administrative, or deprecated APIs)
**Payload:** Varies (Attackers typically probe for missing authentication, IDOR vulnerabilities, or verbose data exposure by sending malformed or unauthorized requests).

## Matching Criteria:
**Method:** Runtime Discovery / Traffic Analysis / DAST
**Condition:** An accessed endpoint is active in the production environment but is absent from the centralized API inventory or official documentation (e.g., OpenAPI spec).

## How to Detect? (Step-by-Step):
1. **Recon:** Continuously discover and inventory APIs using runtime traffic analysis and DAST tools. Compare observed traffic against documented endpoints.
2. **Verification:** Send requests to the newly discovered, undocumented endpoints to evaluate them for lack of authentication, verbose error messages, or sensitive data exposure.
3. **Observation:** Note if successful access is granted to administrative functions, legacy versions, or sensitive data without triggering centralized monitoring or security alerts.

## Generalization Pattern:
**Pattern:** Any endpoint or API route that exists and functions in a production environment but is completely absent from the central API inventory or technical documentation, especially those lacking standard authentication, rate-limiting controls, or monitoring.
