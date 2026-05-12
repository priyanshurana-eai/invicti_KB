# Title: Insecure Session Management (Session Hijacking)

**Description:** Session hijacking occurs when an attacker steals a legitimate user's active session identifier (usually a cookie). This allows the attacker to impersonate the user and bypass authentication entirely.

## Injection Point:
**Location:** HTTP Headers / Browser Storage
**Name:** Session Cookie (e.g., PHPSESSID, JSESSIONID)
**Payload:** N/A (Token Theft via XSS or Network Sniffing)

## Matching Criteria:
**Method:** Dynamic Testing / HTTP Response Analysis
**Condition:** Session cookies lack secure attributes (`HttpOnly`, `Secure`), session IDs are predictable, or the application is vulnerable to Cross-Site Scripting (XSS).

## How to Detect? (Step-by-Step):
1. **Recon:** Inspect the application's `Set-Cookie` response headers upon login.
2. **Verification:** Check if the `HttpOnly` and `Secure` flags are missing. Attempt an XSS attack to read `document.cookie`.
3. **Observation:** The attacker successfully extracts the active session token and replays it in their own browser, instantly gaining access to the victim's account.

## Generalization Pattern:
**Pattern:** Failing to strictly protect authentication tokens throughout their lifecycle, allowing attackers to bypass primary authentication checks by stealing active sessions.
