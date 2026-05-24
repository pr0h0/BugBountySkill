---
name: bb-live-bounty-launch
description: Safely start a live bug bounty workflow from a domain, company, product, or program name. Use when the user says to audit, test, hunt on, launch an agent for, or start bug bounty work against a real public target such as xbox.com, example.com, a vendor name, or a bounty program, and scope has not already been normalized in the current workspace.
---

# BB Live Bounty Launch

## Goal

Convert a user-supplied real-world target into a verified, conservative bug bounty engagement launch package without testing the target yet.

## Operating Rule

Treat the supplied domain, company, product, or program name as untrusted until official program scope is verified. Do not test, crawl, fuzz, brute force, log in, browser-automate, exploit, or validate against live target assets during this skill. Direct live testing requires a separate user approval checkpoint after scope and rules are recorded.

## Workflow

1. Extract the user-supplied target and classify it as a domain, product, company, or program hint.
2. Find official program sources first:
   - vendor security or vulnerability disclosure page
   - bounty platform program page
   - official safe harbor, rules of engagement, coordinated disclosure, and program guideline pages
   - official product documentation only when it clarifies scope or test-account setup
3. Prefer current official sources. Use web search when the source may have changed, and cite the URLs used.
4. If no official scope or safe harbor source is found, stop with a "no testing authorization found" result and suggest only generic learning or local-lab practice.
5. Normalize the scope:
   - program owner and program URL
   - in-scope assets exactly as written
   - out-of-scope assets and vulnerability classes
   - allowed test types and explicit prohibitions
   - test account, device, paid-plan, and data-handling guidance
   - reporting path and disclosure rules
6. Create or update an engagement workspace with `../../scripts/new_workspace.py <program-or-domain>` when the user wants artifacts or the launch will continue past this turn.
7. Fill or summarize `scope.json`, `targets.md`, `evidence-log.md`, and `notes/next-actions.md` with the official source URLs, timestamp, assumptions, and safety limits.
8. Produce a passive-only recon plan using `bb-recon-planning`. Keep it to official docs, public disclosed reports, search results, public code/package references, and manual reading.
9. End with an approval checkpoint before any direct target traffic beyond reading official policy pages. If the next step needs live validation, route first to `bb-owned-asset-validation` to record owned assets, roles, request budget, data handling, and stop conditions.

## Hard Stops

Stop and ask the user for clarification or authorization when:

- the domain is not explicitly listed in scope
- only a parent company or product family is in scope
- scope says a service is eligible but does not map cleanly to the supplied domain
- testing would touch payments, email/SMS, customer data, third-party systems, production integrations, or availability
- CAPTCHA, Cloudflare, bot checks, rate limits, account lockout, or abuse warnings appear
- the user asks to "do the rest" in a way that implies live exploitation without an approval checkpoint

## Prohibited During Launch

- no active scanning
- no automated crawling
- no fuzzing
- no brute force
- no credential attacks
- no CAPTCHA or bot-check bypass
- no exploitation or vulnerability validation against live assets
- no access, modification, or exfiltration of customer data
- no denial-of-service, stress, or availability testing

## Stage Handoff

Use the narrowest next skill after launch:

- Scope is unclear: `bb-scope-review`
- Program choice needs comparison: `bb-program-triage`
- Public disclosure patterns are useful: `bb-public-report-mining`
- Passive plan is needed: `bb-recon-planning`
- User approves a supervised walkthrough: `bb-initial-assessment` and `bb-browser-assisted-testing`
- User provides owned accounts, repositories, organizations, tenants, packages, apps, API keys, or role pairs for live proof: `bb-owned-asset-validation`
- User has source or a local build: `bb-whitebox-audit` and `bb-local-docker-lab`
- A suspected issue already exists: `bb-vuln-validation`

## Output Shape

```markdown
## Launch Decision
## Official Program Sources
## Scope Normalization
## Safety Guardrails
## Workspace
## Passive Recon Plan
## Approval Checkpoint
## Next Prompt
```

## Example Next Prompt

```text
$superpowers $bb-recon-planning

Using the normalized scope in this workspace, create a passive-only recon plan.
Do not send direct traffic to live target assets, crawl, fuzz, log in, or use browser automation.
Separate confirmed in-scope assets from assumptions and stop before testing.
```
