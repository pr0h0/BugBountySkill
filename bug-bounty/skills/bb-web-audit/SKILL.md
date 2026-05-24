---
name: bb-web-audit
description: Guide manual authorized web application auditing. Use when testing in-scope websites, browser workflows, forms, auth flows, uploads, redirects, access control, session behavior, input handling, business logic, or applying public disclosed-report patterns without relying on uncontrolled scanners.
---

# BB Web Audit

## Goal

Run a manual, evidence-driven web audit inside confirmed scope.

## Workflow

1. Confirm asset, role, account, environment, and forbidden tests.
2. Build a route and action map from manual browsing or provided traffic.
3. Test one hypothesis at a time with the minimum request volume needed.
4. Capture request, response, screenshot, role, object ID, and expected versus actual result.
5. Use `bb-bug-class-router` when a route or workflow maps to XSS, auth, IDOR, SSRF, file/parser, info disclosure, business logic, race, SQLi, or RCE-style hypotheses.
6. Hand promising findings to `bb-vuln-validation`.
7. Use `bb-browser-assisted-testing` when a finding needs real-browser proof, screenshots, DOM/console/network evidence, or CAPTCHA/Cloudflare handling.

When the user asks for real-world web hunt ideas, load `../../assets/data/category-playbooks.md`, `../../assets/data/public-report-patterns.md`, and `../../assets/data/report-body-insights.md`, then translate relevant category and body-derived method playbooks into scoped hypotheses.

## Test Areas

- Access control: object ownership, tenant boundaries, forced browsing, role changes.
- Authentication: session expiry, logout, password reset, invite acceptance, MFA state.
- Input handling: reflected/stored rendering, server-side validation, parser behavior.
- File handling: upload restrictions, content serving, metadata exposure, import/export.
- Redirects and callbacks: allowlists, OAuth state, webhook authenticity.
- Business logic: workflow bypass, limit enforcement, approval steps, race-sensitive actions.

Public report body analysis shows that strong web findings usually prove one violated boundary: role, object ownership, tenant, state transition, render context, parser boundary, callback trust, or business rule. Prefer baseline-versus-attack comparisons before payload iteration.

## Safety Rules

Avoid destructive tests, high-volume fuzzing, spam, privacy-invasive checks, or payloads that affect other users. Use local reproduction or test accounts whenever possible.

Do not automate CAPTCHA solving, bot-check bypass, stealth fingerprinting, or proxy rotation. Treat anti-automation challenges as blockers and route to `bb-browser-assisted-testing`.

## Output Shape

```markdown
## Tested Surface
## Hypothesis
## Steps
## Evidence
## Result
## Next Validation
```

## Reference

Read `references/checklist.md` for manual web audit prompts.
Use `bb-bug-class-router` to switch from broad web audit to the narrowest bug-class hunting workflow.
Read `../../assets/data/category-playbooks.md` for compact category-specific web prompts.
Read `../../assets/data/public-report-patterns.md` for disclosed web report patterns when requested.
Read `../../assets/data/report-body-insights.md` for body-derived web discovery and evidence patterns when requested.
