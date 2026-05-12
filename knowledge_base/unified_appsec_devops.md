# Title: Pipeline Friction (Fragmented AppSec Tooling)

**Description:** As development accelerates, disconnected security tools become a massive liability. When AppSec is not unified directly into the DevOps platform via ASPM, security acts as an external roadblock rather than an integrated, scalable quality gate.

## Injection Point:
**Location:** CI/CD Delivery Pipeline
**Name:** Disjointed Security Scanners
**Payload:** N/A (Operational Bottleneck)

## Matching Criteria:
**Method:** DevOps Pipeline Efficiency Audit
**Condition:** Developers must leave their primary environment (e.g., GitHub, Jira) and log into multiple separate security dashboards to view, triage, and manage vulnerability reports.

## How to Detect? (Step-by-Step):
1. **Recon:** Trace the lifecycle of a security finding from detection to developer assignment.
2. **Verification:** Measure the time delay between a vulnerability being introduced in a commit and the developer being notified in their native workflow.
3. **Observation:** The delay spans days, and tickets are often duplicated or misassigned due to the lack of a unified ASPM platform integrating the tools.

## Generalization Pattern:
**Pattern:** Failing to consolidate and embed AppSec data directly into existing developer workflows, resulting in severe remediation delays and degraded developer experience.
