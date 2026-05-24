# Public Report Source Policy

## Allowed

- Public metadata indexes with report URLs, titles, program names, categories, severity, dates, bounty amounts, and upvotes.
- Public repository tree metadata when only filenames are used to infer report IDs and titles.
- Temporary local processing of public report bodies when the output stores only derived signals, aggregate counts, short lessons, report titles, and source URLs.
- Official platform documentation about disclosure, report quality, and public report components.
- Aggregate summaries derived from public metadata.

## Not Allowed

- Private reports, undisclosed reports, report bodies copied into local assets, payload dumps, attachments, screenshots, secrets, tokens, personal data, or customer data.
- Automated attempts to access login-only platform content.
- CAPTCHA, bot-check, rate-limit, or access-control bypass to gather report data.
- Large verbatim excerpts from copyrighted report content.

## Refresh Checklist

1. Verify the source is public and has an obvious stable URL.
2. Prefer raw metadata files, APIs, or repository trees over HTML scraping.
3. Store source URL and generated timestamp.
4. Deduplicate by canonical report URL.
5. Keep generated summaries category-based and concise.
6. For body analysis, confirm generated assets contain only derived signals and examples, not report text.
7. Re-run skill and plugin validators after adding a new source.
