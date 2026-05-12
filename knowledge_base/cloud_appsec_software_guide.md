# Title: Legacy Tooling in Elastic Cloud Environments

**Description:** Cloud-native applications scale dynamically and deploy continuously. Choosing legacy, heavy on-premise security scanners for these environments creates massive operational drag. Organizations must adopt cloud-based AppSec platforms that integrate natively with elastic infrastructure and scale alongside development velocity.

## Injection Point:
**Location:** Application Security Architecture
**Name:** Monolithic Scanners
**Payload:** N/A (Architectural Incompatibility)

## Matching Criteria:
**Method:** Cloud Security Integration Audit
**Condition:** The organization attempts to secure highly elastic cloud applications using static IP-based scanning appliances or tools that require manual configuration for every new microservice spun up.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the deployment mechanisms for new cloud application environments.
2. **Verification:** Track how long it takes for the security tooling to recognize and begin testing a newly auto-scaled application instance.
3. **Observation:** The legacy tool requires manual IP updates or firewall changes to scan the new instance, leaving the dynamically generated application entirely untested during its lifespan.

## Generalization Pattern:
**Pattern:** Applying rigid, manual security tooling to highly dynamic, automated infrastructure, creating severe gaps in test coverage and slowing deployment pipelines.
