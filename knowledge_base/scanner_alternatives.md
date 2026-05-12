# Title: Legacy Scanner Alert Fatigue

**Description:** Traditional application vulnerability scanners struggle with accuracy and scale in modern architectures. They generate immense volumes of noise (false positives) without actionable clarity, leading organizations to seek smarter, proof-based alternatives.

## Injection Point:
**Location:** Security Team Workflow
**Name:** Unvalidated Scan Output
**Payload:** N/A (Operational Flaw)

## Matching Criteria:
**Method:** Remediation Efficiency Analysis
**Condition:** The security team spends more time triaging and manually verifying scanner alerts than they do actually remediating vulnerabilities.

## How to Detect? (Step-by-Step):
1. **Recon:** Measure the False Positive rate of the current legacy vulnerability scanner.
2. **Verification:** Track the amount of engineering time wasted on attempting to reproduce theoretical vulnerabilities that turn out to be false alarms.
3. **Observation:** High noise levels lead to "alert fatigue," causing developers to ignore the scanner completely and allowing real vulnerabilities to slip into production.

## Generalization Pattern:
**Pattern:** Utilizing outdated scanning technology that relies on signature matching or heuristics without runtime, proof-based validation, crippling the AppSec program with noise.
