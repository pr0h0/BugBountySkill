# Whitebox Audit Checklist

- Locate route definitions before reading individual handlers deeply.
- Locate auth and tenant middleware and confirm it is applied to every sensitive route.
- Search for direct object lookups that omit owner, organization, or permission predicates.
- Search for sinks: filesystem writes, process execution, network fetches, template rendering, SQL fragments, redirects, deserialization, archive extraction.
- Review background jobs and webhook handlers because they often skip browser-facing assumptions.
- Check dependency and framework versions only as starting points; confirm reachable impact in code.
- Convert each candidate into a minimal local reproduction before reporting.
- For solo repository-wide work, keep a coverage ledger with `fully read`, `sampled`, `deferred`, and `not applicable` statuses.
- Record safety-mode or environment-disabled branches separately from default-runtime findings.
- Validate browser render sinks by tracing attacker-controlled data through storage/API/model layers into the exact template or DOM write.
- For parser, archive, and file upload paths, capture both the source line and the runtime mode needed to reach the sink.
