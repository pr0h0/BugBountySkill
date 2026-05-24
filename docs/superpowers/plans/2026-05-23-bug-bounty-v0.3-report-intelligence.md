# Bug Bounty v0.3 Report Intelligence Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a public disclosed-report metadata and pattern layer to the bug bounty plugin.

**Architecture:** Source-specific collectors normalize public report indexes into one deduplicated metadata file. A summarizer derives category counts, hunting prompts, validation prompts, and report-writing patterns that stage skills can load only when relevant.

**Tech Stack:** Python standard library, Codex plugin manifest, Codex skills, markdown references, JSON/CSV generated assets.

---

### Task 1: Report Collector

**Files:**
- Create: `bug-bounty/scripts/collect_public_reports.py`
- Create: `bug-bounty/assets/data/source-notes.json`

- [ ] Implement source fetchers for public HackerOne report metadata indexes.
- [ ] Normalize records into a shared schema.
- [ ] Deduplicate records by canonical report URL.
- [ ] Support `--limit` for small validation runs and full refreshes.
- [ ] Emit JSON and CSV outputs under `bug-bounty/assets/data/`.

### Task 2: Pattern Summarizer

**Files:**
- Create: `bug-bounty/scripts/summarize_report_patterns.py`
- Create: `bug-bounty/assets/data/public-report-patterns.md`

- [ ] Read the normalized JSON index.
- [ ] Count platforms, programs, categories, vulnerability types, and bounty metadata.
- [ ] Derive concise hunt prompts and validation prompts from category families.
- [ ] Write a markdown summary suitable for skill references.

### Task 3: Public Report Mining Skill

**Files:**
- Create: `bug-bounty/skills/bb-public-report-mining/SKILL.md`
- Create: `bug-bounty/skills/bb-public-report-mining/agents/openai.yaml`
- Create: `bug-bounty/skills/bb-public-report-mining/references/source-policy.md`

- [ ] Add a skill that triggers when users ask to mine disclosed reports, compare against public examples, or refresh the report corpus.
- [ ] Document source and copyright constraints.
- [ ] Route category-specific audit work back to the existing stage skills.

### Task 4: Stage Skill Wiring

**Files:**
- Modify: `bug-bounty/.codex-plugin/plugin.json`
- Modify: `bug-bounty/skills/bug-bounty-orchestrator/SKILL.md`
- Modify: `bug-bounty/skills/bb-program-triage/SKILL.md`
- Modify: `bug-bounty/skills/bb-web-audit/SKILL.md`
- Modify: `bug-bounty/skills/bb-api-audit/SKILL.md`
- Modify: `bug-bounty/skills/bb-whitebox-audit/SKILL.md`
- Modify: `bug-bounty/skills/bb-vuln-validation/SKILL.md`
- Modify: `bug-bounty/skills/bb-report-writing/SKILL.md`

- [ ] Bump plugin version to `0.3.0`.
- [ ] Add `bb-public-report-mining` to the orchestrator router.
- [ ] Point stage skills to the generated report pattern asset when real-world disclosed-report guidance is useful.

### Task 5: Generate And Validate

**Files:**
- Generate: `bug-bounty/assets/data/public-report-index.json`
- Generate: `bug-bounty/assets/data/public-report-index.csv`
- Generate: `bug-bounty/assets/data/public-report-patterns.md`

- [ ] Run a sample collection and summary.
- [ ] Run a full collection and summary.
- [ ] Run plugin and skill validators.
- [ ] Confirm generated data contains metadata and derived summaries, not full report bodies.
