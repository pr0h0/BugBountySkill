# API Audit Checklist

- Build a matrix of endpoint, method, object, required role, observed role, and side effect.
- Test one object with owner, non-owner same tenant, non-owner different tenant, and unauthenticated state where allowed.
- Compare HTTP status codes and response bodies for existence leaks.
- Check whether updates accept fields not present in the UI.
- Review export, report, search, and analytics endpoints for excessive data exposure.
- Inspect API tokens, webhook secrets, signed URLs, and callback validation.
- Keep request volume low and avoid brute forcing IDs.
