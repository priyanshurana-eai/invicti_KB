# Title: Unmonitored AI Attack Surface Expansion

**Description:** Rapid adoption of AI integrations introduces new, highly dynamic interfaces to enterprise applications. Without centralized ASPM visibility, these new AI attack vectors (e.g., indirect prompt injection endpoints) expand the attack surface faster than the security team can secure it.

## Injection Point:
**Location:** AI Integration Endpoints
**Name:** Third-Party AI APIs / RAG Pipelines
**Payload:** Indirect Prompt Injections, Data Poisoning via API

## Matching Criteria:
**Method:** AI Integration Assessment
**Condition:** Development teams integrate third-party AI models into the core application without mapping these new data flows into the centralized security posture management platform.

## How to Detect? (Step-by-Step):
1. **Recon:** Audit the application for features utilizing external LLM APIs (e.g., automated document summarization).
2. **Verification:** Feed the application a document containing an invisible malicious prompt designed to exfiltrate data via the AI API.
3. **Observation:** The application processes the document and executes the hidden prompt because the new AI integration was never subjected to dynamic security testing or mapped in the attack surface inventory.

## Generalization Pattern:
**Pattern:** Rapidly bolting on AI capabilities to legacy applications without treating those AI endpoints as massive, complex expansions of the external attack surface.
