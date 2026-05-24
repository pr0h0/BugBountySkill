---
name: bb-scope-review
description: Parse and normalize bug bounty scope, rules of engagement, exclusions, rate limits, and disclosure requirements. Use when the user provides program rules, copied scope text, target lists, or asks whether an asset or test type is allowed.
---

# BB Scope Review

## Goal

Turn program rules into a conservative working scope before testing begins.

## Workflow

1. Extract source URL, timestamp, allowed assets, forbidden assets, allowed test types, forbidden test types, rate limits, account rules, and disclosure rules.
2. Treat ambiguous assets as out of scope until confirmed.
3. Identify third-party services and shared infrastructure that require extra caution.
4. Produce a normalized scope table and a short list of blocking questions.
5. Use `../../scripts/scope_to_json.py` when the user has pasted scope into a file and wants a starter JSON artifact.

## Decision Rules

- If a root domain is in scope but wildcards are not explicit, do not assume every subdomain is allowed.
- If a feature touches payments, email, SMS, production data, or third parties, require explicit permission before testing side effects.
- If a test could degrade availability, consume resources, or affect other users, keep it out unless the rules explicitly allow it.

## Output Shape

```markdown
## Scope Source
## In Scope
## Out Of Scope
## Allowed Testing
## Restrictions
## Ambiguities
## Safe Next Step
```

## Reference

Read `references/checklist.md` for extraction fields.
