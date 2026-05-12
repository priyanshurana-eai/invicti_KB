# Title: Fragmented Incident Response to Supply-Chain Threats

**Description:** When widespread supply-chain vulnerabilities like React2Shell occur, organizations without a centralized Application Security Posture Management (ASPM) framework struggle to identify exposure. A fragmented response turns a single dependency flaw into a prolonged, organization-wide crisis due to inability to prioritize and verify fixes.

## Injection Point:
**Location:** Organization-Wide Incident Response
**Name:** Supply Chain Visibility
**Payload:** Widespread exploitation of a single vulnerable component across hundreds of internal applications.

## Matching Criteria:
**Method:** Incident Response Simulation
**Condition:** The organization lacks a centralized, searchable software bill of materials (SBOM) and automated deployment gating to prevent the re-introduction of known vulnerable components.

## How to Detect? (Step-by-Step):
1. **Recon:** Simulate the release of a massive zero-day in a widely used framework (e.g., React2Shell).
2. **Verification:** Measure the time it takes the security team to identify every internal application running the vulnerable component.
3. **Observation:** The team relies on manual codebase queries rather than an automated ASPM dashboard, taking days to fully map the exposure and coordinate patching efforts.

## Generalization Pattern:
**Pattern:** Operating without a centralized, automated system for tracking and verifying third-party software dependencies across the entire application portfolio.
