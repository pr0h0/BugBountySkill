# Initial Assessment Checklist

- What roles exist and how are accounts provisioned?
- What objects are user-owned, organization-owned, public, or admin-only?
- Which routes mutate state or trigger external side effects?
- Which actions accept files, URLs, templates, markdown, HTML, CSV, XML, archives, or serialized data?
- Which flows rely on email links, invites, password reset, OAuth, SSO, or MFA?
- Which endpoints reveal IDs, tokens, signed URLs, or internal references?
- What can be validated locally or with test accounts before touching production-like data?
