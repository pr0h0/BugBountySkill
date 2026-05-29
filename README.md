# Bug Bounty Codex Plugin

Bug Bounty is a local Codex plugin for authorized bug bounty research. It packages stage-based workflows, bug-class hunting skills, public report intelligence, local lab support, evidence checks, and report-writing templates.

The plugin is designed for scoped, permissioned testing. It emphasizes passive-first recon, owned-asset validation, low-volume validation, evidence redaction, and reportability checks.

## Current Version

`1.1.0+codex.20260524125344`

The `+codex...` suffix is a local cachebuster used so Codex reinstalls the latest local plugin instead of reusing an older cached copy.

## What It Includes

- Live bounty launch guards and scope review.
- Program triage, recon planning, initial assessment, web/API/browser testing, whitebox review, and local Docker lab validation.
- Bug-class router plus focused skills for XSS, SQLi, auth, IDOR/access control, RCE/injection, SSRF, parser/file handling, info disclosure, business logic, and race conditions.
- Public disclosed-report metadata, derived body insights, related-report search, and compact category playbooks.
- Engagement workspace scaffolding, finding templates, validation-ladder templates, and evidence QA scripts.
- Forward tests and evaluator scripts for release gates.

## Repository Layout

```text
.
├── bug-bounty/                  # Codex plugin source
│   ├── .codex-plugin/           # Plugin manifest
│   ├── assets/                  # Data, templates, lab metadata, eval artifacts
│   ├── mcp/                     # MCP server config files
│   ├── scripts/                 # Utility, eval, workspace, and QA scripts
│   ├── skills/                  # Codex skill definitions
│   └── tests/                   # Unit tests for release gates
├── docs/superpowers/            # Development specs and implementation plans
└── bug-bounty-test-runs/        # Ignored local/generated engagement workspaces
```

`bug-bounty-test-runs/` is intentionally ignored. It contains local lab workspaces, screenshots, cloned targets, and other generated evidence from development/testing.

## Install In Codex

The personal marketplace flow expects this plugin to be available at `~/plugins/bug-bounty`.

```bash
mkdir -p ~/plugins ~/.agents/plugins
ln -s /home/pr0h0/Projects/BugBountySkill/bug-bounty ~/plugins/bug-bounty
python3 - <<'PY'
import json
from pathlib import Path

path = Path.home() / ".agents" / "plugins" / "marketplace.json"
entry = {
    "name": "bug-bounty",
    "source": {"source": "local", "path": "./plugins/bug-bounty"},
    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
    "category": "Engineering",
}
if path.exists():
    payload = json.loads(path.read_text())
else:
    payload = {"name": "personal", "interface": {"displayName": "Personal"}, "plugins": []}
plugins = payload.setdefault("plugins", [])
for index, plugin in enumerate(plugins):
    if isinstance(plugin, dict) and plugin.get("name") == "bug-bounty":
        plugins[index] = entry
        break
else:
    plugins.append(entry)
path.write_text(json.dumps(payload, indent=2) + "\n")
PY
codex plugin add bug-bounty@personal
```

If the symlink already exists, verify it points at this repository before installing:

```bash
ls -la ~/plugins/bug-bounty
```

The personal marketplace file must exist at:

```text
~/.agents/plugins/marketplace.json
```

If `codex` is not available on PATH in the shell, install globally by ensuring the same two files
Codex reads at startup:

```toml
# ~/.codex/config.toml
[plugins."bug-bounty@personal"]
enabled = true
```

```json
{
  "name": "personal",
  "interface": {
    "displayName": "Personal"
  },
  "plugins": [
    {
      "name": "bug-bounty",
      "source": {
        "source": "local",
        "path": "./plugins/bug-bounty"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Engineering"
    }
  ]
}
```

## Reinstall After Changes

When changing the plugin locally, update the Codex cachebuster and reinstall:

```bash
python3 /home/pr0h0/.codex/skills/.system/plugin-creator/scripts/update_plugin_cachebuster.py bug-bounty
codex plugin add bug-bounty@personal
```

Then start a new Codex thread/session so the updated skills and MCP config are loaded.

Verify the installed version:

```bash
codex plugin list | rg 'bug-bounty@personal'
```

## Validation

Run these from the repository root:

