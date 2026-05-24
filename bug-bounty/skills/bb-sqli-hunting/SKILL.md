---
name: bb-sqli-hunting
description: Use when hunting or validating authorized SQL injection or query injection in filters, search, sorting, reporting, analytics, exports, GraphQL/REST parameters, ORM/raw SQL boundaries, database errors, or source code that builds queries from user input.
---

# BB SQLi Hunting

## Goal

Find query boundary failures without destructive data access, high-volume timing loops, or broad extraction.

## Workflow

1. Confirm authorized scope, request budget, and whether only source/local testing is allowed.
2. Map query-shaped surfaces: search, filter, sort, pagination, reports, exports, admin lists, analytics, GraphQL arguments, and bulk endpoints.
3. In source review, trace user input through ORM helpers, raw SQL, string interpolation, query builders, stored procedures, and database adapters.
4. In black-box testing, compare baseline behavior to one controlled variation at a time. Watch for database error messages, query boundary changes, type confusion, or inconsistent row counts.
5. Prefer local reproduction or synthetic data. Avoid live data extraction, destructive writes, stacked queries, and repeated time-delay probes.
6. Prove impact with the minimum safe result: unauthorized predicate influence, auth bypass, row exposure, or source-to-sink trace.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Endpoint or source location.
- Query boundary and parameterized versus concatenated behavior.
- Baseline response and controlled altered response.
- Affected data class using synthetic or redacted examples.
- Non-destructive validation notes.

## Stop Conditions

Stop if validation would dump data, modify production data, stress the database, or require guessing schema at volume. Move to local/source proof.

## References

Use `bb-api-audit`, `bb-whitebox-audit`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
