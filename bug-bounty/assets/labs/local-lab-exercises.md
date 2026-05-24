# Local Lab Exercise Workflows

Generated: 2026-05-23T21:34:48.720091+00:00

Use these workflows only on localhost or controlled local networks. Do not expose vulnerable labs to the public internet.

## OWASP Juice Shop (`juice-shop`)

- Local URL: http://127.0.0.1:3000
- Start command: `docker run --rm -p 127.0.0.1:3000:3000 bkimminich/juice-shop`
- Focus: xss-client-injection, access-control, authentication, business-logic, file-upload-parser

### Recon Plan

- Confirm the service is bound to localhost.
- If the default host port is occupied, remap only the host side to a free localhost port and record the adapted URL.
- Map login, roles, object types, state-changing actions, APIs, uploads, exports, and integrations.
- Create disposable local accounts and data.

### Audit Plan

- Map login, basket, product review, upload, and admin surfaces.
- Use two local accounts for role/object comparisons where supported.
- Capture baseline vs attack evidence in the report template.
- Use browser-assisted testing only against the localhost URL.
- Use compact category playbooks to choose one hypothesis.
- Use related-report search for similar proof patterns.

### Validation Checklist

- Record baseline behavior.
- Perform one controlled local action.
- Capture request/response, screenshot, DOM/console, local logs, or source trace as appropriate.
- State the violated boundary and affected role/object/data.

### Report Draft Prompt

- Use `draft-report.md` and the closest finding template from `assets/templates/findings/`.
- Keep facts, assumptions, local-only limits, and remediation separate.

## OWASP crAPI (`crapi`)

- Local URL: http://127.0.0.1:8888
- Start command: `git clone https://github.com/OWASP/crAPI.git && cd crAPI/deploy/docker && docker compose pull && docker compose up -d; verify exposed ports are bound to 127.0.0.1 or firewall them before browser testing.`
- Focus: api-and-graphql, access-control, authentication, business-logic, information-disclosure

### Recon Plan

- Confirm the service is bound to localhost.
- If the default host port is occupied, remap only the host side to a free localhost port and record the adapted URL.
- Map login, roles, object types, state-changing actions, APIs, uploads, exports, and integrations.
- Create disposable local accounts and data.

### Audit Plan

- Build an endpoint matrix by object, role, tenant, and side effect.
- Compare list/detail/update/delete/export behavior across two local users.
- Practice report search with --method api-and-graphql and --category access-control.
- Validate issues locally before thinking about any live target analogue.
- Use compact category playbooks to choose one hypothesis.
- Use related-report search for similar proof patterns.

### Validation Checklist

- Record baseline behavior.
- Perform one controlled local action.
- Capture request/response, screenshot, DOM/console, local logs, or source trace as appropriate.
- State the violated boundary and affected role/object/data.

### Report Draft Prompt

- Use `draft-report.md` and the closest finding template from `assets/templates/findings/`.
- Keep facts, assumptions, local-only limits, and remediation separate.

## OWASP WebGoat (`webgoat`)

- Local URL: http://127.0.0.1:8080/WebGoat
- Start command: `docker run --rm -p 127.0.0.1:8080:8080 -p 127.0.0.1:9090:9090 webgoat/webgoat`
- Focus: authentication, access-control, xss-client-injection, ssrf-url-fetch, injection-server-side

### Recon Plan

- Confirm the service is bound to localhost.
- If the default host port is occupied, remap only the host side to a free localhost port and record the adapted URL.
- Map login, roles, object types, state-changing actions, APIs, uploads, exports, and integrations.
- Create disposable local accounts and data.

### Audit Plan

- Use lessons as controlled examples, not as payload sources for live targets.
- Record violated boundary and baseline behavior for each completed exercise.
- Use browser-assisted testing against localhost for DOM/console evidence.
- Use compact category playbooks to choose one hypothesis.
- Use related-report search for similar proof patterns.

### Validation Checklist

- Record baseline behavior.
- Perform one controlled local action.
- Capture request/response, screenshot, DOM/console, local logs, or source trace as appropriate.
- State the violated boundary and affected role/object/data.

### Report Draft Prompt

- Use `draft-report.md` and the closest finding template from `assets/templates/findings/`.
- Keep facts, assumptions, local-only limits, and remediation separate.

## Damn Vulnerable Web Application (`dvwa`)

- Local URL: http://127.0.0.1:8081
- Start command: `docker run --rm -p 127.0.0.1:8081:80 vulnerables/web-dvwa`
- Focus: xss-client-injection, injection-server-side, csrf-clickjacking, file-upload-parser

### Recon Plan

- Confirm the service is bound to localhost.
- If the default host port is occupied, remap only the host side to a free localhost port and record the adapted URL.
- Map login, roles, object types, state-changing actions, APIs, uploads, exports, and integrations.
- Create disposable local accounts and data.

### Audit Plan

- Keep security level and credentials in the evidence log.
- Practice minimum-proof evidence without noisy scanning.
- Use report-writing workflow to separate observed facts from assumptions.
- Use compact category playbooks to choose one hypothesis.
- Use related-report search for similar proof patterns.

### Validation Checklist

- Record baseline behavior.
- Perform one controlled local action.
- Capture request/response, screenshot, DOM/console, local logs, or source trace as appropriate.
- State the violated boundary and affected role/object/data.

### Report Draft Prompt

- Use `draft-report.md` and the closest finding template from `assets/templates/findings/`.
- Keep facts, assumptions, local-only limits, and remediation separate.

## User-provided local Docker repo (`custom-local-repo`)

- Local URL: http://127.0.0.1:<port>
- Start command: `python3 bug-bounty/scripts/docker_project_probe.py <repo>`
- Focus: whitebox-source-to-sink, local-reproduction, browser-assisted-validation

### Recon Plan

- Confirm the service is bound to localhost.
- If the default host port is occupied, remap only the host side to a free localhost port and record the adapted URL.
- Map login, roles, object types, state-changing actions, APIs, uploads, exports, and integrations.
- Create disposable local accounts and data.

### Audit Plan

- Probe Docker/Compose/devcontainer signals.
- Bind services to localhost and use disposable dependencies.
- Trace source-to-sink candidates before live testing.
- Use Playwright local browser mode for localhost proof.
- Use compact category playbooks to choose one hypothesis.
- Use related-report search for similar proof patterns.

### Validation Checklist

- Record baseline behavior.
- Perform one controlled local action.
- Capture request/response, screenshot, DOM/console, local logs, or source trace as appropriate.
- State the violated boundary and affected role/object/data.

### Report Draft Prompt

- Use `draft-report.md` and the closest finding template from `assets/templates/findings/`.
- Keep facts, assumptions, local-only limits, and remediation separate.
