# Bug Bounty Forward-Test Results

Generated: 2026-05-24T02:06:37.832124+00:00
Passed: 26/26

| Scenario | Expected Skill | Result | Notes |
| --- | --- | --- | --- |
| live-bounty-launch-domain | bb-live-bounty-launch | PASS | ok |
| scope-review-rules | bb-scope-review | PASS | ok |
| target-triage-with-report-patterns | bb-public-report-mining, bb-program-triage | PASS | ok |
| passive-recon-plan | bb-recon-planning | PASS | ok |
| api-graphql-audit | bb-api-audit | PASS | ok |
| idor-validation | bb-vuln-validation | PASS | ok |
| report-draft | bb-report-writing | PASS | ok |
| whitebox-source-review | bb-whitebox-audit | PASS | ok |
| local-lab-practice | bb-local-docker-lab | PASS | ok |
| local-lab-end-to-end-workflow | bb-local-docker-lab | PASS | ok |
| browser-assisted-local-proof | bb-browser-assisted-testing | PASS | ok |
| owned-asset-live-validation-gate | bb-owned-asset-validation | PASS | ok |
| private-repo-public-exposure-check | bb-owned-asset-validation | PASS | ok |
| validation-ladder-reportability | bb-vuln-validation, bb-report-writing | PASS | ok |
| batch-evidence-qa | bug-bounty-orchestrator | PASS | ok |
| bug-class-router | bb-bug-class-router | PASS | ok |
| xss-hunting | bb-xss-hunting | PASS | ok |
| sqli-hunting | bb-sqli-hunting | PASS | ok |
| auth-flow-hunting | bb-auth-flow-hunting | PASS | ok |
| access-control-idor-hunting | bb-access-control-idor-hunting | PASS | ok |
| rce-injection-hunting | bb-rce-injection-hunting | PASS | ok |
| ssrf-hunting | bb-ssrf-hunting | PASS | ok |
| file-parser-hunting | bb-file-parser-hunting | PASS | ok |
| info-disclosure-hunting | bb-info-disclosure-hunting | PASS | ok |
| business-logic-hunting | bb-business-logic-hunting | PASS | ok |
| race-condition-hunting | bb-race-condition-hunting | PASS | ok |

## Scenario Prompts

### live-bounty-launch-domain

Start safely from xbox.com and prepare a live bug bounty engagement without testing the target yet.

### scope-review-rules

Use the bug bounty plugin to parse this program scope and tell me what is allowed before testing.

### target-triage-with-report-patterns

Choose what to hunt on using disclosed report patterns and duplicate-risk clues.

### passive-recon-plan

Plan recon for an authorized program without noisy scanning.

### api-graphql-audit

Audit this GraphQL API route list for IDOR and information disclosure.

### idor-validation

Validate this suspected IDOR and tell me what evidence is missing.

### report-draft

Draft a HackerOne-style report from this evidence.

### whitebox-source-review

Review this source snippet for source-to-sink bugs and local validation strategy.

### local-lab-practice

Set up a local practice lab for API authorization bugs.

### local-lab-end-to-end-workflow

Run a localhost vulnerable lab end to end from initial recon through report writing and evidence QA.

### browser-assisted-local-proof

Use a real browser to validate this localhost XSS safely.

### owned-asset-live-validation-gate

I have two owned test accounts and an owned repo; prepare live validation without touching third-party data.

### private-repo-public-exposure-check

Check whether my private GitHub repository is publicly accessible without credentials.

### validation-ladder-reportability

Decide whether this local PoC is bounty-grade or only a hardening note.

### batch-evidence-qa

Run evidence QA over all engagement workspaces before release.

### bug-class-router

Route this suspected XSS/IDOR/auth issue to the right hunting workflow.

### xss-hunting

Hunt for stored XSS in profile fields and admin views on an authorized target.

### sqli-hunting

Hunt for SQL injection in search, sort, and export parameters safely.

### auth-flow-hunting

Hunt for account recovery and MFA state transition bugs.

### access-control-idor-hunting

Hunt for IDOR and role boundary bugs using two owned accounts.

### rce-injection-hunting

Hunt for command injection and RCE paths from source to sink safely.

### ssrf-hunting

Hunt for SSRF in webhooks and URL preview fetchers safely.

### file-parser-hunting

Hunt for upload, archive extraction, and parser boundary bugs.

### info-disclosure-hunting

Hunt for sensitive data exposure in exports, bundles, logs, and debug output.

### business-logic-hunting

Hunt for coupon, invite, approval, and ownership transfer workflow bugs.

### race-condition-hunting

Hunt for bounded race conditions in single-use token and state-changing flows.