```bash
python3 /home/pr0h0/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py bug-bounty
python3 -m unittest discover bug-bounty/tests
python3 bug-bounty/scripts/evaluate_plugin.py --output /tmp/bug-bounty-plugin-eval.md
python3 bug-bounty/scripts/run_forward_tests.py --output /tmp/bug-bounty-forward-tests.md
```

Expected current results:

- Plugin validation: pass
- Unit tests: 11 tests pass
- Plugin evaluation: 20/20 pass
- Forward tests: 26/26 pass

## Common Commands

Create an engagement workspace:

```bash
python3 bug-bounty/scripts/new_workspace.py ExampleProgram --root bug-bounty-test-runs
```

Find related public reports:

```bash
python3 bug-bounty/scripts/find_related_reports.py "idor export access control" --limit 5
```

Parse copied scope text into structured JSON:

```bash
python3 bug-bounty/scripts/scope_to_json.py scope.md > scope.json
```

Check one workspace for missing evidence and risky secret patterns:

```bash
python3 bug-bounty/scripts/workspace_evidence_check.py bug-bounty-test-runs/example-program
```

Check multiple generated workspaces:

```bash
python3 bug-bounty/scripts/workspace_batch_evidence_check.py --root bug-bounty-test-runs --format json
```

Check owned GitHub repository public exposure without storing response bodies:

```bash
python3 bug-bounty/scripts/owned_repo_public_access_check.py OWNER REPO --format markdown
```

## Skill Map

Core orchestration and stage skills:

- `bug-bounty-orchestrator`
- `bb-live-bounty-launch`
- `bb-program-triage`
- `bb-scope-review`
- `bb-recon-planning`
- `bb-initial-assessment`
- `bb-web-audit`
- `bb-api-audit`
- `bb-browser-assisted-testing`
- `bb-whitebox-audit`
- `bb-local-docker-lab`
- `bb-public-report-mining`
- `bb-owned-asset-validation`
- `bb-vuln-validation`
- `bb-report-writing`

Bug-class routing and focused hunting skills:

- `bb-bug-class-router`
- `bb-xss-hunting`
- `bb-sqli-hunting`
- `bb-auth-flow-hunting`
- `bb-access-control-idor-hunting`
- `bb-rce-injection-hunting`
- `bb-ssrf-hunting`
- `bb-file-parser-hunting`
- `bb-info-disclosure-hunting`
- `bb-business-logic-hunting`
- `bb-race-condition-hunting`

## Example Prompts

```text
$bug-bounty Safely launch a live bounty workflow for this in-scope program.
```

```text
$bug-bounty Review this copied scope and create a conservative recon plan.
```

```text
$bug-bounty Route this hypothesis to the right bug-class hunting skill: stored HTML injection in profile names.
```

```text
$bug-bounty Create an engagement workspace and evidence checklist for a local Juice Shop lab.
```

```text
$bug-bounty Validate this suspected IDOR with two owned test accounts and draft a report.
```

## Safety Model

Use this plugin only for authorized testing. Before live validation, confirm:

- The target and test type are in scope.
- You have tester-owned accounts, assets, repositories, organizations, tenants, API keys, or role pairs when needed.
- You are not testing excluded classes such as destructive scanning, social engineering, spam, physical attacks, or third-party data access.
- You can prove impact with minimum necessary evidence.
- Tokens, cookies, secrets, private content, and unrelated personal data are redacted.

For local labs, keep proofs bounded to localhost or disposable environments. Do not connect local exploit tests to production databases, queues, storage, webhooks, email/SMS providers, or payment systems unless explicitly permitted.

## Data Assets

The plugin includes derived public-report intelligence under `bug-bounty/assets/data/`:

- `public-report-index.json` and `.csv`: metadata index for public disclosed reports.
- `public-report-patterns.md`: summarized category and proof patterns.
- `report-body-insights.json` and `.md`: derived method, evidence, surface, and lesson signals.
- `category-playbooks.md`: compact hunting playbooks by category.
- `source-notes.json`: source and content-handling policy notes.

These assets should not contain private reports, copied report bodies, attachments, secrets, payload dumps, screenshots, or personal data.

## Git Hygiene

Committed source should include:

- `bug-bounty/`
- `docs/`
- `.gitignore`
- `README.md`

Do not commit:

- `bug-bounty-test-runs/`
- `__pycache__/`
- `*.pyc`
- local `/tmp` outputs
- installed Codex cache directories under `~/.codex/plugins/cache/`
- personal marketplace state under `~/.agents/plugins/marketplace.json`
