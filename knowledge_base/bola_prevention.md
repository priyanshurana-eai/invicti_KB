# Title: Broken Object-Level Authorization (BOLA/IDOR)

**Description:** Broken Object-Level Authorization (BOLA) occurs when an application exposes object identifiers (like database IDs) and fails to verify if the currently authenticated user actually has permission to access the requested object. Attackers easily manipulate these IDs to access or modify other users' data.

## Injection Point:
**Location:** API Endpoints / URL Parameters
**Name:** Object Identifiers (e.g., `/api/users/1234/profile`)
**Payload:** Manipulated ID values (e.g., changing `1234` to `1235`)

## Matching Criteria:
**Method:** API Fuzzing / Authorization Testing
**Condition:** The application uses predictable object identifiers and relies solely on front-end UI hiding rather than performing strict backend authorization checks for every object access request.

## How to Detect? (Step-by-Step):
1. **Recon:** Identify API endpoints that fetch data based on an ID parameter (e.g., `/api/receipts?id=1001`).
2. **Verification:** Authenticate as User A. Modify the ID parameter in the request to an ID belonging to User B (e.g., `id=1002`).
3. **Observation:** The server processes the request and returns User B's private receipt data to User A, confirming a severe BOLA vulnerability.

## Generalization Pattern:
**Pattern:** Trusting the client to only request objects they are allowed to see, failing to enforce mandatory access controls at the backend data retrieval layer.
