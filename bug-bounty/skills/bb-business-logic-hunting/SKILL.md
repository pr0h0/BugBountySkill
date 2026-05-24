---
name: bb-business-logic-hunting
description: Use when hunting or validating authorized business logic, workflow invariant, billing, coupon, refund, invite, approval, ownership transfer, quota, ordering, cancellation, entitlement, or state-machine bugs.
---

# BB Business Logic Hunting

## Goal

Find short workflow sequences that violate intended business or security invariants without abusing production systems.

## Workflow

1. Confirm authorized accounts, owned assets, payment/billing restrictions, and cleanup limits.
2. Write the invariant first: who may do what, in which state, how often, under whose approval, and with what entitlement.
3. Map normal workflow baseline: required steps, state transitions, approvals, limits, notifications, and final state.
4. Try short safe variations: skip, reorder, replay, split across roles, cancel/resume, duplicate submit, stale tab, and cross-account handoff.
5. Avoid real payments, refunds, inventory changes, email/SMS flooding, or actions that impact third parties.
6. Prove baseline, bypass sequence, final invalid state, affected rule, and security/business impact.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Invariant and normal workflow baseline.
- Bypass sequence with exact actors.
- Final invalid state.
- Affected business/security rule.
- Cleanup and safety notes.

## Stop Conditions

Stop if proof requires real financial movement, unowned accounts, customer notifications, irreversible actions, or production abuse.

## References

Use `bb-owned-asset-validation`, `bb-web-audit`, `bb-browser-assisted-testing`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
