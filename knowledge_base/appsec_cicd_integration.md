# Title: Unintegrated Security Testing (CI/CD Bypass)

**Description:** Modern software development relies on high-velocity CI/CD pipelines. When application security testing is treated as an out-of-band, disconnected process rather than being integrated natively into the pipeline, security is routinely bypassed to meet deployment deadlines.

## Injection Point:
**Location:** CI/CD Build/Deploy Stages
**Name:** Out-of-Band Security Scans
**Payload:** N/A (Architecture / Process Flaw)

## Matching Criteria:
**Method:** Pipeline Integration Audit
**Condition:** Code commits and deployments trigger automated functional tests but do not automatically trigger dynamic or static application security tests within the same pipeline execution.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the configuration files for the CI/CD pipeline (e.g., Jenkinsfile, GitHub Actions YAML).
2. **Verification:** Look for automated steps that explicitly call the DAST/SAST API to initiate scans and gate the deployment based on critical findings.
3. **Observation:** Security scanning is entirely absent from the automated pipeline, proving that code can be seamlessly deployed to production without any mandatory security validation.

## Generalization Pattern:
**Pattern:** Decoupling security validation from the automated software delivery lifecycle, creating a scenario where speed inherently degrades security posture.
