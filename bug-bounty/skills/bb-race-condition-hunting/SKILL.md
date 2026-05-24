---
name: bb-race-condition-hunting
description: Use when hunting or validating authorized race conditions, replay, concurrency, single-use token reuse, state consistency, duplicate redemption, parallel upload, invite acceptance, balance, quota, or queued-job bugs.
---

# BB Race Condition Hunting

## Goal

Find state consistency failures with bounded concurrency, explicit cleanup, and no live stress testing.

## Workflow

1. Confirm scope, rate limits, request budget, owned test data, and whether concurrency testing is allowed.
2. Pick single-use or state-changing flows: token redemption, coupon, invite acceptance, balance/credit, upload finalization, deletion/restore, quota, approval, and queued jobs.
3. Establish baseline single action and expected final state.
4. Use the smallest bounded parallel or replay test that can prove inconsistency. Prefer local or staging proof.
5. Record request count, timing window, final state, and cleanup. Do not scale attempts after proof.
6. Avoid payment, availability, account lockout, email/SMS, and production resource stress.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Baseline single action.
- Bounded concurrency or replay action.
- Final inconsistent state.
- Request count and timing notes.
- Cleanup confirmation.

## Stop Conditions

Stop if the target shows rate limiting, warnings, lockouts, unstable behavior, or if proof would require many attempts.

## References

Use `bb-api-audit`, `bb-local-docker-lab`, `bb-owned-asset-validation`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
