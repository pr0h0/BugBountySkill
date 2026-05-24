# Bug Bounty v0.3 Report Intelligence Design

## Goal

Upgrade the `bug-bounty` plugin to v0.3 with a reusable public report intelligence layer that helps Codex learn from disclosed bug bounty reports without copying full reports into the plugin.

## Scope

Collect public report metadata at scale from bulk-friendly sources, deduplicate it, infer vulnerability categories, generate compact pattern summaries, and teach the existing stage skills how to use those patterns during target selection, auditing, validation, and report writing.

## Source Policy

Use public, reusable sources that expose metadata or indexes, such as maintained GitHub collections and official platform documentation. Do not store full public report bodies, attachments, private program details, or content that requires bypassing access controls. Preserve source URLs and generated timestamps so the local index can be refreshed later.

## Data Model

Each report record stores source name, source URL, platform, report URL, numeric report ID when available, program, title, vulnerability type, inferred categories, bounty amount when available, upvotes when available, and short source notes. Derived references use aggregate patterns and examples from titles/categories only.

## Skills

Create `bb-public-report-mining` for collecting, searching, and summarizing public report metadata. Update the orchestrator and stage skills so they can load report-intelligence references when the user asks for real-world patterns, duplicate-risk clues, category-specific hunt ideas, validation proof expectations, or report format guidance.

## Scripts And Assets

Add `scripts/collect_public_reports.py` to fetch supported public metadata sources and emit JSON plus CSV. Add `scripts/summarize_report_patterns.py` to create markdown summaries from the local index. Store generated outputs under `assets/data/`.

## Validation

Run the collector in sample and full modes, run the summarizer, validate plugin manifest and all skills, and verify the generated data avoids full report body storage.
