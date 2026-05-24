---
name: bb-browser-assisted-testing
description: Use for authorized browser-assisted bug bounty validation with Playwright MCP or Chrome DevTools MCP. Trigger when the user asks Codex to click through a target, inspect DOM/console/network behavior, capture screenshots, confirm XSS or browser-side impact, use a real browser, or handle Cloudflare, CAPTCHA, bot verification, or live-browser blockers.
---

# BB Browser Assisted Testing

## Goal

Use browser MCP tools to validate authorized findings while keeping automation low-volume, scoped, and non-evasive.

## Backend Selection

- Use `playwright-local` for localhost, Docker, staging, and controlled validation. It is configured for an isolated headed browser and localhost origins.
- Use `chrome-devtools` for live browser inspection, DevTools evidence, performance traces, console/network inspection, and user-supervised sessions.
- If local browser MCP fails because the host lacks a compatible browser runtime, use Dockerized Playwright only for localhost or controlled staging, keep `--network host` or equivalent local routing explicit, and record the MCP/browser blocker in evidence.
- Use manual browser steps when a target requires human login, MFA, CAPTCHA, Cloudflare, or other bot verification.

## Preflight

Before opening a live target, confirm:

1. Program scope source and asset are in scope.
2. Browser testing and the specific vulnerability class are allowed.
3. Test account, role, and data are safe to use.
4. Request budget is small and explicit.
5. The action will not affect payments, email/SMS, third parties, production data, or availability.

## Modes

### local-automated

Use for localhost or explicitly controlled staging. Navigate, click, inspect DOM state, review console/network evidence, and capture screenshots. Prefer this mode for source-derived findings and Docker validation.

### live-supervised

Use for remote authorized assets only after preflight. Open exact candidate URLs, perform a minimal number of actions, and collect objective evidence. Do not crawl, fuzz, brute force, or iterate payloads through the browser.

### blocked-stop-and-escalate

If CAPTCHA, Cloudflare, bot checks, login friction, account lockout, or rate limiting appears, stop automation. Ask the user to complete a normal human challenge if program rules allow it, request allowlisting or a test environment, or switch to localhost/source validation.

## XSS Confirmation

Confirm browser-side findings with the least disruptive proof:

- Prefer a unique marker, DOM mutation, console message, or controlled callback to a local listener.
- Use alert-style proof only when the program accepts it and it does not affect other users.
- Capture the exact URL, payload location, browser evidence, and whether execution required user interaction.
- Avoid repeated payload attempts on live targets.

## Prohibited Browser Behavior

Do not automate CAPTCHA solving, bot-check bypass, stealth fingerprinting, proxy rotation, challenge evasion, credential theft, session hijacking, or destructive actions. Written authorization can allow testing anti-bot logic as a separate scope item, but this skill must still not provide bypass automation.

## Output Shape

```markdown
## Browser Mode
## Scope Check
## Backend
## Browser Runtime Or Fallback
## Exact Actions
## Evidence Captured
## Blockers
## Next Validation Step
```

## References

- Read `references/browser-policy.md` for browser safety and stop conditions.
- Read `references/devtools-attach.md` when connecting Chrome DevTools MCP to an existing Chrome session.
