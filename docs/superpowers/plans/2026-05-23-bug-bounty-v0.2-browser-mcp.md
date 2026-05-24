# Bug Bounty v0.2 Browser MCP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add browser-assisted MCP support to the bug bounty plugin.

**Architecture:** Plugin-level `.mcp.json` advertises Playwright and Chrome DevTools MCP servers. A new browser skill owns mode selection and safety policy; existing stage skills only route browser work to that skill.

**Tech Stack:** Codex plugin manifest, MCP JSON config, Playwright MCP, Chrome DevTools MCP, Codex skills.

---

### Task 1: Plugin MCP Config

**Files:**
- Modify: `bug-bounty/.codex-plugin/plugin.json`
- Create: `bug-bounty/.mcp.json`
- Create: `bug-bounty/mcp/playwright-local.json`

- [ ] Bump plugin version to `0.2.0`.
- [ ] Add `"mcpServers": "./.mcp.json"` to the manifest.
- [ ] Add `playwright-local` and `chrome-devtools` MCP server entries.
- [ ] Configure Playwright for isolated localhost validation.

### Task 2: Browser Skill

**Files:**
- Create: `bug-bounty/skills/bb-browser-assisted-testing/SKILL.md`
- Create: `bug-bounty/skills/bb-browser-assisted-testing/agents/openai.yaml`
- Create: `bug-bounty/skills/bb-browser-assisted-testing/references/browser-policy.md`
- Create: `bug-bounty/skills/bb-browser-assisted-testing/references/devtools-attach.md`

- [ ] Initialize the skill with `init_skill.py`.
- [ ] Author the browser mode workflow and stop conditions.
- [ ] Add concise references for no-bypass policy and DevTools attach setup.

### Task 3: Stage Skill Updates

**Files:**
- Modify: `bug-bounty/skills/bug-bounty-orchestrator/SKILL.md`
- Modify: `bug-bounty/skills/bb-initial-assessment/SKILL.md`
- Modify: `bug-bounty/skills/bb-web-audit/SKILL.md`
- Modify: `bug-bounty/skills/bb-local-docker-lab/SKILL.md`
- Modify: `bug-bounty/skills/bb-vuln-validation/SKILL.md`
- Modify: `bug-bounty/skills/bb-report-writing/SKILL.md`

- [ ] Route browser tasks to `bb-browser-assisted-testing`.
- [ ] Add stop-condition language for CAPTCHA and bot challenges.
- [ ] Keep stage skills concise.

### Task 4: Setup And Validation

**Files:**
- Validate: `bug-bounty/`
- Validate: `bug-bounty/skills/*`

- [ ] Try adding Playwright MCP with `codex mcp add`.
- [ ] Try adding Chrome DevTools MCP with `codex mcp add`.
- [ ] Run MCP package help commands.
- [ ] Run plugin and skill validators.
