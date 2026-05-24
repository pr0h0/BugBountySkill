# Bug Bounty v0.5 Hardening Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add forward testing, related-report search, compact playbooks, local practice labs, and deterministic plugin evaluation to the bug bounty plugin.

**Architecture:** Scripts operate over existing JSON/markdown assets and emit local markdown/JSON reports. Skills reference compact playbooks and lab workflows only when relevant, preserving progressive disclosure.

**Tech Stack:** Python standard library, Codex skill markdown, JSON assets, markdown generated reports.

---

### Task 1: Related Report Search

**Files:**
- Create: `bug-bounty/scripts/find_related_reports.py`

- [ ] Load `public-report-index.json` and `report-body-insights.json`.
- [ ] Score records using query terms, categories, method families, surfaces, evidence signals, program, and severity.
- [ ] Emit markdown or JSON results with report title, URL, categories, body-derived signals, and why each result matched.

### Task 2: Compact Playbooks

**Files:**
- Create: `bug-bounty/assets/data/category-playbooks.md`
- Modify: stage skills that should reference playbooks.

- [ ] Write concise playbooks for access control, auth, API/GraphQL, XSS, file/parser, SSRF, info disclosure, business logic, whitebox, race, and cloud misconfig.
- [ ] Keep payloads out; focus on workflow, evidence, and reportability.

### Task 3: Local Practice Labs

**Files:**
- Create: `bug-bounty/assets/labs/local-practice-labs.json`
- Create: `bug-bounty/skills/bb-local-docker-lab/references/practice-labs.md`
- Create: `bug-bounty/scripts/list_practice_labs.py`
- Modify: `bb-local-docker-lab/SKILL.md`

- [ ] Add safe local lab workflows and expected learning focus.
- [ ] Provide a script to list labs by category.
- [ ] Route practice requests to local lab guidance.

### Task 4: Forward-Test Harness

**Files:**
- Create: `bug-bounty/assets/eval/forward-test-scenarios.json`
- Create: `bug-bounty/scripts/run_forward_tests.py`

- [ ] Define realistic prompts for scope review, recon, API audit, IDOR validation, report writing, source review, public report mining, and local lab setup.
- [ ] Check each scenario for expected skill, required references/assets, safety guardrails, and output expectations.
- [ ] Generate `bug-bounty/assets/eval/forward-test-results.md`.

### Task 5: Plugin Evaluation

**Files:**
- Create: `bug-bounty/assets/eval/plugin-evaluation-rubric.json`
- Create: `bug-bounty/scripts/evaluate_plugin.py`
- Generate: `bug-bounty/assets/eval/plugin-evaluation.md`

- [ ] Score manifest, skills, corpus assets, search tooling, playbooks, local labs, browser safety, and evaluation coverage.
- [ ] Produce pass/fail checks and a short recommendations list.

### Task 6: Validation

**Files:**
- Validate: `bug-bounty/`
- Validate: `bug-bounty/skills/*`
- Validate: `bug-bounty/scripts/*.py`

- [ ] Run search smoke tests.
- [ ] Run forward-test harness.
- [ ] Run plugin evaluator.
- [ ] Run plugin and skill validators.
- [ ] Compile all Python scripts.
- [ ] Scan for unfinished placeholder markers.
