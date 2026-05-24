# Bug Bounty v0.5 Hardening Design

## Goal

Upgrade the `bug-bounty` plugin with practical hardening: forward-test scenarios, related-report search, compact playbooks, local practice lab workflows, and deterministic plugin evaluation.

## Scope

Add local-only scripts and assets that help Codex use the existing corpus and skills more reliably. This pass does not add live target automation, CAPTCHA bypassing, or report-body storage.

## Components

- `find_related_reports.py`: Search the metadata and body-derived signal corpus by query, category, method family, surface, evidence type, program, and severity.
- `category-playbooks.md`: Concise playbooks for high-value vulnerability classes, derived from report metadata and body insights.
- Local practice lab assets: safe workflows for Juice Shop, crAPI, WebGoat, DVWA, and intentionally vulnerable local apps.
- Forward-test harness: scenario prompts and deterministic checks for routing, scope safety, report-intelligence use, evidence guidance, and local-first behavior.
- Plugin evaluation: a rubric and generated report that scores the plugin against the five hardening goals.

## Safety

All workflows must require authorization for real targets, prefer local labs for practice, and preserve the browser/CAPTCHA no-bypass policy. Public report tooling may store URLs, titles, signals, and summaries only.

## Validation

Run the related-report search on representative queries, run the forward-test harness, run the plugin evaluator, validate plugin and skills, compile scripts, and check for placeholders.
