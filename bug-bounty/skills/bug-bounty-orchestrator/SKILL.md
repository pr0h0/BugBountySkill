---
name: bug-bounty-orchestrator
description: Coordinate authorized bug bounty workflows across public report intelligence, body-derived disclosed-report methods, program triage, scope review, recon planning, app/API/code audit, local validation, evidence, and report writing. Use when the user asks what to do next in a bug bounty engagement, wants an end-to-end testing plan, wants real-world disclosed-report patterns, or needs to move between bug bounty stages.
---

# Bug Bounty Orchestrator

## Operating Rule

Work only inside an explicitly authorized program scope. If the user has not provided scope, ask for the program page, rules, assets, and testing limits before suggesting target-specific activity.

## Stage Router

Use the narrowest stage skill that matches the request:

- Live target/domain launch before scope is normalized: use `bb-live-bounty-launch`.
- Program choice or target selection: use `bb-program-triage`.
- Public disclosed-report mining, real-world report patterns, duplicate-risk clues, or corpus refresh: use `bb-public-report-mining`.
- Rules, exclusions, or allowed assets: use `bb-scope-review`.
- Recon plan or asset inventory: use `bb-recon-planning`.
- Known or suspected bug class, such as XSS, SQLi, auth, IDOR, RCE, SSRF, parser bugs, info disclosure, business logic, or race: use `bb-bug-class-router`.
- Live validation with tester-owned accounts, repos, orgs, tenants, packages, or role pairs: use `bb-owned-asset-validation`.
- App walkthrough and surface ranking: use `bb-initial-assessment`.
- Browser-assisted validation, screenshots, DOM/console/network inspection, CAPTCHA/Cloudflare blockers, or real-browser proof: use `bb-browser-assisted-testing`.
- Manual website testing strategy: use `bb-web-audit`.
- REST, GraphQL, OpenAPI, or collection review: use `bb-api-audit`.
- Source-code review: use `bb-whitebox-audit`.
- Local service setup: use `bb-local-docker-lab`.
- Reproduction, severity, and evidence: use `bb-vuln-validation`.
- Submission draft: use `bb-report-writing`.

## Engagement Loop

1. Confirm authorization: program, scope source, allowed assets, exclusions, rate limits, and disclosure rules.
2. Create or update a working log using `../../assets/templates/evidence-log.md`.
   Use `../../scripts/new_workspace.py <program>` when the user wants a full engagement workspace.
3. Choose one current objective and one next stage; avoid broad multi-stage scans.
4. Prefer passive review and local validation before live remote testing.
5. Record assumptions separately from verified facts.
6. Keep `engagement-summary.md` current for end-to-end local labs or multi-finding engagements.
7. Run `../../scripts/workspace_evidence_check.py <workspace>` before treating evidence or report drafts as complete. For multiple workspaces, use `../../scripts/workspace_batch_evidence_check.py` to catch risky evidence leaks, missing artifacts, and optional `validation-ladder` gaps in one pass.
8. End each turn with concrete next actions and unresolved scope questions.

## Safety Boundaries

Do not help with persistence, evasion, credential theft, destructive testing, denial of service, phishing, malware, or activity outside stated authorization. For ambiguous requests, narrow the task to benign planning, local reproduction, or report writing.

CAPTCHA, Cloudflare, and bot-verification pages are stop conditions for automation. Route them to `bb-browser-assisted-testing` and do not suggest bypass techniques.

## Output Shape

Use this structure for orchestration responses:

```markdown
## Current Stage
## Known Scope
## Key Assumptions
## Recommended Skill
## Next Actions
## Evidence To Capture
```

## Reference

Read `references/checklist.md` when building a full engagement checklist.
Use `../../scripts/new_workspace.py` to scaffold `scope.json`, `evidence-log.md`, `targets.md`, `hypotheses.md`, `related-reports.md`, `engagement-summary.md`, and `draft-report.md`.
Use `bb-bug-class-router` when the user names a vulnerability class or when a hypothesis should be routed to a focused bug-class skill.
Use `bb-owned-asset-validation` before moving from passive, source, or local proof to live target validation.
Read `../../assets/data/category-playbooks.md` when the user wants actionable category-specific testing steps.
Read `../../assets/data/public-report-patterns.md` for metadata-derived disclosed-report patterns.
Read `../../assets/data/report-body-insights.md` when the user asks what hunters actually did, how findings were discovered, or what proof public reports used.
