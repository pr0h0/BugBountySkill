---
name: bb-initial-assessment
description: Assess an authorized application or service after scope is confirmed. Use when the user has a target app, screenshots, routes, traffic notes, repository context, or public disclosed-report patterns and wants to prioritize attack surface before deeper web, API, or code auditing.
---

# BB Initial Assessment

## Goal

Convert first impressions into a prioritized testing map.

## Workflow

1. Confirm target asset is in scope and identify environment, roles, and accounts.
2. Map user journeys: signup, login, profile, teams, billing, upload, export, invite, admin, integrations, notifications.
3. Identify trust boundaries: user-to-user, org-to-org, client-to-server, service-to-service, webhook-to-app.
4. Rank surfaces by impact, reachability, novelty, and safe validation path.
5. Choose the next specialist skill: `bb-web-audit`, `bb-api-audit`, `bb-whitebox-audit`, `bb-local-docker-lab`, or `bb-browser-assisted-testing`.

When the user wants real-world inspiration, load `../../assets/data/public-report-patterns.md` and map the target's journeys to high-density categories before choosing specialist skills.

## Focus Areas

- Role and tenant separation.
- Object identifiers and ownership checks.
- State-changing actions and workflow transitions.
- File import/export and parser boundaries.
- Auth/session lifecycle and recovery flows.
- External integrations, redirects, callbacks, and webhooks.

## Browser Handoff

Use `bb-browser-assisted-testing` when the next step requires a real browser, DOM/console/network inspection, screenshots, XSS proof, or handling CAPTCHA/Cloudflare as a blocker. Prefer localhost or staging browser validation before live targets.

## Output Shape

```markdown
## Target Summary
## User Journeys
## Trust Boundaries
## High-Value Surfaces
## Test Hypotheses
## Recommended Next Skill
```

## Reference

Read `references/checklist.md` for surface mapping prompts.
Read `../../assets/data/public-report-patterns.md` for disclosed-report-derived surface prioritization when requested.
Read `../../assets/data/report-body-insights.md` for real report lessons: start with role, object, state, and workflow boundaries before payload-specific testing.
