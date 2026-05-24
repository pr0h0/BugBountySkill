---
name: bb-info-disclosure-hunting
description: Use when hunting or validating authorized information disclosure, sensitive metadata exposure, secrets, debug output, verbose errors, logs, exports, source maps, frontend bundles, cache leaks, public repository exposure, or private-resource visibility bugs.
---

# BB Info Disclosure Hunting

## Goal

Find sensitive data exposure while proving authorization expectation and impact without storing unnecessary private data.

## Workflow

1. Confirm scope, data handling rules, and whether only synthetic or owned data may be used.
2. Check debug routes, verbose errors, logs, exports, reports, frontend bundles, source maps, cache behavior, search/filter endpoints, object metadata, public repos, and private-resource references.
3. For each exposure, identify expected audience, actual audience, data class, sensitivity, and business/security impact.
4. Capture only the minimum sample needed. Redact tokens, cookies, private content, PII, and unrelated data.
5. Separate user-content hygiene issues from platform authorization bugs.
6. Use deterministic helpers such as `owned_repo_public_access_check.py` for owned GitHub repo exposure checks.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Authorization expectation.
- Exact exposed field or data class.
- Minimum sample with redaction.
- Affected role, object, tenant, or scope.
- Proof that exposure is reachable by an unauthorized or unintended viewer.

## Stop Conditions

Stop before browsing unowned records, downloading large datasets, storing secrets, or proving impact by exposing unrelated private data.

## References

Use `bb-owned-asset-validation`, `bb-api-audit`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
