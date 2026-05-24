# Subagent Forward-Test Report

Generated: 2026-05-23T21:10:45Z

## Subagent Coverage

Three independent fresh-agent evaluations reviewed the v0.6 plugin without editing source files:

- Scope, public-report target choice, and passive recon workflows.
- API audit, IDOR validation, report drafting, and report-intelligence assets.
- Local practice labs, browser-assisted localhost validation, and whitebox source review.

## Results

- Deterministic forward-test harness reported `9/9` passing during the review.
- API, validation, reporting, local-lab, browser, and whitebox trigger descriptions matched the expected skills.
- Browser and local-lab safety guidance was rated adequate for localhost-first validation.

## Gaps Found And Applied

- Added multi-skill forward-test expectations for target choice prompts that need both `bb-public-report-mining` and `bb-program-triage`.
- Added safety labels to related public report search output when titles or metadata imply noisy, abusive, availability-risk, social, or malware-related tactics.
- Strengthened `scope_to_json.py` with per-asset status, wildcard preservation, rate-limit notes, account notes, and disclosure-rule extraction.
- Added concrete crAPI Docker Compose setup guidance and clarified that `api-and-graphql` selects crAPI more cleanly than broad access-control filtering.
- Added explicit passive-vs-direct recon examples and a do-not-suggest list for noisy recon unless program rules allow it.
- Added a direct whitebox scope/local-only confirmation step.
- Added class-template routing guidance to report writing.

## Residual Limits

The deterministic harness checks skill/resource coverage, not the platform's real trigger dispatcher. Treat it as regression coverage plus fresh-agent review evidence, not as proof that every natural-language prompt will route perfectly.
