---
name: bb-auth-flow-hunting
description: Use when hunting or validating authorized authentication, account recovery, MFA, SSO, OAuth/OIDC, signup, login, logout, invite, email or phone change, session, token reuse, or identity binding bugs.
---

# BB Auth Flow Hunting

## Goal

Find missing verification or broken state transitions in account and identity flows without brute force or credential attacks.

## Workflow

1. Confirm authorized test accounts, owned email/phone resources, allowed workflow, and stop conditions.
2. Map account recovery, signup, login, logout, MFA, SSO, OAuth/OIDC, invite acceptance, email/phone change, password change, session rotation, remember-me, and token invalidation.
3. For each flow, record required preconditions, one-time secrets, actor identity, target identity, and expected state transition.
4. Test short sequences that skip, reorder, replay, or cross-bind steps using owned accounts only.
5. Compare baseline and altered sequence: expected denial versus actual session, identity, or account-state result.
6. Avoid brute force, OTP guessing, password spraying, or rate-limit bypass testing unless explicitly authorized.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Attacker starting state and victim/control account ownership.
- Missing verification step or broken identity binding.
- Session/token/account result.
- Minimal request/response or browser evidence.
- Cleanup notes for changed account state.

## Stop Conditions

Stop on lockout warnings, email/SMS flooding risk, CAPTCHA, unowned accounts, or production side effects beyond the approved workflow.

## References

Use `bb-owned-asset-validation`, `bb-browser-assisted-testing`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
