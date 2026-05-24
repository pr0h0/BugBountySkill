# Browser Policy

## Allowed

- Validate localhost, Docker, staging, or explicitly authorized live assets.
- Use a small number of browser actions to confirm a specific hypothesis.
- Capture screenshots, console logs, network observations, DOM state, and reproduction notes.
- Let the human user complete normal login, MFA, CAPTCHA, or Cloudflare checks when allowed by the program.
- Ask the program for allowlisting, test accounts, test domains, or staging access.

## Stop Conditions

- CAPTCHA or bot verification appears.
- Cloudflare or another anti-automation challenge blocks the browser.
- The app warns about rate limits, suspicious activity, or account lockout.
- The action may send email/SMS, trigger payment, affect other users, or modify production data.
- The user cannot show written scope for the target or test type.

## Not Allowed

- CAPTCHA solving services.
- Bot challenge bypass.
- Browser stealth plugins or fingerprint manipulation.
- Proxy rotation to evade detection.
- Repeated payload mutation against a live target.
- High-volume crawling, fuzzing, or brute force through browser tools.
- Persisting access, stealing credentials, or acting on third-party accounts.

## Evidence Minimum

- Scope source and timestamp.
- Exact URL or route.
- Browser backend and mode.
- Account role and test data.
- Request count or action count.
- Screenshot or console/network/DOM evidence.
- Redactions applied.
