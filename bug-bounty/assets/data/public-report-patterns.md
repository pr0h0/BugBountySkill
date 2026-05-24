# Public Report Pattern Summary

Generated: 2026-05-23T19:50:24.535345+00:00
Records: 14833
Input generated: 2026-05-23T19:50:19.360554+00:00

This file summarizes public report metadata and inferred patterns. It does not contain full report bodies or attachments.

| Top Category | Records |
| --- | --- |
| uncategorized | 4158 |
| xss-client-injection | 3320 |
| information-disclosure | 2706 |
| injection-server-side | 2207 |
| access-control | 1915 |
| authentication | 1172 |
| file-upload-parser | 881 |
| business-logic | 849 |
| csrf-clickjacking | 819 |
| cloud-misconfig | 816 |
| open-redirect-cors-cache | 718 |
| dos-resource | 688 |
| crypto-transport | 537 |
| ssrf-url-fetch | 397 |
| mobile-desktop-client | 292 |
| race-condition | 125 |

| Top Vulnerability Type | Records |
| --- | --- |
| Information Disclosure | 1443 |
| Cross-site Scripting (XSS) - Generic | 986 |
| Violation of Secure Design Principles | 804 |
| Improper Authentication - Generic | 767 |
| Improper Access Control - Generic | 733 |
| Cross-site Scripting (XSS) - Reflected | 681 |
| Cross-site Scripting (XSS) - Stored | 642 |
| Cross-Site Request Forgery (CSRF) | 513 |
| Uncontrolled Resource Consumption | 501 |
| Privilege Escalation | 468 |
| Business Logic Errors | 376 |
| Insecure Direct Object Reference (IDOR) | 351 |
| Open Redirect | 342 |
| Code Injection | 337 |
| Memory Corruption - Generic | 319 |

| Top Program | Records |
| --- | --- |
| Mail.ru | 896 |
| U.S. Dept Of Defense | 896 |
| Internet Bug Bounty | 816 |
| HackerOne | 609 |
| Nextcloud | 578 |
| Shopify | 463 |
| curl | 419 |
| Node.js third-party modules | 307 |
| GitLab | 258 |
| X / xAI | 248 |
| Uber | 239 |
| GitHub Security Lab | 217 |
| New Relic | 209 |
| VK.com | 172 |
| Automattic | 166 |

| Source | Records Referenced |
| --- | --- |
| reddelexc/hackerone-reports | 14617 |
| codebygk/hackerone-bug-bounty-reports | 10000 |
| marcotuliocnd/bugbounty-disclosed-reports | 9998 |
| pwnpanda/Bug_Bounty_Reports | 421 |

| Severity | Records |
| --- | --- |
| medium | 3292 |
| low | 2076 |
| high | 1781 |
| critical | 913 |
| none | 447 |

## Bounty Metadata

Records with positive bounty metadata: 3326
Median positive bounty: 500.00
Average positive bounty: 1512.55
Highest positive bounty: 50000.00

## Category Playbooks

### xss-client-injection (3320)

