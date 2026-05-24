---
name: bb-whitebox-audit
description: Perform authorized whitebox security review of source code for bug bounty or private programs. Use when the user provides a repository, code snippets, framework context, route handlers, dependency files, public disclosed-report patterns, or asks for source-to-sink tracing and local validation strategy.
---

# BB Whitebox Audit

## Goal

Find plausible, reportable vulnerabilities through source review and validate them safely.

## Workflow

1. Confirm scope, authorization, and whether the review must remain local-only before proposing validation.
2. Identify framework, routes, auth middleware, data models, background jobs, and external integrations.
3. Build source-to-sink traces for user-controlled input, object IDs, files, URLs, templates, commands, deserialization, and secrets.
4. Verify whether guards exist at the sink, not just at the UI or route level.
5. Prefer local reproduction with `bb-local-docker-lab` before testing a live asset.
6. Use `bb-bug-class-router` when a trace maps to XSS, SQLi, auth, IDOR, RCE, SSRF, file/parser, info disclosure, business logic, or race.
7. For each candidate, document preconditions, attacker role, sink, impact, and evidence plan.

## Solo Repository-Wide Mode

Use this mode when subagents are unavailable or the user asks for a solo pass:

1. Build an explicit file/surface checklist before validating findings.
2. Mark each file or surface as fully read, sampled, deferred, or not applicable.
3. Prioritize frontier coverage: routes, auth middleware, models, parser/file/network sinks, browser render sinks, and report-writing evidence paths.
4. Do not call the result exhaustive unless every in-scope file or surface was actually reviewed.
5. In the report, separate validated findings, suppressed candidates, and deferred areas.
6. When local safety mode disables dangerous code paths, route to `bb-local-docker-lab` and label any unsafe-mode validation separately from default-runtime findings.

When the user wants code-audit ideas from disclosed reports, load `../../assets/data/category-playbooks.md`, `../../assets/data/public-report-patterns.md`, and `../../assets/data/report-body-insights.md`, then map category and body-derived playbooks to concrete source-to-sink searches in the repository.

## Code Review Targets

- Authorization checks and tenant scoping.
- Request validation, mass assignment, and serializer exposure.
- File parsers, archive extraction, image/PDF processing, import/export.
- URL fetchers, webhooks, redirects, and callback verification.
- Template rendering, markdown/HTML sanitization, and content security boundaries.
- Secret handling, logging, debug routes, and environment-specific guards.
- Deployed dependency or CVE findings: prove vulnerable version, reachable code path, exposed feature, and program-specific impact.
- For source-derived issues, prefer a local proof before touching live assets.

## Output Shape

```markdown
## Codebase Map
## Candidate Findings
## Source-To-Sink Trace
## Local Validation Plan
## Live Testing Constraints
## Next Skill
```

## Reference

Read `references/checklist.md` for source review prompts.
Use `bb-bug-class-router` to route source-to-sink candidates to focused bug-class hunting.
Read `../../assets/data/category-playbooks.md` for compact whitebox source-to-sink prompts.
Read `../../assets/data/public-report-patterns.md` for disclosed report patterns that map to source review.
Read `../../assets/data/report-body-insights.md` for body-derived source review methods and proof expectations when requested.
