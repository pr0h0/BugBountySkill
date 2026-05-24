# Information Disclosure Report Template

## Title

`<surface>` exposes `<sensitive data class>` to `<unauthorized role>`.

## Violated Boundary

Data sensitivity, authorization, tenant, cache, debug, or private-resource boundary.

## Required Evidence

- Data class and why it is sensitive.
- Who should access it and who actually can.
- Minimal redacted sample.
- Request/response, screenshot, or source trace.
- Scope and privacy redaction notes.

## Reproduction Outline

1. Establish expected access with authorized role or documentation.
2. Request the data as unauthorized or lower-privilege role.
3. Capture only the minimum redacted proof.
4. Document affected records, tenants, or users conservatively.

## Impact Prompt

Tie exposure to account, privacy, business, credential, or internal-system risk.
