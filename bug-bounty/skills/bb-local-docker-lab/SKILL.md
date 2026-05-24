---
name: bb-local-docker-lab
description: Set up authorized targets locally for safer bug bounty validation and practice labs. Use when the user has source code, Dockerfile, Compose files, devcontainer config, dependency manifests, public disclosed-report validation patterns, asks to run a service on localhost before testing a remote bug bounty asset, or wants local vulnerable lab practice such as Juice Shop, crAPI, WebGoat, or DVWA.
---

# BB Local Docker Lab

## Goal

Run the target locally so hypotheses can be validated without touching production-like assets.

## Workflow

1. Inspect the repository for Docker, Compose, devcontainer, package, and env templates.
2. Run `../../scripts/docker_project_probe.py <repo>` for a quick local-run summary.
3. Identify required services, ports, env vars, seed data, and test credentials.
4. Prefer binding to `127.0.0.1` and using disposable databases.
5. If the default host port is occupied, remap only the host side to a free localhost port, for example `-p 127.0.0.1:3002:3000`, and record the adapted URL.
6. Start the smallest useful stack and record exact commands and logs.
7. Use `bb-browser-assisted-testing` with the `playwright-local` backend for localhost browser validation.
8. Hand local reproduction evidence to `bb-vuln-validation`.
9. For end-to-end lab work, copy or follow `../../assets/templates/local-lab-end-to-end-checklist.md` so recon, hypotheses, validation, evidence QA, report writing, and closeout are all tracked.

## Safety-Mode Branches

Some local labs disable dangerous parser, file-write, RCE, or browser-exploit paths when running in Docker or safety mode. When source review shows such a branch:

- Record the default local target and whether the branch is disabled there.
- Start a separate disposable unsafe/safety-disabled target only when the lab is intentionally vulnerable and local.
- Bind the unsafe target to localhost on a different port.
- Label findings validated in unsafe mode separately from default-runtime findings.
- Keep destructive actions reversible: save originals before file-write PoCs, restore them afterward, and prefer disposable containers.
- Defer DoS/RCE payloads unless the user explicitly asks and the proof can be bounded.

When local validation is based on a public report pattern, load `../../assets/data/public-report-patterns.md` and keep the proof non-destructive and locally bounded.
When the user asks for practice labs, read `references/practice-labs.md`, use `../../scripts/list_practice_labs.py` to pick a localhost workflow, use `../../assets/templates/local-lab-end-to-end-checklist.md` for the run checklist, and use `../../assets/labs/local-lab-exercises.md` for recon, audit, validation, related-report, and report-draft outputs.

## Safety Rules

Do not connect a local exploit test to production databases, queues, webhooks, storage buckets, email/SMS providers, or payment services unless the program explicitly permits it. Redact secrets from logs and reports.

For browser validation, keep services bound to `127.0.0.1` where possible and avoid reusing personal browser profiles.

## Output Shape

```markdown
## Project Signals
## Required Services
## Environment Variables
## Local Run Commands
## Validation URL
## Risks Or Blockers
```

## Reference

Read `references/checklist.md` for local setup review.
Read `references/practice-labs.md` for local vulnerable lab practice workflows.
Read `../../assets/templates/local-lab-end-to-end-checklist.md` for local lab recon -> hypotheses -> validation -> evidence QA -> report writing runs.
Read `../../assets/labs/local-lab-exercises.md` for generated local lab exercise outputs.
Read `../../assets/data/public-report-patterns.md` for local proof expectations when requested.
Read `../../assets/data/report-body-insights.md` for body-derived local reproduction patterns when requested.
