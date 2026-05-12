# Title: Inadequate API Security Controls (Gateway Reliance)

**Description:** Organizations frequently rely solely on API Gateways to secure their API attack surface. While gateways provide essential traffic management and basic policy enforcement (like rate limiting and authentication checks), they are not vulnerability testing tools. They cannot detect or prevent underlying API vulnerabilities—such as Broken Object Level Authorization (BOLA), complex business logic flaws, or deep injection attacks—that occur within seemingly legitimate traffic flows.

## Injection Point:
**Location:** API Endpoints (Path / Query / Headers / Body)
**Name:** Legitimate-Appearing API Traffic
**Payload:** Malicious payloads or manipulated parameters embedded in well-formed, authenticated requests (e.g., manipulated object IDs designed to trigger BOLA, or unexpected data structures).

## Matching Criteria:
**Method:** Dynamic Application Security Testing (DAST-first API Testing)
**Condition:** The API endpoint accepts and processes malicious requests that bypass business logic or authorization controls, despite the traffic successfully passing through the API Gateway's perimeter defenses.

## How to Detect? (Step-by-Step):
1. **Recon:** Enumerate the organization's APIs through continuous discovery. Identify APIs that are protected *only* by an API Gateway without any dedicated, continuous runtime vulnerability testing (DAST) integrated into their CI/CD pipeline.
2. **Verification:** Perform authenticated, dynamic testing against the API endpoints. Specifically, manipulate object identifiers to test for BOLA, send excessive data payloads to check for mass assignment, and inject unexpected logic states.
3. **Observation:** Note that the API gateway allows the traffic through because it appears structurally legitimate and authenticated. However, the backend application incorrectly processes the request, leading to unauthorized data exposure or logic abuse.

## Generalization Pattern:
**Pattern:** Any security architecture that treats perimeter controls (like API Gateways or WAFs) as a substitute for deep, payload-aware, dynamic vulnerability testing (DAST). This pattern leaves the backend highly susceptible to authorization bypasses and logic flaws inherent in modern API designs.
