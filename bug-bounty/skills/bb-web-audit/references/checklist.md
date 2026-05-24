# Manual Web Audit Checklist

- Create two low-privilege accounts when allowed to test cross-user and cross-tenant behavior.
- Record baseline authorized behavior before changing IDs, roles, or workflow state.
- Check whether server-side authorization matches UI restrictions.
- Compare direct navigation, API calls, and browser actions for the same workflow.
- Review cookie flags, session rotation, logout behavior, and password reset token handling.
- For uploads, inspect storage location, access controls, content-type handling, and rendered output.
- For input rendering, prove impact without using disruptive popups or affecting other users.
