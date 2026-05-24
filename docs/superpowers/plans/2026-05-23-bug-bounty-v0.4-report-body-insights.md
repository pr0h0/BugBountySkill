# Bug Bounty v0.4 Report Body Insights Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add body-derived public report insights to the bug bounty plugin.

**Architecture:** A body analyzer reads public markdown reports from a temporary checkout and emits only derived signal JSON plus concise markdown lessons. Stage skills reference those derived insights when users ask for real-world methods and proof expectations.

**Tech Stack:** Python standard library, Codex plugin manifest, Codex skills, markdown references, JSON generated assets.

---

### Task 1: Body Analyzer

**Files:**
- Create: `bug-bounty/scripts/analyze_public_report_bodies.py`
- Generate: `bug-bounty/assets/data/report-body-insights.json`
- Generate: `bug-bounty/assets/data/report-body-insights.md`

- [ ] Parse public markdown report files from a provided directory.
- [ ] Strip template metadata and code blocks for keyword analysis.
- [ ] Emit only derived method, discovery, evidence, surface, and section signals.
- [ ] Include report URLs and titles as examples without storing report bodies.

### Task 2: Skill Wiring

**Files:**
- Modify: `bug-bounty/.codex-plugin/plugin.json`
- Modify: `bug-bounty/skills/bb-public-report-mining/SKILL.md`
- Modify: relevant stage `SKILL.md` files
- Modify: `bug-bounty/assets/templates/report.md`

- [ ] Bump plugin to `0.4.0`.
- [ ] Add body-insight assets to public report mining.
- [ ] Teach stage skills to use body-derived lessons.
- [ ] Add violated-boundary and baseline comparison prompts to the report template.

### Task 3: Validate

**Files:**
- Validate: `bug-bounty/`
- Validate: `bug-bounty/skills/*`
- Validate: `bug-bounty/scripts/*.py`

- [ ] Run sample body analysis.
- [ ] Run full body analysis.
- [ ] Run plugin and skill validators.
- [ ] Confirm generated assets do not store full report bodies or payload blocks.
