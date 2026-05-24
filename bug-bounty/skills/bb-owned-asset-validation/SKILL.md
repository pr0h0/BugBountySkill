---
name: bb-owned-asset-validation
description: Use when live bug bounty validation requires tester-owned assets, accounts, repositories, organizations, tenants, packages, API keys, or role pairs; when checking whether a private GitHub repo is publicly exposed; or when moving from passive/source/local proof to supervised live proof.
---

# BB Owned Asset Validation

## Goal

Convert "I own this" into a narrow, auditable live-validation plan before any live API/browser testing.

## Required Gate

Do not test a live target until these are recorded:

1. Program and scope source URL.
2. Exact owned assets: accounts, orgs, repos, tenants, packages, apps, API keys, devices, or test data.
3. Role matrix: baseline role, attacker role, victim/control role, and object ownership.
4. Allowed workflow and endpoint families.
5. Request budget, rate limits, and stop conditions.
6. Data handling: synthetic data only, no third-party data, no raw secrets in artifacts.
7. Rollback or cleanup plan for any state-changing action.

If any item is missing, stop at passive review, source review, local reproduction, or ask the user for the missing owned asset.

## GitHub Private Repo Exposure

For user-owned GitHub repositories, prefer the deterministic checker to test public exposure without credentials:

```bash
python3 ../../scripts/owned_repo_public_access_check.py owner/repo \
  --branch main \
  --commit <known-owned-commit-sha> \
  --path <known-owned-file-path> \
  --format markdown \
  --output reports/<repo>-public-access-check.md
```

Use `--format json` when another script will consume results. The checker uses unauthenticated public URLs only and omits response bodies from output.

Treat results as:

- `fail`: public exposure was observed and needs manual confirmation with minimal evidence.
- `pass`: required public surfaces were closed; optional inconclusive probes may still be listed.
- `inconclusive`: a required probe was rate-limited, redirected unexpectedly, or failed without a status.

## Validation Ladder

Label every candidate before drafting a bounty report:

| Level | Meaning |
| --- | --- |
| `static candidate` | Source or traffic suggests risk, but behavior is not reproduced. |
| `local hardening` | Local/mocked proof shows defense-in-depth concern only. |
| `practical local PoC` | Local app or lab demonstrates real exploit behavior. |
| `owned live proof` | Approved live test on tester-owned assets proves the boundary. |
| `bounty-grade` | Scope, impact, evidence, and program rules support submission. |
| `closed-no-finding` | Evidence does not support a reportable vulnerability. |

Only call a live target finding `bounty-grade` after owned live proof or an explicit program rule accepting source/local proof.

## Output Shape

```markdown
## Owned Asset Gate
## Scope And Rules
## Assets And Roles
## Allowed Test Plan
## Request Budget And Stop Conditions
## Data Handling
## Validation Ladder Level
## Next Safe Step
```

## References

Use `../../scripts/owned_repo_public_access_check.py` for private repository exposure checks.
Use `../../scripts/workspace_batch_evidence_check.py` before finalizing multiple workspaces.
Use `../../assets/templates/validation-ladder.md` when a report needs the ladder copied into the workspace.
