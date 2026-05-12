# Title: SQL Injection (SQLi)

**Description:** SQL injection (SQLi) occurs when an application improperly sanitizes user-controlled input before including it in a database query. This allows an attacker to manipulate the query's structure, potentially leading to unauthorized data access, modification, or complete database compromise.

## Injection Point:
**Location:** URL Query Parameters / POST Body / HTTP Headers
**Name:** Any database-interacting parameter (e.g., `id`, `username`)
**Payload:** `' OR 1=1 --`, `UNION SELECT`

## Matching Criteria:
**Method:** Dynamic Payload Injection
**Condition:** The application reflects database errors, returns unexpected data records, or exhibits significant time delays (Time-Based Blind SQLi) when specific SQL syntax characters are injected.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify all input fields and URL parameters that interact with the backend database.
2. **Verification:** Inject a simple boolean test payload, such as `id=1' AND 1=1--` vs `id=1' AND 1=2--`.
3. **Observation:** The application returns data for the true condition and no data (or an error) for the false condition, proving the input is being evaluated as SQL logic.

## Generalization Pattern:
**Pattern:** Failing to use parameterized queries (Prepared Statements) or ORMs, allowing untrusted user input to be dynamically concatenated into executable code strings.
