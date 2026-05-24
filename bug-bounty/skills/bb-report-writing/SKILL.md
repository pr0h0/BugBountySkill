---
name: bb-report-writing
description: Draft and refine bug bounty vulnerability reports. Use when the user has a validated finding, evidence notes, screenshots, request/response snippets, source traces, public disclosed-report format guidance, or needs a HackerOne, Bugcrowd, Intigriti, or direct disclosure report.
---

# BB Report Writing

## Goal

Produce a concise report that explains impact, reproduction, evidence, and remediation without leaking unnecessary sensitive data.

## Workflow

1. Confirm the finding is in scope and validation is complete.
2. Use `../../assets/templates/report.md` as the report structure when a file is requested.
   Use `../../assets/templates/findings/` when the vulnerability class matches a specific template.
3. Require a validation ladder level: `static candidate`, `local hardening`, `practical local PoC`, `owned live proof`, `bounty-grade`, or `closed-no-finding`.
4. Do not write a bounty submission for a live target unless the finding is `bounty-grade`; write a validation memo or hardening note instead.
5. Choose the closest class template with `../../scripts/list_finding_templates.py` and state which template was used. Prefer IDOR, GraphQL authz, XSS, SSRF, file/parser, auth bypass, information disclosure, or business logic templates when they match the evidence.
6. Write a title that names the vulnerability class, affected asset, and impact.
7. Make reproduction steps deterministic and minimal.
8. Explain business/security impact in concrete terms.
9. Include remediation guidance that maps to the root cause.
10. List redactions and safety limits applied during testing.
11. If writing inside a workspace, update `engagement-summary.md` and run `../../scripts/workspace_evidence_check.py <workspace>` before finalizing.

If browser-assisted testing was used, include the browser mode, backend, account role, exact action count, screenshots, console/network/DOM evidence, and any CAPTCHA/Cloudflare blockers.

When the user asks to model the report on public disclosures, load `../../assets/data/category-playbooks.md`, `../../assets/data/public-report-patterns.md`, and `../../assets/data/report-body-insights.md`; use only derived title, impact, evidence, discovery, and structure patterns.

## Report Quality Rules

- Separate observed facts from assumptions.
- Avoid exaggerated severity; map impact to program rules.
- Include exact roles, object ownership, and environment.
- Keep request/response excerpts short and redacted.
- Prefer screenshots only when they clarify state or impact.
- State whether live browser validation was local, staging, or live supervised.
- State the validation ladder level and why it is sufficient for the requested output.
- Make the violated boundary explicit: role, object ownership, tenant, state transition, render context, parser boundary, callback trust, dependency reachability, or business invariant.
- Include the baseline behavior and the one controlled action that changed it.
- Do not leave broken local artifact references in the report.

## Output Shape

```markdown
## Title
## Summary
## Affected Asset
## Steps To Reproduce
## Expected Result
## Actual Result
## Impact
## Evidence
## Validation Level
## Remediation
## Scope And Safety Notes
```

## Reference

Read `references/checklist.md` for final report review.
Read `../../assets/templates/validation-ladder.md` before calling a finding bounty-grade.
Use `../../scripts/list_finding_templates.py` to list available class-specific report templates.
Read `../../assets/templates/findings/` for IDOR, GraphQL authz, XSS, SSRF, file/parser, auth bypass, information disclosure, or business logic report templates.
Read `../../assets/data/category-playbooks.md` for compact impact and proof prompts by vulnerability class.
Read `../../assets/data/public-report-patterns.md` for disclosed-report title and evidence patterns when requested.
Read `../../assets/data/report-body-insights.md` for body-derived report structure and proof patterns when requested.
