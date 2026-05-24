# Local Lab End-To-End Checklist

Use this checklist for authorized localhost practice labs or local reproductions that need to move from initial scan to report writing.

## 1. Scope And Safety

- [ ] Record the local URL, container or process name, and exact startup command.
- [ ] Confirm the target is bound to `127.0.0.1` or another intentionally local interface.
- [ ] Record exclusions: non-localhost targets, production integrations, brute force, fuzzing, denial of service, and destructive checks.
- [ ] Note disposable test accounts, seed data, and any credentials that must be redacted.

## 2. Recon

- [ ] Capture a first-page baseline: title, URL, status code, screenshot, console health, and obvious navigation.
- [ ] Inventory public endpoints, robots/security policy files, API docs, static files, and exposed directories.
- [ ] Run related-report mining when a vulnerability class or product pattern is known.
- [ ] Store recon artifacts under `recon/` and log them in `evidence-log.md`.

## 3. Hypotheses

- [ ] Add one row per hypothesis in `hypotheses.md`.
- [ ] Define the violated boundary before testing: role, object ownership, tenant, render context, parser boundary, callback trust, or business invariant.
- [ ] Prioritize hypotheses that can be validated with low request volume and synthetic data.
- [ ] Mark deferred areas explicitly instead of leaving them implicit.

## 4. Validation

- [ ] Validate one hypothesis at a time.
- [ ] Capture baseline behavior before attacker or variant behavior.
- [ ] Use the narrowest proof that demonstrates impact.
- [ ] Stop after impact is proven; do not iterate exploit payloads unnecessarily.
- [ ] Route browser-dependent findings through `bb-browser-assisted-testing`.

## 5. Evidence QA

- [ ] Store request/response transcripts under `evidence/requests/`.
- [ ] Store screenshots under `evidence/screenshots/`.
- [ ] Redact tokens, cookies, authorization headers, passwords, unrelated personal data, and private content.
- [ ] Update `engagement-summary.md` with validated findings and evidence paths.
- [ ] Run `scripts/workspace_evidence_check.py <workspace>` from the plugin root and resolve missing artifacts or risky secret matches.

## 6. Report Writing

- [ ] Draft only validated findings.
- [ ] Use the closest class-specific template from `assets/templates/findings/` when applicable.
- [ ] Include deterministic reproduction steps, expected result, actual result, impact, evidence, remediation, scope notes, and safety limits.
- [ ] Keep request/response excerpts short and redacted.
- [ ] Cross-check every report artifact path before finalizing.

## 7. Closeout

- [ ] Write a short run summary in `engagement-summary.md`.
- [ ] Record plugin or workflow gaps found during the lab.
- [ ] Re-run `scripts/workspace_evidence_check.py <workspace>` after final report edits.
- [ ] Record whether the lab service was stopped or intentionally left running.
