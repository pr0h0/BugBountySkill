---
name: bb-vuln-validation
description: Validate authorized bug bounty findings, assess impact, collect evidence, and decide reportability. Use when the user has a suspected issue, reproduction notes, request/response data, source trace, local proof, public disclosed-report comparison, or needs severity and evidence guidance.
---

# BB Vulnerability Validation

## Goal

Turn a suspected issue into a clear valid finding or close it with documented reasoning.

## Workflow

1. Reconfirm scope, asset, role, and allowed test type.
2. State the hypothesis and expected security property.
3. Reproduce with the minimum safe steps and compare against baseline behavior.
4. Capture evidence: request, response, screenshot, local logs, code trace, affected object, and timestamps.
5. Assess impact using attacker capability, affected users/data/actions, exploit reliability, and program severity rules.
6. Assign a validation ladder level: `static candidate`, `local hardening`, `practical local PoC`, `owned live proof`, `bounty-grade`, or `closed-no-finding`.
7. Decide: report now, gather one more proof, downgrade, or discard.
8. Before treating workspace evidence as complete, run `../../scripts/workspace_evidence_check.py <workspace>` and resolve missing artifacts or risky secret matches.

Use `bb-browser-assisted-testing` when validation depends on real browser behavior, JavaScript execution, screenshots, DOM state, console output, or network observations.
Use `bb-owned-asset-validation` before moving a source/local candidate into live target validation with tester-owned accounts, repositories, organizations, tenants, packages, apps, API keys, or role pairs.
Use `bb-bug-class-router` when the suspected issue lacks a precise class or needs a focused XSS, SQLi, auth, IDOR, RCE, SSRF, parser, info disclosure, business logic, or race validation workflow.
Use `bb-public-report-mining`, `../../assets/data/category-playbooks.md`, `../../assets/data/public-report-patterns.md`, or `../../assets/data/report-body-insights.md` when the user asks what proof similar public reports needed, how hunters validated similar bugs, or whether the finding looks duplicate-prone.

## Evidence Rules

- Redact secrets, tokens, unrelated personal data, and private customer content.
- Prefer test accounts and synthetic data.
- Avoid repeated exploitation once impact is proven.
- Keep local reproduction separate from live evidence.
- Every report should point to evidence artifacts that exist in the workspace.
- Do not call a live target finding `bounty-grade` unless owned live proof exists or program rules explicitly accept source/local proof.

Body-derived public report patterns favor this proof shape: baseline, attacker action, violated boundary, affected role/object/data, and minimum evidence. If one part is missing, gather that proof before drafting.

CAPTCHA, Cloudflare, bot challenges, account lockout warnings, or rate-limit prompts stop browser automation. Record the blocker and switch to human-supervised, program-approved, local, or source-based validation.

## Output Shape

```markdown
## Hypothesis
## Scope Check
## Reproduction
## Evidence
## Impact
## Severity Rationale
## Validation Ladder Level
## Reportability Decision
```

## Reference

Read `references/checklist.md` for validation prompts.
Read `../../assets/templates/validation-ladder.md` for the ladder definitions when reportability is unclear.
Read `../../assets/data/category-playbooks.md` for compact proof requirements by vulnerability class.
Read `../../assets/data/public-report-patterns.md` for category-specific proof expectations when requested.
Read `../../assets/data/report-body-insights.md` for body-derived validation and evidence patterns when requested.
