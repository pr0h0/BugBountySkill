---
name: bb-access-control-idor-hunting
description: Use when hunting or validating authorized IDOR, BOLA, broken access control, tenant isolation, object ownership, role permission, team/org membership, admin boundary, export visibility, or list/detail/update/delete mismatches.
---

# BB Access Control IDOR Hunting

## Goal

Find object and action authorization failures by comparing roles, owners, tenants, and operations with two accounts or owned assets.

## Workflow

1. Confirm authorized accounts, role pairs, tenants, orgs, repos, projects, and synthetic objects with `bb-owned-asset-validation` when needed.
2. Build an object-action-role matrix for list, detail, create, update, delete, invite, export, search, report, and admin actions.
3. Create baseline objects for owner, same-tenant non-owner, different-tenant non-owner, lower-privilege role, and admin/control where allowed.
4. Compare UI gating against direct API behavior. Check sibling operations, nested objects, exports, filters, pagination, and GraphQL resolvers.
5. Prove the smallest boundary violation: forbidden actor, target object, expected denial, actual data or state change.
6. Stop after impact is proven; avoid browsing unrelated customer data.
7. Assign the validation ladder level and hand off to `bb-vuln-validation`.

## Evidence Needs

- Object-action-role matrix.
- Two accounts or explicit role/tenant comparison.
- Target object ownership.
- Baseline allowed request and unauthorized request.
- Expected denial versus actual result.

## Stop Conditions

Stop if only unowned data can prove impact, if the action is destructive, or if repeated enumeration would be needed. Use synthetic objects.

## References

Use `bb-api-audit`, `bb-web-audit`, `../../assets/data/category-playbooks.md`, and `../../assets/templates/validation-ladder.md`.
