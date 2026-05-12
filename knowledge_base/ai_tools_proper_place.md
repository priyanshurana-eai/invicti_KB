# Title: Unpredictable AI Security Testing (Lack of Repeatability)

**Description:** While LLMs are impressive at analyzing code snippets, relying on them as primary security testing tools introduces severe risks. They lack the repeatability, predictable cost, and guaranteed coverage at scale that a robust security program requires, leading to inconsistent vulnerability detection.

## Injection Point:
**Location:** LLM-based Security Scanners
**Name:** Non-Deterministic Analysis
**Payload:** N/A (Tooling Unreliability)

## Matching Criteria:
**Method:** Tool Efficacy Review
**Condition:** The organization replaces deterministic security testing (DAST/SAST) with pure LLM prompt-based code analysis.

## How to Detect? (Step-by-Step):
1. **Recon:** Submit the same vulnerable code snippet to the LLM-based security tool multiple times.
2. **Verification:** Analyze the variance in the tool's output.
3. **Observation:** The LLM flags the vulnerability in one run but completely misses it in subsequent runs due to non-deterministic behavior, proving it cannot provide reliable coverage at scale.

## Generalization Pattern:
**Pattern:** Replacing deterministic, repeatable security engineering tools with non-deterministic generative AI models, destroying confidence and reliability in test results.
