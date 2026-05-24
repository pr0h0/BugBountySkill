# Public Report Body Insights

Generated: 2026-05-23T20:11:12.563587+00:00
Reports analyzed: 9997
This is derived from public markdown reports and stores only signals, counts, URLs, titles, and short lessons. It does not store full report bodies, payloads, screenshots, or attachments.

Body word count range: min 3, median 129, max 8368.

| Method Family | Reports | Lesson | Route |
| --- | --- | --- | --- |
| injection-and-rce | 2482 | High-impact reports tie controllable input to a dangerous sink, then keep proof constrained to local or non-destructive output. | bb-whitebox-audit, bb-local-docker-lab, bb-vuln-validation |
| account-and-auth-flow | 2440 | Hunters focus on transitions: recovery, SSO, email/phone change, invite acceptance, logout, and token reuse. | bb-web-audit, bb-browser-assisted-testing, bb-vuln-validation |
| dependency-cve-and-patch-diff | 2367 | Code and dependency reports need vulnerable version proof, reachable usage, and impact in the program's deployed context. | bb-whitebox-audit, bb-local-docker-lab |
| information-disclosure-and-secrets | 2346 | Good reports prove sensitivity, authorization expectation, and exact minimum exposed sample while redacting unrelated data. | bb-web-audit, bb-api-audit, bb-vuln-validation |
| file-upload-import-parser | 2157 | Public reports repeatedly target parser boundaries, archive/path handling, generated previews, content-type trust, and import/export flows. | bb-web-audit, bb-whitebox-audit, bb-local-docker-lab |
| xss-and-client-rendering | 1639 | Reports usually prove the render path, affected viewer role, storage/reflection location, and browser execution context. | bb-web-audit, bb-browser-assisted-testing |
| api-and-graphql | 1588 | API reports frequently come from endpoint grouping, hidden mutations, nested object expansion, filters, exports, and role-matrix mismatches. | bb-api-audit |
| cloud-recon-and-misconfig | 1479 | Reports often come from passive recon plus a safe proof of control or exposure, not broad exploitation. | bb-recon-planning, bb-web-audit, bb-vuln-validation |
| access-control-and-idor | 1161 | Real reports often compare two accounts, roles, tenants, or object owners and then replay the same action against a forbidden object. | bb-web-audit, bb-api-audit, bb-vuln-validation |
| csrf-cors-redirect-cache | 873 | Impact matters: reports connect browser/proxy misbehavior to account flow compromise, token leakage, forged state changes, or poisoned responses. | bb-web-audit, bb-browser-assisted-testing, bb-vuln-validation |
| ssrf-and-url-fetch | 692 | Useful reports identify every server-side URL consumer and prove callback, internal reachability, or allowlist bypass with minimal requests. | bb-web-audit, bb-api-audit, bb-local-docker-lab |
| mobile-desktop-and-client-boundary | 606 | Client reports focus on local trust boundaries, custom protocols, exported components, update flows, and user-interaction requirements. | bb-whitebox-audit, bb-local-docker-lab, bb-vuln-validation |
| business-logic-and-workflow | 503 | These reports model the intended business rule first, then show a short sequence that violates the invariant. | bb-initial-assessment, bb-web-audit, bb-vuln-validation |
| race-and-state-consistency | 164 | Accepted reports tend to show a tiny, bounded concurrency proof and the final inconsistent state. | bb-api-audit, bb-local-docker-lab, bb-vuln-validation |

| Discovery Signal | Reports |
| --- | --- |
| manual-app-walkthrough | 4084 |
| source-code-review | 3352 |
| local-reproduction | 2717 |
| javascript-and-client-review | 2189 |
| parameter-and-id-tampering | 2106 |
| passive-recon | 702 |
| api-schema-or-traffic-review | 622 |
| error-and-debug-driven | 478 |
| role-or-account-comparison | 351 |
| callback-oast-validation | 156 |

| Evidence Signal | Reports |
| --- | --- |
| request-response | 6859 |
| steps-to-reproduce | 3998 |
| two-account-proof | 3966 |
| baseline-vs-attack | 2790 |
| browser-dom-console | 2678 |
| source-trace-or-patch | 2379 |
| screenshots-or-video | 1838 |
| redaction-awareness | 1364 |
| timing-or-resource-proof | 756 |
| callback-proof | 212 |

