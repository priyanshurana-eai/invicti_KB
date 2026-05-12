# Title: Dynamic Testing Blind Spots in Kubernetes

**Description:** Modern microservices deployed across Kubernetes clusters and API gateways create a fluid attack surface. Relying strictly on static code analysis completely misses critical runtime routing vulnerabilities, misconfigurations in the ingress controllers, and cross-service state manipulation.

## Injection Point:
**Location:** Kubernetes Ingress / Internal Service Mesh
**Name:** Cloud-Native Routing Logic
**Payload:** N/A (Deployment/Routing Exploit)

## Matching Criteria:
**Method:** Cloud-Native Security Testing
**Condition:** The organization scans the application source code but fails to perform dynamic testing (DAST) against the live, orchestrated application running within the Kubernetes cluster.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the security testing scope for a Kubernetes-hosted application.
2. **Verification:** Perform a DAST scan targeting the application's external ingress point, focusing on path traversal or header manipulation techniques that interact with the ingress controller.
3. **Observation:** The DAST scan identifies an exploit where manipulating HTTP routing headers bypasses authentication—a flaw introduced entirely by the Kubernetes ingress configuration and invisible to SAST tools.

## Generalization Pattern:
**Pattern:** Assuming source code security guarantees runtime security, failing to realize that orchestration layers (Kubernetes, Service Meshes) introduce highly exploitable, dynamic routing and configuration vulnerabilities.
