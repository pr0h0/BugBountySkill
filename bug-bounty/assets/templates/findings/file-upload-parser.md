# File Upload / Parser Report Template

## Title

`<upload/import/parser>` mishandles `<file/input>` leading to `<impact>`.

## Violated Boundary

File type, parser, path, storage, preview, or content-serving boundary.

## Required Evidence

- Accepted file/input and feature path.
- Validation expectations and actual behavior.
- Parser/storage/rendering result.
- Local proof for destructive parser or RCE-style risks.
- Cleanup and non-production safety notes.

## Reproduction Outline

1. Submit the minimal crafted test file or import data.
2. Observe parser/storage/rendering behavior.
3. Compare expected validation with actual result.
4. Capture request, response, local logs, or screenshot.

## Impact Prompt

Explain read/write/execute/render impact, affected users, and whether exploitation requires viewing or processing by another role.