| Surface Signal | Reports |
| --- | --- |
| account-settings | 2435 |
| invite-and-team | 1860 |
| rest-api | 1829 |
| search-and-filter | 1414 |
| admin-and-dashboard | 1222 |
| upload-and-import | 1058 |
| export-and-reporting | 930 |
| webhook-and-integration | 253 |
| billing-and-payment | 251 |
| graphql | 173 |

| Report Section | Reports |
| --- | --- |
| report-details | 9997 |
| supporting-material | 9997 |
| impact | 5469 |
| steps | 3142 |
| summary | 1966 |
| remediation | 1004 |
| timeline | 50 |

## High-Leverage Real-World Patterns

- Many accepted reports are not exotic payload hunting; they are careful comparisons of roles, object ownership, states, and expected versus actual behavior.
- Strong submissions usually show a baseline request or UI state, one controlled change, and the resulting boundary violation.
- API and GraphQL findings cluster around hidden operations, nested object expansion, filtering/sorting/search, export endpoints, and inconsistent authz between list/detail/update/delete.
- Code-audit reports become reportable when they trace a user-controlled input to a reachable sink and include local reproduction or deployed-version evidence.
- Browser evidence is most useful when it proves render context, affected viewer, storage/reflection path, and impact without repeated live probing.
- Information disclosure reports need a sensitivity argument and redaction discipline; exposed data alone is often weak without an authorization or business-impact claim.
- Business logic reports lead with the invariant: who should be allowed to do what, when, and how the short action sequence violates that rule.

## Method Examples

### api-and-graphql

