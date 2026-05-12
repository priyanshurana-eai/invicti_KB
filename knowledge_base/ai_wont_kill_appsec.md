# Title: Over-Reliance on AI Security Tools (Validation Deficit)

**Description:** The hype suggesting AI will replace dedicated AppSec tools creates a dangerous narrative. While AI can analyze code, it lacks the determinism, repeatability, and concrete proof-generation required to validate vulnerabilities at scale. Replacing verified security tools with raw AI models introduces unacceptable risk.

## Injection Point:
**Location:** Security Tooling Strategy
**Name:** Pure LLM Code Scanners
**Payload:** N/A (Strategic Flaw)

## Matching Criteria:
**Method:** Security Program Review
**Condition:** The organization deprecates deterministic testing tools (like DAST) in favor of using LLMs to "read and fix" code.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the primary security testing mechanism.
2. **Verification:** Ask the LLM to analyze a complex application state machine. Run the same application through a proof-based DAST tool.
3. **Observation:** The LLM hallucinates non-existent flaws while missing critical runtime state vulnerabilities that the DAST tool concretely proves.

## Generalization Pattern:
**Pattern:** Conflating the probabilistic output of LLMs with the deterministic, proof-based validation required for enterprise-grade application security.
