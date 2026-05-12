# Title: Fragmented API Security (Point Solution Reliance)

**Description:** Enterprises often attempt to secure vast API estates using isolated point solutions (e.g., relying solely on WAFs or Gateways). This approach fails at scale because it lacks unified discovery, runtime testing, and posture management across the full API lifecycle, leaving undiscovered APIs highly vulnerable.

## Injection Point:
**Location:** API Attack Surface
**Name:** Unmanaged API Endpoints
**Payload:** N/A (Architectural Gap)

## Matching Criteria:
**Method:** Architectural Security Review
**Condition:** API security strategy is disjointed, relying on perimeter defenses without integrating deep, payload-aware dynamic testing and automated discovery.

## How to Detect? (Step-by-Step):
1. **Recon:** Map the organization's API security tooling. Check if discovery, testing, and runtime protection are managed in disconnected silos.
2. **Verification:** Audit a newly deployed microservice API.
3. **Observation:** The new API bypasses security testing because the fragmented tooling lacks automated discovery and lifecycle integration.

## Generalization Pattern:
**Pattern:** Treating API security as a perimeter defense problem rather than a continuous lifecycle requirement (Discovery -> Testing -> Protection).
