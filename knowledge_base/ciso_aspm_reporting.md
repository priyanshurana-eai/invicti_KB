# Title: Executive Risk Blindness (Fragmented Reporting)

**Description:** CISOs cannot make strategic, board-level decisions using fragmented, raw vulnerability data. Without ASPM to centralize, deduplicate, and translate AppSec findings into business risk metrics, executive leadership remains blind to the organization's true security posture.

## Injection Point:
**Location:** Executive Reporting / Risk Governance
**Name:** Raw Scanner Output
**Payload:** N/A (Governance Gap)

## Matching Criteria:
**Method:** Executive Dashboard Review
**Condition:** Security reports provided to the board consist of raw vulnerability counts (e.g., "We found 10,000 Highs") rather than context-aware risk trends aligned to critical business applications.

## How to Detect? (Step-by-Step):
1. **Recon:** Request the latest CISO-level security posture report.
2. **Verification:** Ask the security team to identify the top 3 most critical business applications and their current risk posture trajectory over the last 90 days.
3. **Observation:** The team cannot quickly produce this data because their tooling lacks the ASPM capabilities necessary to correlate technical vulnerabilities with business asset context.

## Generalization Pattern:
**Pattern:** Equating raw vulnerability metrics with executive risk visibility, leading to poor strategic decision-making and ineffective resource allocation.
