# Bug Bounty v0.6 Real-World Validation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add fresh-agent validation, local lab workflow outputs, engagement workspace scaffolding, finding templates, and review artifacts.

**Architecture:** Keep generated workflow artifacts under `assets/` and deterministic scripts under `scripts/`. Existing skills reference these assets through progressive disclosure.

**Tech Stack:** Python standard library, markdown templates, JSON assets, Codex skill validation scripts, multi-agent forward testing.

---

### Task 1: Engagement Workspace

**Files:**
- Modify: `bug-bounty/scripts/new_workspace.py`
- Create: `bug-bounty/assets/templates/targets.md`
- Create: `bug-bounty/assets/templates/hypotheses.md`
- Create: `bug-bounty/assets/templates/related-reports.md`

- [ ] Generate `scope.json`, `evidence-log.md`, `targets.md`, `hypotheses.md`, `related-reports.md`, and `draft-report.md`.
- [ ] Keep old directory structure for compatibility.
- [ ] Add links from relevant skills.

### Task 2: Finding Templates

**Files:**
- Create: `bug-bounty/assets/templates/findings/*.md`
- Modify: `bug-bounty/skills/bb-report-writing/SKILL.md`
- Create: `bug-bounty/scripts/list_finding_templates.py`

- [ ] Add templates for IDOR, GraphQL authz, XSS, SSRF, upload/parser, auth bypass, information disclosure, and business logic.
- [ ] Provide a listing script.

### Task 3: Local Lab Exercise Outputs

**Files:**
- Create: `bug-bounty/assets/labs/local-lab-exercises.md`
- Create: `bug-bounty/scripts/generate_lab_exercises.py`
- Modify: `bug-bounty/skills/bb-local-docker-lab/SKILL.md`

- [ ] Generate localhost lab exercises from `local-practice-labs.json`.
- [ ] Include recon, audit, related-report, validation, and report-draft outputs.

### Task 4: Subagent Review

**Files:**
- Generate: `bug-bounty/assets/eval/subagent-forward-test-report.md`

- [ ] Run independent fresh-agent forward tests.
- [ ] Summarize findings, gaps, and fixes.

### Task 5: Evaluation Update

**Files:**
- Modify: `bug-bounty/assets/eval/plugin-evaluation-rubric.json`
- Modify: `bug-bounty/scripts/evaluate_plugin.py`
- Generate: `bug-bounty/assets/eval/plugin-evaluation.md`

- [ ] Add checks for workspace scaffolding, finding templates, lab exercises, and subagent review.

### Task 6: Validation

**Files:**
- Validate: all plugin files and scripts.

- [ ] Run representative scripts.
- [ ] Run validators and compile scripts.
- [ ] Run placeholder scan.
