# Title: Zombie API Exploitation (Deprecated but Active)

**Description:** Zombie APIs are deprecated endpoints that were replaced by newer versions but were never actually removed from production. Because they are forgotten, they no longer receive security patches, allowing attackers to exploit old vulnerabilities to access modern databases.

## Injection Point:
**Location:** Legacy Web Server Routes
**Name:** Deprecated API Endpoints (e.g., `/api/v1/`)
**Payload:** Exploits targeting known vulnerabilities in older codebase versions.

## Matching Criteria:
**Method:** API Discovery / Traffic Analysis
**Condition:** The organization deploys new API versions (e.g., `v3`) but leaves the older versions (`v1`, `v2`) actively running and accessible on the production server.

## How to Detect? (Step-by-Step):
1. **Recon:** Review the API documentation. Note the current active version.
2. **Verification:** Send requests to older version routes that should be deprecated (e.g., `/api/v1/users` instead of `/api/v3/users`).
3. **Observation:** The `v1` endpoint responds successfully and connects to the live production database, exposing an unpatched attack surface that the security team thought was decommissioned.

## Generalization Pattern:
**Pattern:** Failing to implement strict API lifecycle management and automated endpoint decommissioning, resulting in legacy, unpatched attack vectors remaining open in production.
