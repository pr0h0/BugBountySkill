# Account Takeover / Authentication Bypass Report Template

## Title

`<auth flow>` missing verification allows `<attacker>` to access or control `<account/action>`.

## Violated Boundary

Identity, session, token, MFA, SSO, recovery, or invite verification boundary.

## Required Evidence

- Attacker starting state.
- Victim-independent or victim precondition.
- Missing verification step.
- Resulting session/account/action control.
- Token/session redactions and safety limits.

## Reproduction Outline

1. Establish normal auth flow baseline.
2. Identify the skipped, replayed, swapped, or unbound step.
3. Perform the minimum safe proof with test accounts.
4. Capture resulting account/session state.

## Impact Prompt

State whether the attacker gains login, account action, identity binding, MFA bypass, or account recovery control.
