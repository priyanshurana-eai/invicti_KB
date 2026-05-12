# Title: Missing External Perspective (Lack of Black-Box Testing)

**Description:** Relying solely on internal code review (SAST/SCA) creates a myopic view of security. Attackers interact with applications from the outside. Without Black-Box testing (DAST) to simulate external attacks on reachable endpoints, organizations remain blind to runtime configuration flaws and unmapped APIs.

## Injection Point:
**Location:** External Attack Surface
**Name:** Unverified External Endpoints
**Payload:** N/A (Testing Methodology Gap)

## Matching Criteria:
**Method:** Penetration Testing Coverage Review
**Condition:** The application undergoes rigorous static code analysis but is never dynamically tested from an unauthenticated, external perspective.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the testing pipeline for the presence of dynamic, external scanning.
2. **Verification:** Deploy an application with a secure codebase but a misconfigured web server (e.g., directory traversal via reverse proxy).
3. **Observation:** SAST misses the flaw entirely because the code is secure, but a Black-Box DAST scan instantly compromises the server.

## Generalization Pattern:
**Pattern:** Believing that secure source code automatically equates to a secure runtime environment, completely ignoring infrastructure and deployment context.
