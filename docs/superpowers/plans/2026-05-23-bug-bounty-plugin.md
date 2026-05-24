# Bug Bounty Plugin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local `bug-bounty` Codex plugin with stage-based skills, shared templates, and helper scripts.

**Architecture:** Use the official plugin scaffold for the plugin shell and the official skill scaffold for each skill. Keep stage instructions concise, put reusable detail in references only where needed, and keep MCP out of the first version.

**Tech Stack:** Codex plugin manifest, Codex skills, Markdown, YAML, Python helper scripts.

---

### Task 1: Scaffold

**Files:**
- Create: `bug-bounty/.codex-plugin/plugin.json`
- Create: `bug-bounty/skills/`
- Create: `bug-bounty/scripts/`
- Create: `bug-bounty/assets/`

- [ ] Run `python3 /home/pr0h0/.codex/skills/.system/plugin-creator/scripts/create_basic_plugin.py bug-bounty --path /home/pr0h0/Projects/BugBountySkill --with-skills --with-scripts --with-assets`.
- [ ] Update plugin manifest metadata for a bug bounty workflow plugin.

### Task 2: Initialize Skills

**Files:**
- Create: `bug-bounty/skills/*/SKILL.md`
- Create: `bug-bounty/skills/*/agents/openai.yaml`
- Create: selected `bug-bounty/skills/*/references/`

- [ ] Run `init_skill.py` once per planned skill.
- [ ] Use concise trigger descriptions in frontmatter.
- [ ] Keep instructions focused on authorized testing.

### Task 3: Shared Resources

**Files:**
- Create: `bug-bounty/scripts/new_workspace.py`
- Create: `bug-bounty/scripts/scope_to_json.py`
- Create: `bug-bounty/scripts/docker_project_probe.py`
- Create: `bug-bounty/assets/templates/report.md`
- Create: `bug-bounty/assets/templates/evidence-log.md`
- Create: `bug-bounty/assets/templates/scope.json`

- [ ] Implement deterministic scripts with `argparse`.
- [ ] Add templates used by reporting and evidence workflows.
- [ ] Run representative script checks.

### Task 4: Validation

**Files:**
- Validate: `bug-bounty/`
- Validate: `bug-bounty/skills/*`

- [ ] Run plugin validator.
- [ ] Run skill validator for each skill.
- [ ] Fix validation errors before final response.
