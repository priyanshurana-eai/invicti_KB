# Title: Blind Risk Scoring (Missing ASPM Discovery)

**Description:** Application Security Posture Management (ASPM) is useless without accurate, continuous asset discovery. Scoring risk without knowing the full, application-centric inventory (including Shadow APIs) turns prioritization into pure guesswork and generates unactionable noise.

## Injection Point:
**Location:** Asset Inventory
**Name:** Undiscovered Applications / APIs
**Payload:** N/A (Visibility Gap)

## Matching Criteria:
**Method:** Asset Discovery Audit
**Condition:** The organization attempts to calculate risk posture using static inventories rather than continuous, automated, application-centric asset discovery tools.

## How to Detect? (Step-by-Step):
1. **Recon:** Compare the static CMDB (Configuration Management Database) against live network traffic and cloud provider metadata.
2. **Verification:** Identify endpoints or applications actively receiving traffic that are not listed in the ASPM tool.
3. **Observation:** A significant percentage of the attack surface is completely unaccounted for in risk scoring, making the posture management dashboard dangerously inaccurate.

## Generalization Pattern:
**Pattern:** Attempting to manage and score security posture without fundamentally establishing a continuous, accurate baseline of what assets actually exist.
