---
name: bb-rce-injection-hunting
description: Use when hunting or validating authorized RCE, command injection, template injection, expression evaluation, deserialization, unsafe plugin/script execution, process spawning, or source-to-sink paths from user input to dangerous sinks.
---

# BB RCE Injection Hunting

## Goal

Find code or command execution paths by proving controllable input reaches a dangerous sink, preferably with local reproduction and constrained impact.

## Workflow

1. Confirm scope and prefer source/local validation before any live target proof.
2. Inventory source-to-sink paths: process execution, shell helpers, template engines, expression evaluators, deserializers, archive hooks, plugin systems, build steps, webhooks, and parser callbacks.
3. Trace controllable input, normalization, validation, escaping, environment, privileges, and feature reachability.
4. Check whether guards exist at the sink, not only at route, UI, or client boundaries.
5. Prefer local reproduction with harmless output. Do not run destructive commands, persistence, network pivoting, or payloads that affect availability.
6. For dependency/CVE issues, prove vulnerable version, reachable feature, exposed path, and program-specific impact.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Source-to-sink trace.
- Dangerous sink and missing guard.
- Reachable route or feature.
- Local reproduction or approved owned live proof.
- Constrained impact and cleanup notes.

## Stop Conditions

Stop if proof requires arbitrary command execution on production, destructive effects, persistence, credential access, internal network exploration, or service instability.

## References

Use `bb-whitebox-audit`, `bb-local-docker-lab`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
