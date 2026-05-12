# Title: Catastrophic API Sprawl (The Shadow API Crisis)

**Description:** Driven by microservices and decentralized development, enterprises are building APIs faster than they can track them. This uncontrolled expansion creates "Shadow APIs"—undocumented endpoints that completely bypass security governance, testing, and monitoring, presenting massive targets for attackers.

## Injection Point:
**Location:** Undocumented API Endpoints
**Name:** Orphaned / Deprecated Services
**Payload:** Typical API exploits (BOLA, Mass Assignment) targeting unmonitored endpoints.

## Matching Criteria:
**Method:** API Discovery / Traffic Analysis
**Condition:** Live traffic contains API endpoint calls that do not exist in the centralized API registry or OpenAPI documentation.

## How to Detect? (Step-by-Step):
1. **Recon:** Capture live production traffic and compare the requested endpoints against the official API documentation.
2. **Verification:** Send malformed or unauthorized requests to the undocumented endpoints.
3. **Observation:** The Shadow APIs process the requests, potentially leaking data, without triggering any centralized security alerts because they are unknown to the security team.

## Generalization Pattern:
**Pattern:** Scaling microservice architectures without enforcing strict, automated API discovery and inventory, resulting in a sprawling, unmanaged attack surface.
