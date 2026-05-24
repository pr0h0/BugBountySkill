# XSS Report Template

## Title

Stored/reflected/DOM XSS in `<surface>` executes for `<viewer role>`.

## Violated Boundary

Render context, sanitizer, CSP, or trusted content boundary.

## Required Evidence

- Injection point and exact field/parameter.
- Storage or reflection path.
- Affected viewer role and route.
- Browser evidence: DOM, console, screenshot, or non-disruptive marker.
- CSP/sanitizer behavior if relevant.

## Reproduction Outline

1. Submit a harmless unique marker in the affected input.
2. Navigate to the rendering context as the affected viewer.
3. Confirm script execution or DOM mutation safely.
4. Capture browser evidence and cleanup notes.

## Impact Prompt

Explain what the executing script can do in that viewer context: actions, data, session scope, or privileged UI access.
