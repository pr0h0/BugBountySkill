---
name: bb-api-audit
description: Review authorized APIs, OpenAPI files, GraphQL schemas, Postman collections, captured traffic, endpoint lists, or public disclosed-report patterns for API testing. Use when the user wants endpoint risk mapping, authz testing strategy, schema review, or API finding validation planning.
---

# BB API Audit

## Goal

Map API behavior and prioritize authorization, data exposure, and state-changing risks.

## Workflow

1. Confirm API base URL, scope, roles, auth method, rate limits, and test accounts.
2. Parse available artifacts: OpenAPI, GraphQL schema, Postman collection, HAR, logs, or route list.
3. Group endpoints by object type, role, tenant, and side effects.
4. Identify high-risk operations: create/update/delete, export, invite, admin, billing, webhook, file, token, search.
5. Use `bb-bug-class-router` when endpoint behavior points to IDOR, auth, SQLi, SSRF, info disclosure, business logic, race, file/parser, or RCE-style hypotheses.
6. Design minimal manual tests with an explicit request volume limit, then hand validated anomalies to `bb-vuln-validation`.

When the user wants real-world API hunting patterns, load `../../assets/data/category-playbooks.md`, `../../assets/data/public-report-patterns.md`, and `../../assets/data/report-body-insights.md`; prioritize access-control, authentication, information-disclosure, business-logic, SSRF, and cache/CORS playbooks that match the API surface.

## Review Heuristics

- Check consistency between list, detail, update, delete, and export authorization.
- Compare user-owned, org-owned, and public object access.
- Review GraphQL introspection, resolver naming, mutations, and nested object expansion when in scope.
- Inspect pagination, filtering, sorting, and search for unintended data exposure.
- Watch for mass assignment, over-posting, hidden fields, and weak state transitions.
- Compare list/detail/update/delete/export behavior for the same object class; body-derived reports frequently succeed where one endpoint enforces authz and a sibling endpoint does not.
- For GraphQL, review hidden mutations, nested expansions, resolver-level checks, and object existence leaks.

## Output Shape

```markdown
## API Artifacts
## Endpoint Groups
## High-Risk Operations
## Authz Matrix
## Manual Test Plan
## Evidence Needs
```

## Reference

Read `references/checklist.md` for endpoint review prompts.
Use `bb-bug-class-router` to route endpoint anomalies to focused bug-class hunting.
Read `../../assets/data/category-playbooks.md` for compact API and GraphQL prompts.
Read `../../assets/data/public-report-patterns.md` for disclosed API report patterns when requested.
Read `../../assets/data/report-body-insights.md` for body-derived API discovery and proof patterns when requested.
