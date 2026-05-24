# Business Logic Report Template

## Title

`<workflow>` can be bypassed to `<invalid state/action>`.

## Violated Boundary

Business invariant: who may do what, in which state, how often, and with whose approval.

## Required Evidence

- Normal workflow baseline.
- Intended rule or invariant.
- Short bypass sequence.
- Final invalid state or unauthorized business action.
- Safety notes avoiding production abuse.

## Reproduction Outline

1. Describe the intended workflow and rule.
2. Complete the normal baseline path.
3. Perform the minimal bypass sequence.
4. Show the invalid final state or action.

## Impact Prompt

Explain financial, authorization, workflow, quota, approval, or account/business impact in concrete terms.
