# Title: Static API Inventory Failure (Dynamic API Sprawl)

**Description:** Modern applications deploy changes rapidly. Relying on static spreadsheets or manual documentation for API inventory guarantees blind spots. Without automated, real-time API discovery, security teams cannot secure what they don't know exists, leading to devastating exposures.

## Injection Point:
**Location:** Application Attack Surface Inventory
**Name:** Dynamic API Sprawl
**Payload:** N/A (Visibility / Discovery Gap)

## Matching Criteria:
**Method:** Asset Inventory Validation
**Condition:** The organization's official API inventory is updated manually during release cycles rather than being continuously populated via automated traffic analysis and code repository scanning.

## How to Detect? (Step-by-Step):
1. **Recon:** Obtain the official API inventory spreadsheet or static registry.
2. **Verification:** Use an automated dynamic discovery tool to map the live production environment. Compare the automated results against the static inventory.
3. **Observation:** The automated discovery tool finds dozens of active API endpoints that are completely missing from the official inventory, proving the static tracking method is dangerously inadequate.

## Generalization Pattern:
**Pattern:** Attempting to track highly dynamic, fast-changing cloud-native APIs using slow, manual, and static inventory methods.
