# Title: Unvalidated Vibe Coding at Scale

**Description:** "Vibe coding" enables rapid, prompt-based application generation. This extreme development speed shifts the security risk from manual coding errors to structural, runtime behavioral flaws. Without shifting security focus to continuous runtime validation (DAST), vibe-coded apps introduce massive risk.

## Injection Point:
**Location:** Rapidly Deployed AI Apps
**Name:** Machine-Generated Application Architecture
**Payload:** Chained logic flaws and authorization bypasses.

## Matching Criteria:
**Method:** Application Lifecycle Assessment
**Condition:** Applications are built and deployed via rapid AI generation without undergoing comprehensive, external dynamic testing to validate runtime behavior.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify applications generated primarily via AI prompting ("vibe coding").
2. **Verification:** Subject the application to a rigorous DAST scan targeting business logic and state management.
3. **Observation:** The application functions correctly on the surface but suffers from deep, structural authorization flaws that static analysis failed to catch.

## Generalization Pattern:
**Pattern:** Scaling application generation exponentially using AI without simultaneously scaling runtime, behavioral security validation.
