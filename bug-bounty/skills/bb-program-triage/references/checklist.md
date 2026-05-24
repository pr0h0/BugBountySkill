# Program Triage Checklist

- Does the program publish safe harbor or authorization language?
- Are wildcard domains clearly in scope or explicitly restricted?
- Are auth, payment, email, support, and third-party integrations testable?
- Are denial-of-service, social engineering, physical attacks, spam, and privacy-invasive tests excluded?
- Can the user create realistic low-privilege accounts?
- Is there an API, mobile backend, GraphQL endpoint, OAuth flow, SSO flow, upload path, webhook flow, or admin-adjacent workflow?
- Is local source available for whitebox review?
- Are duplicate rates likely high because the scope is tiny or heavily tested?
