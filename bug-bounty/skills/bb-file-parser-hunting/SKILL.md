---
name: bb-file-parser-hunting
description: Use when hunting or validating authorized upload, import, export, archive extraction, CSV/XML/PDF/image parsing, content sniffing, file preview, attachment access, path traversal, backup restore, or parser boundary bugs.
---

# BB File Parser Hunting

## Goal

Find file, parser, and generated-preview boundary failures with local proof where possible and minimal live-side effects.

## Workflow

1. Confirm allowed file types, size limits, test data, and whether live upload/import testing is permitted.
2. Inventory upload, import, export, preview, attachment, backup restore, avatar/logo, CSV/XML/PDF/image, archive extraction, and report-generation flows.
3. Map validation layers: extension, MIME/content sniffing, parser library, metadata stripping, storage path, access control, preview renderer, and serving headers.
4. Prefer local proof for parser crashes, traversal, unsafe extraction, RCE-style risks, or format complexity.
5. On live targets, use tiny benign files and synthetic content. Avoid malware-like samples, destructive archives, oversized files, or resource exhaustion.
6. Prove accepted input, parser behavior, boundary crossed, resulting read/render/action, and failed validation.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Accepted file/input and feature path.
- Parser behavior and boundary crossed.
- Storage or rendered result.
- Access control and serving rules.
- Local proof or approved owned live proof.

## Stop Conditions

Stop if proof risks service instability, malware detection, customer file access, destructive extraction, or unbounded parser work.

## References

Use `bb-whitebox-audit`, `bb-local-docker-lab`, `bb-browser-assisted-testing`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
