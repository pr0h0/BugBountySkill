# SSRF / URL Fetcher Report Template

## Title

Server-side URL fetch in `<feature>` can reach `<target class>` through `<bypass/root cause>`.

## Violated Boundary

Server-side network, callback, or URL allowlist boundary.

## Required Evidence

- Feature that accepts attacker-controlled URL.
- Safe callback/local listener evidence.
- Source IP or request metadata proving server-side fetch.
- Allowed target class and filter/allowlist weakness.
- Explicit note avoiding live internal network exploration unless authorized.

## Reproduction Outline

1. Configure a safe callback endpoint or local listener.
2. Submit the controlled URL through the feature.
3. Capture the inbound server-side request.
4. Demonstrate root cause with the minimum safe request.

## Impact Prompt

State reachable network class, metadata exposure, webhook trust abuse, or internal service access risk without overclaiming.
