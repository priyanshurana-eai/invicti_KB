# Title: Deep AI Supply Chain Exploitation

**Description:** AI integrations (models, SDKs, plugins) dramatically expand the application supply chain attack surface. Because these integrations often involve deep third-party dependencies, vulnerabilities within them are easily missed by traditional static scans, requiring a unified, DAST-first approach to uncover.

## Injection Point:
**Location:** AI Models / Third-Party SDK Integrations
**Name:** AI Supply Chain Dependencies
**Payload:** Prompt injection via third-party plugins, model poisoning.

## Matching Criteria:
**Method:** Dependency and Dynamic API Testing
**Condition:** Applications embed external AI SDKs and plugins without performing rigorous dynamic runtime validation on how those plugins interact with the core application logic.

## How to Detect? (Step-by-Step):
1. **Recon:** Map all external AI integrations (e.g., OpenAI API wrappers, custom RAG plugins).
2. **Verification:** Perform dynamic fuzzing against the input parameters that feed into the AI integration, specifically checking for indirect prompt injection or SSRF.
3. **Observation:** A malicious payload sent to a third-party AI plugin is processed and reflected back into the main application, leading to a severe Cross-Site Scripting (XSS) or Data Exfiltration event.

## Generalization Pattern:
**Pattern:** Treating AI integrations as secure black boxes and failing to apply strict, dynamic runtime validation to the boundaries between the application and its AI supply chain.
