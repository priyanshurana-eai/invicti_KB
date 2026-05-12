# Title: CRA Non-Compliance (EU Cyber Resilience Act)

**Description:** The EU Cyber Resilience Act (CRA) mandates strict cybersecurity requirements throughout the entire lifecycle of software products sold in the EU. Failing to implement secure-by-default configurations, vulnerability handling processes, and continuous testing prevents market access and invites severe penalties.

## Injection Point:
**Location:** Product Security Lifecycle
**Name:** CRA Mandated Controls
**Payload:** N/A (Compliance / Lifecycle Flaw)

## Matching Criteria:
**Method:** Product Lifecycle Audit
**Condition:** Software manufacturers fail to build continuous vulnerability management and secure-by-default principles directly into their product delivery processes as required by the CRA.

## How to Detect? (Step-by-Step):
1. **Recon:** Audit the software product's default installation configuration and update mechanism.
2. **Verification:** Check if the product ships with insecure default credentials or lacks an automated, verifiable patching mechanism.
3. **Observation:** The product fails to meet the basic mandatory cybersecurity baseline of the CRA, rendering it illegal to distribute in the European market.

## Generalization Pattern:
**Pattern:** Treating product security as an optional add-on rather than a legally mandated, continuous lifecycle requirement for software manufacturers.
