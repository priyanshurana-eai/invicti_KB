# Title: Injection Attack Susceptibility (Missing Input Validation)

**Description:** Injection attacks (e.g., SQLi, Command Injection, OS Injection) occur when an application processes untrusted user input directly into interpreters without proper validation, sanitization, or parameterized execution. Attackers can leverage this to alter underlying logic or access sensitive backend data.

## Injection Point:
**Location:** Any HTTP parameter, header, or API payload
**Name:** User Input Vectors
**Payload:** Interpretable syntax (e.g., `' OR '1'='1`, `$(whoami)`, `<script>`)

## Matching Criteria:
**Method:** Fuzzing / Input Validation Testing
**Condition:** The application executes arbitrary commands or returns database errors when specific metacharacters are injected.

## How to Detect? (Step-by-Step):
1. **Recon:** Map all application inputs (forms, API queries, headers).
2. **Verification:** Inject common interpreter break characters (e.g., single quotes, backticks, semicolons).
3. **Observation:** The application's response changes fundamentally (e.g., dumping all database rows or executing a delayed sleep command), proving successful injection.

## Generalization Pattern:
**Pattern:** Failing to strictly separate untrusted data from the execution context (interpreters/compilers), leading to arbitrary command or query execution.
