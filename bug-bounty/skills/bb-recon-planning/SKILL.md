---
name: bb-recon-planning
description: Plan conservative, passive-first recon for authorized bug bounty assets. Use when the user asks how to perform recon, build an asset inventory, prioritize subdomains/services, use public disclosed-report patterns for recon priorities, or organize observations without uncontrolled scanning.
---

# BB Recon Planning

## Goal

Create a recon plan that expands understanding without exceeding authorization or generating noisy traffic.

## Workflow

1. Start from normalized scope from `bb-scope-review`.
2. Separate passive sources, manual browsing, authenticated app exploration, and any active checks.
3. Define allowed rate limits and stop conditions before suggesting commands.
4. Inventory assets with source, confidence, scope status, and reason to inspect.
5. Hand off interesting web apps to `bb-initial-assessment`.

When the user wants historical patterns for target choice, use `bb-public-report-mining` or read `../../assets/data/public-report-patterns.md` to prioritize surfaces such as exposed admin panels, takeover candidates, uploads, APIs, auth flows, and integrations.

## Recon Buckets

- Passive: program docs, DNS records, certificate transparency, public repos, search results, technology docs.
- Manual observation: app routes, auth flows, roles, forms, uploads, API calls, redirects.
- Low-impact confirmation: one-off DNS/HTTP checks only when scope permits.
- Deferred: brute force, fuzzing, high-volume crawling, and intrusive service checks unless explicitly allowed.

Passive sources do not touch the target asset directly or authenticate to it: program pages, search engines, CT logs, public repositories, package registries, documentation, and public disclosed-report metadata. Direct target traffic includes crawling, directory discovery, active port/service checks, authenticated workflows, and repeated HTTP probing; suggest these only after scope, rate limits, and stop conditions are explicit.

Do not suggest brute force, fuzzing, high-volume crawling, directory blasting, credential attacks, denial-of-service checks, intrusive service fingerprinting, or bypass attempts unless the program explicitly authorizes that activity.

## Output Shape

```markdown
## Scope Guardrails
## Passive Sources
## Asset Inventory Plan
## Prioritization Criteria
## Allowed Active Checks
## Stop Conditions
```

## Reference

Read `references/checklist.md` when building an inventory template.
Read `../../assets/data/public-report-patterns.md` for disclosed-report-derived recon priorities when requested.
Read `../../assets/data/report-body-insights.md` for body-derived discovery signals such as passive recon, JavaScript review, source review, callback validation, and local reproduction.
