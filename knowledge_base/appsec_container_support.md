# Title: Container Image Scanning Fallacy (Runtime Blind Spot)

**Description:** Teams often believe that scanning container images for OS and library vulnerabilities secures their deployment. However, this entirely ignores the application-layer logic running *inside* the container, leaving APIs and web applications vulnerable to exploitation.

## Injection Point:
**Location:** Containerized Application Layer
**Name:** Web / API Endpoints
**Payload:** Application-level exploits (e.g., BOLA, SSRF)

## Matching Criteria:
**Method:** Container Security Audit
**Condition:** The security pipeline only employs Container Image Scanning (SCA/CVE checks) and lacks dynamic testing (DAST) of the running application.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the CI/CD pipeline for containerized apps. Confirm if DAST is performed alongside image scanning.
2. **Verification:** Deploy a perfectly patched container image that runs a custom, vulnerable web application.
3. **Observation:** The container security tool reports zero vulnerabilities, but the application is immediately compromised via an application-layer attack.

## Generalization Pattern:
**Pattern:** Conflating infrastructure/container security with application security, resulting in a false sense of security while ignoring the custom logic attack surface.
