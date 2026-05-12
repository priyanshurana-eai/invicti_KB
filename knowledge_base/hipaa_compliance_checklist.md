# Title: Superficial HIPAA Compliance (Missing Runtime Validation)

**Description:** AppSec teams often treat HIPAA as a paperwork exercise. However, protecting electronic protected health information (ePHI) requires specific, testable technical controls. Compliance without continuous, validated runtime testing leaves healthcare applications vulnerable to real-world exploitation.

## Injection Point:
**Location:** Healthcare APIs / Web Apps handling ePHI
**Name:** Compliance Documentation vs Runtime Reality
**Payload:** Exploits targeting ePHI data stores (SQLi, IDOR)

## Matching Criteria:
**Method:** Compliance to Runtime Audit
**Condition:** Applications have passed static compliance checks but have not been subjected to continuous dynamic testing (DAST) in a production-like environment.

## How to Detect? (Step-by-Step):
1. **Recon:** Review applications designated as HIPAA compliant. Look for evidence of continuous dynamic scanning.
2. **Verification:** Test these applications for authorization flaws like BOLA/IDOR that allow access to other users' ePHI.
3. **Observation:** The application is technically "compliant" on paper but actively leaks ePHI when subjected to basic runtime manipulation.

## Generalization Pattern:
**Pattern:** Viewing regulatory frameworks as static checklists rather than requiring continuous, dynamic proof that sensitive data is secured against live attacks.
