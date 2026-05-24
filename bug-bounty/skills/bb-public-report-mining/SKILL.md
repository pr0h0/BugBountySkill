---
name: bb-public-report-mining
description: Mine public disclosed bug bounty report metadata, body-derived methods, and real-world validation patterns. Use when the user asks to learn from HackerOne, Bugcrowd, Intigriti, or other disclosed reports; refresh or search the local public report index; analyze public report bodies; compare a finding against real-world report patterns; estimate duplicate risk; or extract report format, discovery methods, and validation expectations from public disclosures.
---

# BB Public Report Mining

## Goal

Use public disclosed-report metadata and body-derived signals to guide authorized bug bounty work without copying full report bodies, attachments, private program content, payload dumps, or sensitive data into the workspace.

## Source Rules

- Use only public sources and bulk-friendly metadata indexes.
- Do not scrape private reports, login-only content, attachments, or undisclosed details.
- Do not reproduce full report text; use URLs, metadata, category counts, body-derived signals, and short derived summaries.
- If the user asks for platform-specific disclosure rules, browse current official docs before relying on local notes.

Read `references/source-policy.md` when collecting or expanding sources.

## Local Assets

- Metadata index: `../../assets/data/public-report-index.json`
- CSV index: `../../assets/data/public-report-index.csv`
- Pattern summary: `../../assets/data/public-report-patterns.md`
- Compact category playbooks: `../../assets/data/category-playbooks.md`
- Body-derived insights: `../../assets/data/report-body-insights.md`
- Body-derived signal JSON: `../../assets/data/report-body-insights.json`
- Source notes: `../../assets/data/source-notes.json`
- Related report search: `../../scripts/find_related_reports.py`

## Workflows

### Refresh the corpus

Run:

```bash
python3 bug-bounty/scripts/collect_public_reports.py
python3 bug-bounty/scripts/summarize_report_patterns.py
```

Use `--limit` for quick validation and `--sources reddelexc,codebygk,pwnpanda,marcotuliocnd` to restrict collection.

### Analyze public report bodies

Use a temporary local checkout of a public report archive, then run:

```bash
python3 bug-bounty/scripts/analyze_public_report_bodies.py --reports-dir /tmp/bugbounty-disclosed-reports/reports
```

The analyzer stores only derived method, discovery, evidence, surface, and section signals. It must not write report bodies, payload blocks, screenshots, or attachments into plugin assets.

### Analyze a target or program

1. Confirm the user is working inside an authorized program.
2. Load `../../assets/data/public-report-patterns.md` for metadata patterns and `../../assets/data/report-body-insights.md` for real-world method/proof patterns.
3. Compare the program, tech stack, scope type, and user workflow against compact playbooks, high-density categories, and body-derived discovery signals.
4. Return focused hypotheses and route execution to the relevant stage skill.

### Compare a suspected finding

1. Identify the vulnerability class, affected asset, role, and proof gap.
2. Search the index by category, title terms, program, or vulnerability type.
3. Use similar public metadata and body-derived proof patterns to improve title, evidence, impact, and duplicate-risk questions.
4. Hand validation to `bb-vuln-validation` or report drafting to `bb-report-writing`.

Run related-report searches with:

```bash
python3 bug-bounty/scripts/find_related_reports.py "graphql idor authorization" --method api-and-graphql,access-control-and-idor --limit 10
```

## Output Shape

```markdown
## Corpus Used
## Relevant Public Patterns
## What This Suggests
## Duplicate-Risk Questions
## Stage Skill To Use Next
## Source Notes
```