- ReDoS at wiki.cs.money graphQL endpoint (AND probably a kind of command injection) (https://hackerone.com/reports/1000567)
- Possible RCE through Windows Custom Protocol on Windows client (https://hackerone.com/reports/1001255)
- CVE-2020-14179 on https://jira.theendlessweb.com/secure/QueryComponent!Default.jspa leads to information disclosure (https://hackerone.com/reports/1003980)
- SSRF Possible through /wordpress/xmlrpc.php (https://hackerone.com/reports/1004847)

### injection-and-rce

- Unsecured Grafana instance on https://monitoring.prow-canary.k8s.io/dashboards (https://hackerone.com/reports/1000922)
- [@firebase/util] Prototype pollution (https://hackerone.com/reports/1001218)
- Possible RCE through Windows Custom Protocol on Windows client (https://hackerone.com/reports/1001255)
- Local Privilege Escalation via Backup delete (https://hackerone.com/reports/1003007)

### cloud-recon-and-misconfig

- Unsecured Grafana instance on https://monitoring.prow-canary.k8s.io/dashboards (https://hackerone.com/reports/1000922)
- Access to Unclassified / FOUO Advanced Motion Platform of █████████.mil (https://hackerone.com/reports/1003455)
- ..; bypass leading to tomcat scripts [Unauthenticated] (https://hackerone.com/reports/1004007)
- Reset password cookie leads to account takeover (https://hackerone.com/reports/1004536)

### dependency-cve-and-patch-diff

- [@firebase/util] Prototype pollution (https://hackerone.com/reports/1001218)
- Possible RCE through Windows Custom Protocol on Windows client (https://hackerone.com/reports/1001255)
- Potential HTTP Request Smuggling in nodejs (https://hackerone.com/reports/1002188)
- Local Privilege Escalation via Backup delete (https://hackerone.com/reports/1003007)

### file-upload-import-parser

- Possible RCE through Windows Custom Protocol on Windows client (https://hackerone.com/reports/1001255)
- Local Privilege Escalation via Backup delete (https://hackerone.com/reports/1003007)
- ..; bypass leading to tomcat scripts [Unauthenticated] (https://hackerone.com/reports/1004007)
- DLL Hijacking when performing operations in Acronis Secure Zone partition leading to Privilege Escalation (https://hackerone.com/reports/1004740)

### mobile-desktop-and-client-boundary

- Possible RCE through Windows Custom Protocol on Windows client (https://hackerone.com/reports/1001255)
- Local Privilege Escalation via Backup delete (https://hackerone.com/reports/1003007)
- Remote Code Execution in Basecamp Windows Electron App (https://hackerone.com/reports/1016966)
- a very long name in hey.com can prevent anyone from accessing their contacts and probably can cause denial of service (https://hackerone.com/reports/1018037)

### csrf-cors-redirect-cache

- Potential HTTP Request Smuggling in nodejs (https://hackerone.com/reports/1002188)
- Send Empty CSRF leads to log out user on [https://hosted.weblate.org/accounts/profile] (https://hackerone.com/reports/1003468)
- CORS misconfiguration which leads to the disclosure (https://hackerone.com/reports/1005374)
- Add tweet to collection CSRF (https://hackerone.com/reports/100820)

### access-control-and-idor

- Local Privilege Escalation via Backup delete (https://hackerone.com/reports/1003007)
- Possible LDAP username and password disclosed on Github (https://hackerone.com/reports/1004412)
- DLL Hijacking when performing operations in Acronis Secure Zone partition leading to Privilege Escalation (https://hackerone.com/reports/1004740)
- Identify unique user ID of all the profiles (https://hackerone.com/reports/1005020)

### xss-and-client-rendering

- XSS Reflect to POST █████ (https://hackerone.com/reports/1003433)
- Cross-site Scripting (XSS) - DOM - iqcard.informatica.com (https://hackerone.com/reports/1004833)
- All private support requests to ███████ are being disclosed at https://███████ (https://hackerone.com/reports/1004964)
- Possible DOM XSS on app.hey.com (https://hackerone.com/reports/1010132)

### account-and-auth-flow

- Send Empty CSRF leads to log out user on [https://hosted.weblate.org/accounts/profile] (https://hackerone.com/reports/1003468)
- ..; bypass leading to tomcat scripts [Unauthenticated] (https://hackerone.com/reports/1004007)
- Reset password cookie leads to account takeover (https://hackerone.com/reports/1004536)
- View another user information with IDOR vulnerability (https://hackerone.com/reports/1004745)

### information-disclosure-and-secrets

- Send Empty CSRF leads to log out user on [https://hosted.weblate.org/accounts/profile] (https://hackerone.com/reports/1003468)
- CVE-2020-14179 on https://jira.theendlessweb.com/secure/QueryComponent!Default.jspa leads to information disclosure (https://hackerone.com/reports/1003980)
- Possible LDAP username and password disclosed on Github (https://hackerone.com/reports/1004412)
- SSRF Possible through /wordpress/xmlrpc.php (https://hackerone.com/reports/1004847)

### ssrf-and-url-fetch

- SSRF Possible through /wordpress/xmlrpc.php (https://hackerone.com/reports/1004847)
- X-Forward-For Header allows to bypass access restrictions (https://hackerone.com/reports/1011767)
- Server Side Request Forgery in 'Jabber settings' in Admin Control Panel (https://hackerone.com/reports/1018568)
- Lack of quarantine macOS attribute(com.apple.quarantine) leads multiple issues including RCE (https://hackerone.com/reports/1019389)

### business-logic-and-workflow

- Able to comment/view in others support ticket at https://en.instagram-brand.com/requests/dashboard (https://hackerone.com/reports/1007988)
- Low Privileged Staff Member Can Export Billing Charges (https://hackerone.com/reports/1010835)
- Attacker can generate cancelled transctions in a user's transaction history using only Steam ID (https://hackerone.com/reports/1021776)
- Security@ email forwarding and Embedded Submission drafts can be used to obtain copy of deleted attachments from other HackerOne users (https://hackerone.com/reports/1034346)

### race-and-state-consistency

- Order lookup features of Shopify Chat Application leads to customer orders enumeration due to lack of user input validation (https://hackerone.com/reports/1017576)
- a very long name in hey.com can prevent anyone from accessing their contacts and probably can cause denial of service (https://hackerone.com/reports/1018037)
- Parallel upload hangs curl if upload file not found (https://hackerone.com/reports/1019372)
- Data race conditions reported by helgrind when performing parallel DNS queries in libcurl (https://hackerone.com/reports/1019457)

## Skill Updates To Apply

- `bb-public-report-mining`: distinguish metadata-derived and body-derived insights; load this file for method/proof questions.
- `bb-web-audit`: start with role/object/state matrices before payload lists.
- `bb-api-audit`: require endpoint grouping by object, role, tenant, and side effect; include list/detail/update/delete/export consistency checks.
- `bb-whitebox-audit`: favor source-to-sink traces that end in a safe local proof.
- `bb-vuln-validation`: require baseline, attacker action, boundary violated, and minimum evidence.
- `bb-report-writing`: write titles and impact around the violated boundary, not just the bug class.
