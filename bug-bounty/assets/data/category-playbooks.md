# Compact Bug Bounty Category Playbooks

Use these playbooks for authorized testing only. They are derived from public report metadata and body-level signal analysis, but do not contain report bodies or payload dumps.

## Access Control And IDOR

- Map object types, object IDs, owners, roles, tenants, and side effects.
- Compare list, detail, update, delete, export, invite, and admin actions for the same object.
- Use two test accounts when allowed: owner, same-tenant non-owner, different-tenant non-owner, and lower-privilege role.
- Proof needs: baseline allowed action, forbidden actor, target object, expected denial, actual data/action, and minimal request/response evidence.
- Common weak spots: hidden API endpoints, GraphQL object fetches, exports, admin panels, support tickets, team membership, billing documents.

## Authentication And Account Flows

- Map signup, login, logout, recovery, email/phone change, MFA, SSO, OAuth/OIDC, invite acceptance, session rotation, and token reuse.
- Test state transitions and missing verification steps, not brute force.
- Proof needs: attacker starting state, victim-independent precondition, missing verification, resulting session/account control, and safety limits.
- Common weak spots: reset tokens, OTP flows, SAML/OAuth bindings, email confirmation, invite links, session cookies, remember-me tokens.

## API And GraphQL

- Group endpoints by object, role, tenant, side effect, and data sensitivity.
- Compare sibling operations: list/detail/update/delete/export/search/reporting.
- For GraphQL, inspect mutations, nested object expansion, resolver-level authorization, object existence leaks, and introspection if in scope.
- Proof needs: endpoint matrix, baseline authorized call, unauthorized call, response difference, affected object/data, and rate-conscious request count.
- Common weak spots: filters, pagination, exports, hidden fields, mass assignment, nested objects, analytics/reporting endpoints.

## XSS And Client-Side Rendering

- Trace untrusted input into rich text, markdown, profile fields, file previews, emails, admin views, SPA routes, and third-party embeds.
- Confirm render context and viewer role before trying more payloads.
- Proof needs: injection point, storage/reflection path, affected viewer, execution context, CSP/sanitizer behavior, and non-disruptive browser evidence.
- Common weak spots: markdown sanitizers, link previews, upload previews, DOM routing, email templates, admin moderation views.

## File Upload, Import, Export, And Parsers

- Review accepted types, content sniffing, metadata handling, parser libraries, archive extraction, generated previews, storage paths, and serving rules.
- Prefer local proof for parser, traversal, and RCE-style risks.
- Proof needs: accepted file/input, parser behavior, path/content boundary crossed, resulting read/render/action, and why validation failed.
- Common weak spots: CSV/XML/PDF/image import, archive extraction, avatar/logo upload, report export, backup restore, attachment access.

## SSRF And URL Fetchers

- Inventory every server-side URL consumer: webhooks, integrations, image fetchers, PDF generators, importers, validators, link unfurlers, and callbacks.
- Use safe callbacks or local listeners; avoid internal network exploration on live targets unless explicitly allowed.
- Proof needs: controlled URL input, server-side request evidence, origin context, allowed target class, and allowlist/filter bypass root cause.
- Common weak spots: webhook test buttons, avatar import, XML-RPC, URL validators, preview generators, OAuth callbacks.

## Information Disclosure And Secrets

- Check debug routes, verbose errors, exports, logs, frontend bundles, source maps, public repos, cache behavior, search/filter endpoints, and private-resource references.
- Redact aggressively; prove sensitivity without exposing unrelated data.
- Proof needs: authorization expectation, exact exposed field/data class, minimum sample, affected role/scope, and redaction notes.
- Common weak spots: stack traces, API keys, private comments, team metadata, support tickets, object enumeration, cloud storage listings.

## Business Logic

- Write the intended invariant before testing: who may do what, in which state, how often, and under whose approval.
- Try short sequences that skip, reorder, replay, or split workflow steps.
- Proof needs: normal workflow baseline, bypass sequence, final invalid state, affected business/security rule, and no production abuse.
- Common weak spots: billing, coupons, refunds, invitations, approvals, ownership transfer, quotas, order lookup, cancellation history.

## Whitebox Source-To-Sink

- Identify route handlers, auth middleware, object scoping, serializers, parsers, URL fetchers, template/render sinks, command/process calls, and dependency versions.
- Trace controllable input to reachable sinks; validate guards at the sink, not only at the route or UI.
- Proof needs: source, sink, missing guard, reachable route/feature, local reproduction or deployed-version evidence, and constrained impact.
- Common weak spots: parser libraries, dependency CVEs, middleware gaps, serializer overexposure, background jobs, webhook handlers.

## Race And State Consistency

- Focus on single-use tokens, balance changes, coupon redemption, invite acceptance, file uploads, and state transitions.
- Keep concurrency tests low-volume and local when possible.
- Proof needs: baseline single action, bounded parallel/replay action, final inconsistent state, and cleanup notes.
- Common weak spots: redemption, payments, uploads, deletion/restore, rate-limited actions, queued jobs.

## Cloud, Recon, And Misconfiguration

- Prefer passive discovery: DNS, certificates, public repos, documented domains, exposed panels, storage endpoints, and takeover candidates.
- Prove control or exposure safely; do not access third-party/customer data.
- Proof needs: asset source, scope status, misconfiguration condition, safe control/exposure proof, and affected boundary.
- Common weak spots: subdomain takeover, exposed Grafana/Jenkins/Kubernetes panels, public buckets, leaked tokens, stale DNS, debug environments.
