# Bug Bounty v0.2 Browser MCP Design

## Goal

Upgrade the `bug-bounty` plugin to v0.2 with browser-assisted validation support for authorized testing.

## Scope

Add Playwright MCP as the default browser backend for localhost and controlled staging validation. Add Chrome DevTools MCP as the live-browser inspection backend and document how to attach to a user-supervised Chrome session. Add a dedicated browser-assisted skill and update existing stage skills to route browser tasks through it.

## Browser Policy

Browser automation must start from confirmed authorization and scope. The plugin may use browser MCP tools for localhost validation, controlled browser workflows, screenshots, console/network observation, and low-volume live proof checks. It must not automate CAPTCHA solving, bot-check bypass, stealth fingerprinting, proxy rotation, or challenge evasion. CAPTCHA and bot challenges are stop conditions for automation; the next step is human-supervised completion, program allowlisting, a test environment, or local/source validation.

## MCP Backends

- `playwright-local`: Playwright MCP pinned to `@playwright/mcp@0.0.75`, configured for an isolated, headed Chromium profile and localhost/127.0.0.1 origins.
- `chrome-devtools`: Chrome DevTools MCP pinned to `chrome-devtools-mcp@1.0.1`, configured as a managed browser backend.
- Existing-session DevTools attach is documented as an optional user setup using `--browser-url=http://127.0.0.1:9222`.

## Skills

Create `bb-browser-assisted-testing` and update the orchestrator, initial assessment, web audit, local Docker lab, vuln validation, and report writing skills to use it for browser work.

## Validation

Run plugin validation, skill validation for every skill, MCP package help commands, and `codex mcp list` after attempting local Codex MCP setup.
