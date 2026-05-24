---
name: bb-bug-class-router
description: Use when an authorized bug bounty task mentions a vulnerability class, bug hypothesis, suspicious endpoint, source sink, or user workflow and Codex needs to choose the most specific hunting skill such as XSS, SQLi, auth, IDOR, RCE, SSRF, parser, info disclosure, business logic, or race testing.
---

# BB Bug Class Router

## Goal

Choose the narrowest bug-class skill before testing or validating. If the class is unclear, route by surface and evidence need, then reassess after the first observation.

## Routing

| Signals | Skill |
| --- | --- |
| XSS, stored/reflected/DOM injection, unsafe HTML, markdown, rich text, CSP, sanitizer, browser execution | `bb-xss-hunting` |
| SQLi, database error, query parameter, ORM/raw SQL, filter/search/sort, report builder | `bb-sqli-hunting` |
| Auth, login, signup, logout, account recovery, MFA, SSO, OAuth/OIDC, session, invite, email or phone change | `bb-auth-flow-hunting` |
| IDOR, access control, object ownership, role, tenant, permission, list/detail/update/delete/export mismatch | `bb-access-control-idor-hunting` |
| RCE, command injection, template injection, deserialization, expression evaluation, source-to-sink dangerous sink | `bb-rce-injection-hunting` |
| SSRF, webhook, URL fetch, import by URL, link preview, avatar fetch, callback, allowlist bypass | `bb-ssrf-hunting` |
| Upload, import, export, archive extraction, parser, CSV/XML/PDF/image, preview generation | `bb-file-parser-hunting` |
| Information disclosure, secrets, debug, logs, source maps, frontend bundles, cache, public repo exposure | `bb-info-disclosure-hunting` |
| Business logic, billing, coupon, refund, invite, approval, quota, ownership transfer, workflow invariant | `bb-business-logic-hunting` |
| Race, replay, single-use token, concurrency, state consistency, parallel requests | `bb-race-condition-hunting` |

## Rules

- Stay inside authorized scope and known program limits.
- Prefer `bb-owned-asset-validation` before live tests that require owned assets such as accounts, role pairs, tenants, repos, packages, apps, API keys, or synthetic data.
- If multiple classes apply, start with the class that can be proven with the fewest safe actions.
- After a candidate exists, use `bb-vuln-validation` and the validation ladder before report writing.

## Output Shape

```markdown
## Likely Bug Class
## Recommended Skill
## Why This Route
## Minimum Safe First Step
## Evidence Needed
## Stop Conditions
```
