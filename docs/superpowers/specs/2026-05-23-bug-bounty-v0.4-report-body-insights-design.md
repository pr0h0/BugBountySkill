# Bug Bounty v0.4 Report Body Insights Design

## Goal

Upgrade the `bug-bounty` plugin from metadata-only public report intelligence to body-derived public report insights.

## Scope

Analyze public markdown report bodies from a temporary local checkout, derive method, discovery, evidence, surface, and report-structure signals, and update skills so they reflect what real public reports do in practice.

## Source Policy

The analyzer may read public report bodies during local processing, but plugin assets must not store full report text, payload blocks, screenshots, attachments, secrets, or private data. Store only counts, report URLs, titles, short lessons, and derived signal tags.

## Skill Changes

Teach the mining, web, API, whitebox, local validation, vulnerability validation, and report-writing skills to load `assets/data/report-body-insights.md` when the user asks what hunters actually did or what proof similar public reports used.

## Validation

Run the analyzer on a sample and on the full public markdown corpus, then validate plugin manifest, skills, scripts, generated data, and placeholder scans.
