# Bug Bounty Plugin Design

## Goal

Create a local Codex plugin named `bug-bounty` that packages reusable skills for authorized bug bounty work from program selection through report writing.

## Scope

The first version includes skill-only workflows, shared report/evidence templates, and small deterministic helper scripts. Browser MCP support is intentionally deferred so it can be selected and configured after the core plugin is usable.

## Safety Model

Every skill must begin from authorization and scope. Skills should prefer passive review, localhost testing, and manual validation over automated remote scanning. The plugin should avoid instructions for destructive testing, persistence, evasion, credential theft, or attacks outside an explicitly authorized scope.

## Architecture

The plugin root contains `.codex-plugin/plugin.json`, a `skills/` directory, plugin-level `scripts/`, and plugin-level `assets/templates/`. Each skill has a concise `SKILL.md`, an `agents/openai.yaml`, and optional `references/` content. Shared scripts and templates stay at plugin root because they are useful across multiple skills.

## Skills

- `bug-bounty-orchestrator`: route between stages, maintain scope, evidence, assumptions, and next actions.
- `bb-program-triage`: choose programs and targets using scope, fit, reward, exclusions, and likely attack surface.
- `bb-scope-review`: extract rules of engagement, allowed assets, exclusions, rate limits, and evidence constraints.
- `bb-recon-planning`: plan passive-first recon and asset inventory without uncontrolled probing.
- `bb-initial-assessment`: prioritize application surfaces, auth flows, roles, APIs, and high-value workflows.
- `bb-web-audit`: guide manual web application testing for access control, input handling, session, upload, and business logic issues.
- `bb-api-audit`: guide REST, OpenAPI, GraphQL, and collection review.
- `bb-whitebox-audit`: trace source-to-sink risk paths and validate findings locally when possible.
- `bb-local-docker-lab`: inspect repos for Docker/local run paths and produce safe localhost setup steps.
- `bb-vuln-validation`: reproduce, assess impact, collect evidence, and avoid unsafe tests.
- `bb-report-writing`: produce concise vulnerability reports with impact, repro steps, evidence, and remediation.

## Validation

Run plugin validation on the generated plugin. Run skill validation for each skill folder. Run representative helper script commands to confirm they execute and produce expected output.
