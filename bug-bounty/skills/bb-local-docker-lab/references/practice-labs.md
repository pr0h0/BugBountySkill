# Local Practice Labs

Use these only for local practice or safe localhost validation. Do not expose vulnerable labs to the public internet.

## Workflow

1. Pick a lab from `../../../assets/labs/local-practice-labs.json` that matches the vulnerability class.
2. Bind services to `127.0.0.1` where possible.
3. Use disposable accounts, databases, and seed data.
4. Capture baseline, attacker action, violated boundary, evidence, and cleanup notes.
5. Use `bb-browser-assisted-testing` in `local-automated` mode for localhost browser proof.

## Lab Selection

- **Juice Shop**: XSS, access control, authentication, business logic, file upload.
- **crAPI**: API authorization, object ownership, information disclosure, workflow issues.
- **WebGoat**: Structured web vulnerability exercises and browser proof practice.
- **DVWA**: Basic injection, XSS, CSRF, and upload proof practice.
- **Custom local repo**: Whitebox source-to-sink validation for user-provided code.

Run `python3 bug-bounty/scripts/list_practice_labs.py --category api-and-graphql` to select crAPI cleanly for API authorization practice. Use `--category access-control` when you intentionally want multiple access-control labs.
