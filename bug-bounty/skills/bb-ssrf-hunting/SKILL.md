---
name: bb-ssrf-hunting
description: Use when hunting or validating authorized SSRF, server-side URL fetching, webhooks, link previews, avatar/import-by-URL, PDF/image fetchers, XML-RPC, callbacks, URL validators, redirect handling, DNS rebinding assumptions, or allowlist bypasses.
---

# BB SSRF Hunting

## Goal

Find server-side URL consumer bugs using safe callbacks and minimal requests, without internal network exploration unless explicitly allowed.

## Workflow

1. Confirm scope, allowed callback domains, request budget, and whether internal target classes are allowed.
2. Inventory every server-side URL consumer: webhooks, integrations, link previews, avatar fetch, import by URL, PDF/image generation, validators, XML parsers, and analytics callbacks.
3. Identify parser and allowlist behavior: redirects, scheme handling, DNS resolution, private IP filters, host normalization, and callback verification.
4. Use a safe controlled callback or local listener to prove server-side request origin. Avoid scanning internal hosts or metadata services.
5. If source is available, trace URL input to HTTP client calls and post-resolution guards.
6. Prove root cause with the minimum evidence: controlled URL, server request, origin context, allowed target class, and bypass condition.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Server-side URL consumer and parameter.
- Callback proof or source trace.
- Allowlist/filter behavior.
- Origin context and request count.
- Internal network limits explicitly observed or avoided.

## Stop Conditions

Stop before accessing cloud metadata, internal admin services, customer URLs, or high-volume redirect/DNS tests unless the program explicitly permits it.

## References

Use `bb-api-audit`, `bb-whitebox-audit`, `bb-local-docker-lab`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
