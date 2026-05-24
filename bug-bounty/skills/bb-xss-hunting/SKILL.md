---
name: bb-xss-hunting
description: Use when hunting or validating authorized XSS, HTML injection, DOM injection, unsafe markdown/rich-text rendering, CSP/sanitizer gaps, stored/reflected script execution, or client-side render issues in web apps, APIs that feed browsers, emails, previews, or admin views.
---

# BB XSS Hunting

## Goal

Find browser-executable injection by proving the render context, affected viewer, storage/reflection path, and impact with minimal safe evidence.

## Workflow

1. Confirm authorized scope, environment, account roles, and whether browser automation is allowed.
2. Inventory untrusted text surfaces: profile fields, comments, search, rich text, markdown, file names, uploaded previews, email templates, admin moderation, SPA routes, link previews, and API fields consumed by UI.
3. Trace each candidate from input to renderer. Identify whether output is text, attribute, URL, script, style, SVG, markdown, or HTML.
4. Check defenses: escaping, sanitizer, trusted-types/CSP, markdown filters, link rewriting, iframe sandboxing, and template boundaries.
5. Use the smallest harmless proof that distinguishes plain rendering from execution. Do not spam payload variants on live targets.
6. Capture affected viewer role, browser evidence, DOM/console/network observations, and screenshot only when it clarifies impact.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

Use `bb-browser-assisted-testing` when proof needs DOM state, browser execution, screenshots, console output, or CSP behavior.

## Evidence Needs

- Injection point and exact field or parameter.
- Storage/reflection path.
- Render context and affected viewer.
- CSP/sanitizer behavior.
- Baseline safe rendering versus unsafe behavior.
- Redactions and action count.

## Stop Conditions

Stop on CAPTCHA, bot checks, account lockout warnings, rate-limit prompts, customer data, or script behavior that could affect other users. Switch to local proof or owned assets.

## References

Use `../../assets/data/category-playbooks.md`, `../../assets/data/report-body-insights.md`, and `../../assets/templates/validation-ladder.md`.
