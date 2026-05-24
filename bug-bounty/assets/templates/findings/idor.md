# IDOR / Broken Object Authorization Report Template

## Title

IDOR allows `<attacker role>` to access or modify `<object>` belonging to `<victim/scope>`.

## Violated Boundary

Object ownership, tenant boundary, or role authorization.

## Required Evidence

- Baseline owner request and successful response.
- Non-owner or lower-role request for the same object.
- Expected denial and actual response/action.
- Object ID, owner, attacker role, tenant, and environment.
- Redacted request/response excerpts.

## Reproduction Outline

1. Create or identify an object as the owner account.
2. Capture the authorized baseline action.
3. Repeat the action as the unauthorized account with the same object ID.
4. Record data exposure or state change.

## Impact Prompt

State exactly what an attacker can read, change, delete, export, invite, or approve across users or tenants.
