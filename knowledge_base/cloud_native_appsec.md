# Title: Legacy Security in Cloud-Native Architectures

**Description:** Cloud-native applications demand security solutions built for elastic infrastructure, APIs, and continuous deployment. Applying legacy, slow-moving security tools to modern microservices breaks CI/CD pipelines and fails to understand complex, distributed logic flows.

## Injection Point:
**Location:** Cloud-Native Environments (Kubernetes, Serverless)
**Name:** Microservice Inter-communications
**Payload:** SSRF, Cross-Service Logic Abuse

## Matching Criteria:
**Method:** Architecture Review
**Condition:** Cloud-native deployments are secured using monolithic scanning tools that lack context regarding container orchestration, service meshes, and dynamic scaling.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the security tooling deployed alongside Kubernetes clusters.
2. **Verification:** Determine if the scanning tools can natively authenticate and route through service meshes to perform deep API testing.
3. **Observation:** The legacy scanner is blocked by dynamic routing or fails to understand the microservice context, leaving the core application logic untested.

## Generalization Pattern:
**Pattern:** Failing to modernize the security toolchain to match the architectural shifts of the underlying applications (i.e., using monolithic tools for distributed systems).
