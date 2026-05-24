# GraphQL Authorization Report Template

## Title

GraphQL `<query/mutation>` exposes or modifies `<object>` without proper authorization.

## Violated Boundary

Resolver-level object, role, or tenant authorization.

## Required Evidence

- Schema or captured operation name.
- Authorized baseline operation.
- Unauthorized operation with variables.
- Nested fields or mutation side effect that bypasses expected checks.
- Role, tenant, object ID, and minimal response excerpt.

## Reproduction Outline

1. Identify the query or mutation and required variables.
2. Run as an authorized role to establish baseline.
3. Run as an unauthorized role or tenant.
4. Compare list/detail/update/delete/export behavior if applicable.

## Impact Prompt

Tie the GraphQL response or mutation to private data exposure, privilege misuse, or business workflow compromise.
