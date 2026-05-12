# Title: React2Shell (CVE-2025-55182 / CVE-2025-66478)

**Description:** React2Shell is a critical Remote Code Execution (RCE) vulnerability in React 19 Server Components and Next.js. It allows unauthenticated attackers to execute arbitrary code via crafted requests targeting server actions, deeply compromising default production environments.

## Injection Point:
**Location:** Next.js Server Actions / React Server Components
**Name:** Crafted HTTP Request Payload
**Payload:** Specially crafted serialized React Server Component requests triggering arbitrary backend execution.

## Matching Criteria:
**Method:** Dynamic Exploit Validation (DAST) / SCA
**Condition:** The application runs an unpatched version of React 19 or Next.js utilizing Server Components without WAF mitigation or explicit configuration hardening.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify applications built using Next.js or React 19 utilizing Server Components (check HTTP headers and framework fingerprints).
2. **Verification:** Send a benign verification payload mimicking the React2Shell exploit structure to a known server action endpoint.
3. **Observation:** The server processes the payload and returns an indicator (e.g., a delayed response or a DNS callback) proving the server component deserialization flaw is actively exploitable.

## Generalization Pattern:
**Pattern:** Utilizing default, "secure-by-design" framework features (like Server Components) without maintaining rigorous, continuous patching and dynamic exploit testing.
