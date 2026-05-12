# Title: Self-Propagating Supply-Chain Worms (Shai-Hulud)

**Description:** Attackers deploy self-propagating worms (like Shai-Hulud 2.0) into public package registries (e.g., npm). These worms infect development environments, steal CI/CD and cloud credentials, and push malicious commits to internal repositories, causing exponential organizational compromise.

## Injection Point:
**Location:** Developer Workstations / CI-CD Pipelines
**Name:** Malicious npm Dependencies
**Payload:** Pre-install/Post-install scripts containing credential stealers and repository infectors.

## Matching Criteria:
**Method:** Supply Chain & Environment Audit
**Condition:** Developers pull npm packages directly from public registries without internal proxy caching, strict version pinning, and continuous malicious package scanning.

## How to Detect? (Step-by-Step):
1. **Recon:** Monitor outgoing network connections from developer machines and CI build agents during `npm install`.
2. **Verification:** Implement strict egress filtering and monitor for unauthorized connections to known credential drop servers.
3. **Observation:** An infected package executes a post-install script, scraping local `.env` files and AWS credentials, and attempts to exfiltrate them externally while simultaneously adding a backdoor commit to the local git repository.

## Generalization Pattern:
**Pattern:** Implicitly trusting the execution of third-party package scripts within highly privileged developer and CI/CD environments without isolation or strict monitoring.
