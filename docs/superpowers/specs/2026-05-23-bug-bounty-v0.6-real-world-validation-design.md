# Bug Bounty v0.6 Real-World Validation Design

## Goal

Upgrade the `bug-bounty` plugin with fresh-agent validation, local lab exercise workflows, engagement workspace scaffolding, finding-class report templates, and subagent/plugin-eval review artifacts.

## Scope

This pass adds workflow scaffolding and evaluation artifacts. It does not automate live-target testing, pull vulnerable Docker images by default, or bypass CAPTCHA/bot checks.

## Components

- Fresh subagent forward tests: independent read-only agents evaluate whether the right skills and resources trigger for realistic bug bounty prompts.
- Local lab workflows: generated localhost-focused exercise outputs for Juice Shop, crAPI, WebGoat, DVWA, and custom local repos.
- Engagement workspace: `new_workspace.py` creates `scope.json`, `evidence-log.md`, `targets.md`, `hypotheses.md`, `related-reports.md`, and `draft-report.md`.
- Finding templates: class-specific report templates for IDOR, GraphQL authz, XSS, SSRF, upload/parser, auth bypass/account takeover, information disclosure, and business logic.
- Review artifacts: deterministic evaluation plus subagent review summary stored under `assets/eval/`.

## Validation

Run the workspace generator, finding template presence checks, lab workflow generation, forward-test harness, evaluator, subagent review collation, plugin validator, skill validators, Python compile, and placeholder scan.
