---
name: bb-program-triage
description: Evaluate and compare bug bounty programs or potential targets before testing. Use when the user wants help choosing what to hunt on, ranking programs, judging scope quality, estimating effort versus reward, using public disclosed-report patterns for target selection, or selecting an authorized asset to start with.
---

# BB Program Triage

## Goal

Rank authorized programs by fit, clarity, reachable attack surface, likely duplicate risk, and expected learning value.

## Inputs To Request

- Program links or copied rules.
- In-scope and out-of-scope assets.
- Reward table, duplicate policy, and response history if available.
- User strengths, available accounts, and preferred testing style.

## Triage Workflow

1. Reject unclear or high-risk options where scope cannot be verified.
2. Score scope clarity, asset variety, auth availability, business workflow richness, API exposure, code availability, and reward fit.
3. Penalize programs with broad exclusions, vague safe-harbor language, stale response signals, or only hardened marketing assets.
4. Recommend one primary target and one backup target.
5. Hand off to `bb-scope-review` before any recon or testing.

When the user asks what people are actually reporting, what categories fit a program, or how likely duplicates are, use `bb-public-report-mining` or read `../../assets/data/public-report-patterns.md` before scoring.

## Scoring Rubric

Use 1-5 scores:

- `scope_clarity`: Are allowed and forbidden assets obvious?
- `surface_area`: Are there meaningful apps, APIs, roles, files, or workflows?
- `research_fit`: Does it match the user's skills and available time?
- `validation_path`: Can findings be verified safely with test accounts or localhost?
- `report_value`: Would a valid issue likely meet severity and reward thresholds?

## Output Shape

```markdown
## Recommendation
## Score Table
## Why This Target
## Risks And Exclusions
## First Scope Questions
## Next Skill
```

## Reference

Read `references/checklist.md` for detailed comparison prompts.
Read `../../assets/data/public-report-patterns.md` for disclosed-report category density and program-pattern prompts.
Read `../../assets/data/report-body-insights.md` when target choice should be guided by real-world discovery methods and evidence patterns.
