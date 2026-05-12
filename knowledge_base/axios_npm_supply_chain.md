# Title: Malicious Dependency Hijacking (Supply Chain RAT)

**Description:** Attackers hijack legitimate maintainer accounts for widely used open-source libraries (e.g., Axios on npm) to publish malicious versions containing Remote Access Trojans (RATs). This supply-chain attack compromises applications globally by exploiting implicit trust in package managers.

## Injection Point:
**Location:** Application Build/Dependency Resolution
**Name:** Compromised npm Package (e.g., Axios 1.14.1 / 0.30.4)
**Payload:** Malicious pre/post-install scripts executing the RAT payload.

## Matching Criteria:
**Method:** Software Composition Analysis (SCA)
**Condition:** The application's `package.json` or lockfile references the specifically compromised version of a hijacked library.

## How to Detect? (Step-by-Step):
1. **Recon:** Continuously monitor dependency trees using SCA tools.
2. **Verification:** Check the lockfile for known malicious package versions (e.g., the hijacked Axios versions from March 2026).
3. **Observation:** The build pipeline pulls the malicious package, immediately compromising the build server or the resulting application artifact.

## Generalization Pattern:
**Pattern:** Blindly pulling dependencies from public registries without strict version pinning, integrity checking, and continuous SCA monitoring.
