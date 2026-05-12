# Title: Inaccurate DAST Scanning (Speed over Accuracy)

**Description:** The 2026 Miercom DAST benchmark highlights that many DAST tools sacrifice detection accuracy and reliability in favor of raw scan speed. Prioritizing fast scans over deep validation leads to critical vulnerabilities being missed and high false-positive rates.

## Injection Point:
**Location:** Dynamic Application Security Testing (DAST)
**Name:** Shallow Scan Configurations
**Payload:** Complex, multi-stage exploits or deeply nested injection flaws.

## Matching Criteria:
**Method:** DAST Benchmark / Efficacy Testing
**Condition:** The deployed DAST solution completes scans rapidly but fails to detect complex, validated vulnerabilities during controlled benchmark testing.

## How to Detect? (Step-by-Step):
1. **Recon:** Evaluate the current DAST tool using a benchmark suite of known vulnerable applications.
2. **Verification:** Run a scan optimized purely for speed.
3. **Observation:** The scanner misses critical vulnerabilities (e.g., blind SQLi or DOM XSS) that require deeper crawling and payload validation.

## Generalization Pattern:
**Pattern:** Optimizing security tooling for raw speed and execution time rather than deterministic accuracy and comprehensive proof-based validation.
