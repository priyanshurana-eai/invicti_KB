# Title: JavaScript/Node.js Ecosystem Vulnerabilities

**Description:** JavaScript's flexibility makes it a prime target. Applications running Node.js backends and dynamic frontends are uniquely susceptible to ecosystem-specific flaws like Prototype Pollution, malicious npm dependencies, and asynchronous logic race conditions, which basic scanners often miss.

## Injection Point:
**Location:** Node.js Backend / JS Frontend
**Name:** JSON Payloads / npm Dependencies
**Payload:** Prototype Pollution (`__proto__`), malicious packages.

## Matching Criteria:
**Method:** Ecosystem-Specific Security Testing
**Condition:** The organization uses generic scanners that do not deeply analyze the JavaScript execution context or monitor the npm supply chain in real-time.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify Node.js services heavily reliant on deep object merging or third-party npm packages.
2. **Verification:** Send a JSON payload containing `__proto__` attributes designed to alter the global object state (Prototype Pollution).
3. **Observation:** The application processes the payload, modifying internal logic paths leading to authentication bypass or Denial of Service (DoS).

## Generalization Pattern:
**Pattern:** Applying generic web security testing methodologies to JavaScript ecosystems without accounting for language-specific quirks and package manager supply chain risks.