- Hunt prompt: Trace user-controlled text through renderers, markdown, rich text, file previews, emails, admin views, and SPA routing.
- Validation proof: Show the injection point, storage/reflection path, browser execution context, affected viewer role, and CSP or sanitizer gap.
- Route to: bb-web-audit, bb-browser-assisted-testing, bb-vuln-validation
- Metadata examples:
  - PayPal: Bypass for #488147 enables stored XSS on https://paypal.com/signin again (https://hackerone.com/reports/510152)
  - Roblox: Subdomain Takeover to Authentication bypass (https://hackerone.com/reports/335330)
  - Glassdoor: Reflected XSS on https://www.glassdoor.com/employers/sem-dual-lp/ (https://hackerone.com/reports/846338)

### information-disclosure (2706)

- Hunt prompt: Check debug routes, logs, exports, verbose errors, search/filter/sort, cache, frontend bundles, and private-resource references.
- Validation proof: Use synthetic data where possible. Show sensitivity, authorization expectation, minimum exposed sample, and redactions.
- Route to: bb-web-audit, bb-api-audit, bb-vuln-validation
- Metadata examples:
  - HackerOne: Account takeover via leaked session cookie (https://hackerone.com/reports/745324)
  - Shopify: Github access token exposure (https://hackerone.com/reports/1087489)
  - GitLab: Arbitrary file read via the UploadsRewriter when moving and issue (https://hackerone.com/reports/827052)

### injection-server-side (2207)

- Hunt prompt: Trace input into query builders, shell/process calls, template renderers, XML parsers, deserializers, and dynamic evaluators.
- Validation proof: Prefer local proof or non-destructive reads. Show source-to-sink path, controllable parameter, and constrained impact.
- Route to: bb-whitebox-audit, bb-local-docker-lab, bb-vuln-validation
- Metadata examples:
  - GitLab: Arbitrary file read via the UploadsRewriter when moving and issue (https://hackerone.com/reports/827052)
  - Valve: RCE on Steam Client via buffer overflow in Server Info (https://hackerone.com/reports/470520)
  - X / xAI: Potential pre-auth RCE on Twitter VPN (https://hackerone.com/reports/591295)

### access-control (1915)

- Hunt prompt: Build an object-action-role matrix. Compare list/detail/update/delete/export behavior across owners, roles, teams, and tenants.
- Validation proof: Show the unauthorized role or tenant, the exact object ID, the expected denial, and the actual data or state change.
- Route to: bb-web-audit, bb-api-audit, bb-vuln-validation
- Metadata examples:
  - Shopify: Email Confirmation Bypass in myshop.myshopify.com that Leads to Full Privilege Escalation to Any Shop Owner by Taking Advantage of the Shopify SSO (https://hackerone.com/reports/791775)
  - GitLab: Account Takeover via Password Reset without user interactions (https://hackerone.com/reports/2293343)
  - Shopify: [Part II] Email Confirmation Bypass in myshop.myshopify.com that Leads to Full Privilege Escalation (https://hackerone.com/reports/796808)

### authentication (1172)

- Hunt prompt: Map account recovery, invite, SSO, MFA, session, email/phone change, and OAuth/OIDC transitions.
- Validation proof: Show the attacker starting state, missing verification step, victim-independent impact, and session/account result.
- Route to: bb-web-audit, bb-api-audit, bb-browser-assisted-testing
- Metadata examples:
  - HackerOne: Account takeover via leaked session cookie (https://hackerone.com/reports/745324)
  - Snapchat: Improper Authentication - any user can login as other user with otp/logout & otp/login (https://hackerone.com/reports/921780)
  - GitLab: Account Takeover via Password Reset without user interactions (https://hackerone.com/reports/2293343)

### file-upload-parser (881)

- Hunt prompt: Inspect upload/import/export and parser flows, including archive extraction, image/PDF/CSV processing, metadata, and serving rules.
- Validation proof: Show accepted file, parser behavior, storage path, rendered/served result, and why type/path/content checks fail.
- Route to: bb-web-audit, bb-whitebox-audit, bb-local-docker-lab
- Metadata examples:
  - GitLab: Arbitrary file read via the UploadsRewriter when moving and issue (https://hackerone.com/reports/827052)
  - Semrush: Remote Code Execution on www.semrush.com/my_reports on Logo upload (https://hackerone.com/reports/403417)
  - GSA Bounty: SQL injection in https://labs.data.gov/dashboard/datagov/csv_to_json via User-agent (https://hackerone.com/reports/297478)

### business-logic (849)

- Hunt prompt: Model workflow invariants around billing, limits, approval, invite, ownership transfer, quotas, and state changes.
- Validation proof: Show the rule, normal baseline, bypass sequence, final state, and business impact without abusing production systems.
- Route to: bb-initial-assessment, bb-web-audit, bb-vuln-validation
- Metadata examples:
  - HackerOne: Confidential data of users and limited metadata of programs and reports accessible via GraphQL (https://hackerone.com/reports/489146)
  - HackerOne: Customer private program can disclose email any users through invited via username (https://hackerone.com/reports/807448)
  - Razer: SQL Injection in https://api-my.pay.razer.com/inviteFriend/getInviteHistoryLog (https://hackerone.com/reports/811111)

### csrf-clickjacking (819)

- Hunt prompt: Review state-changing endpoints, SameSite behavior, unsafe GETs, missing CSRF tokens, and frameable sensitive actions.
- Validation proof: Show victim preconditions, forged action, missing browser/server defense, and visible state change.
- Route to: bb-web-audit, bb-browser-assisted-testing
- Metadata examples:
  - TikTok: [CSRF] TikTok Careers Portal Account Takeover (https://hackerone.com/reports/1010522)
  - Visma Public: HTML-injection in PDF-export leads to LFI (https://hackerone.com/reports/809819)
  - Shopify: CSRF on connecting Paypal as Payment Provider (https://hackerone.com/reports/807924)

### cloud-misconfig (816)

- Hunt prompt: Check exposed admin panels, takeover candidates, storage permissions, CI/CD artifacts, DNS drift, and cloud metadata assumptions.
- Validation proof: Show ownership/control proof without accessing third-party data or causing service changes.
- Route to: bb-recon-planning, bb-web-audit, bb-vuln-validation
- Metadata examples:
  - Snapchat: Exposed Kubernetes API - RCE/Exposed Creds (https://hackerone.com/reports/455645)
  - Roblox: Subdomain Takeover to Authentication bypass (https://hackerone.com/reports/335330)
  - Starbucks: JumpCloud API Key leaked via Open Github Repository. (https://hackerone.com/reports/716292)

### open-redirect-cors-cache (718)

- Hunt prompt: Inspect redirects, callback allowlists, CORS reflection, cache keys, Host header handling, and proxy boundaries.
- Validation proof: Tie behavior to security impact such as token leakage, account flow compromise, cache poisoning, or cross-origin data access.
- Route to: bb-web-audit, bb-api-audit, bb-vuln-validation
- Metadata examples:
  - PayPal: Bypass for #488147 enables stored XSS on https://paypal.com/signin again (https://hackerone.com/reports/510152)
  - Slack: Mass account takeovers using HTTP Request Smuggling on https://slackb.com/ to steal session cookies (https://hackerone.com/reports/737140)
  - PayPal: DoS on PayPal via web cache poisoning (https://hackerone.com/reports/622122)

### dos-resource (688)

- Hunt prompt: Review parser complexity, unbounded loops, expensive queries, import jobs, and size/depth limits.
- Validation proof: Avoid live DoS. Use local or tiny controlled input to demonstrate asymptotic risk and guard absence.
- Route to: bb-whitebox-audit, bb-local-docker-lab
- Metadata examples:
  - PayPal: DoS on PayPal via web cache poisoning (https://hackerone.com/reports/622122)
  - HackerOne: profile-picture name parameter with large value lead to DoS for other users and programs on the platform (https://hackerone.com/reports/764434)
  - Automattic: Denial of service to WP-JSON API by cache poisoning the CORS allow origin header (https://hackerone.com/reports/591302)

### crypto-transport (537)

- Hunt prompt: Inspect certificate validation, JWT/signature verification, encryption mode use, cleartext transport, and secret generation.
- Validation proof: Show the missing property and a practical consequence without exposing live secrets.
- Route to: bb-whitebox-audit, bb-vuln-validation
- Metadata examples:
  - Snapchat: Github Token Leaked publicly for https://github.sc-corp.net (https://hackerone.com/reports/396467)
  - Uber: [Pre-Submission][H1-4420-2019] API access to Phabricator on code.uberinternal.com from leaked certificate in git repo (https://hackerone.com/reports/591813)
  - Uber: Reflected XSS and sensitive data exposure, including payment details, on lioncityrentals.com.sg (https://hackerone.com/reports/340431)

### ssrf-url-fetch (397)

- Hunt prompt: Review URL fetchers: webhooks, importers, image fetch, PDF generation, link unfurlers, validators, and integrations.
- Validation proof: Use safe callbacks or local services. Show server-side request origin, reachable class of internal target, and allowlist bypass root cause.
- Route to: bb-web-audit, bb-api-audit, bb-local-docker-lab
- Metadata examples:
  - Lyft: My Expense Report resulted in a Server-Side Request Forgery (SSRF) on Lyft (https://hackerone.com/reports/885975)
  - Shopify: SSRF in Exchange leads to ROOT access in all instances (https://hackerone.com/reports/341876)
  - HackerOne: Server Side Request Forgery (SSRF) via Analytics Reports (https://hackerone.com/reports/2262382)

### mobile-desktop-client (292)

- Hunt prompt: Review custom protocols, deep links, local IPC, update channels, exported components, and client-side trust decisions.
- Validation proof: Show user interaction needs, affected platform, local reproduction, and boundary crossed.
- Route to: bb-whitebox-audit, bb-local-docker-lab
- Metadata examples:
  - Grab: [Grab Android/iOS] Insecure deeplink leads to sensitive information disclosure (https://hackerone.com/reports/401793)
  - Slack: Remote Code Execution in Slack desktop apps + bonus (https://hackerone.com/reports/783877)
  - Chrome: CVE-2019-5765: 1-click HackerOne account takeover on all Android devices (https://hackerone.com/reports/563870)

### race-condition (125)

- Hunt prompt: Look for single-use tokens, balance changes, coupon redemption, invite acceptance, and state transitions without atomic guards.
- Validation proof: Use low-volume tests and local reproduction first. Show duplicate acceptance or inconsistent final state.
- Route to: bb-local-docker-lab, bb-api-audit, bb-vuln-validation
- Metadata examples:
  - PlayStation: Use-After-Free In IPV6_2292PKTOPTIONS leading To Arbitrary Kernel R/W Primitives (https://hackerone.com/reports/826026)
  - Reverb.com: Race Condition allows to redeem multiple times gift cards which leads to free "money" (https://hackerone.com/reports/759247)
  - Shopify: Ability to bypass partner email confirmation to take over any store given an employee email (https://hackerone.com/reports/300305)

## Report Writing Patterns

- Strong public report titles usually include the vulnerability class, affected component, and concrete impact.
- Reproduction should isolate one bug, one role, one asset, and one expected-versus-actual security property.
- Impact should be stated as data exposed, action performed, boundary crossed, or invariant violated.
- Evidence should be minimal and redacted: request/response excerpts, screenshots, local logs, source traces, and timestamps.
- Avoid overclaiming. If impact depends on chaining, state the chain preconditions and which step is proven.

## Use In Skills

- `bb-program-triage`: compare programs by historical category density, duplicate risk, and target fit.
- `bb-web-audit` and `bb-api-audit`: turn category playbooks into focused manual hypotheses.
- `bb-whitebox-audit`: map category playbooks to source-to-sink review targets.
- `bb-vuln-validation`: use validation proof prompts to decide what evidence is still missing.
- `bb-report-writing`: use report writing patterns for title, impact, evidence, and remediation structure.
