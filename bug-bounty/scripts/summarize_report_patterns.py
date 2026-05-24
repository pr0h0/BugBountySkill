#!/usr/bin/env python3
"""Summarize a public bug bounty report metadata index into reusable patterns."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = BASE_DIR / "assets" / "data" / "public-report-index.json"
DEFAULT_OUTPUT = BASE_DIR / "assets" / "data" / "public-report-patterns.md"

CATEGORY_GUIDANCE = {
    "access-control": {
        "hunt": "Build an object-action-role matrix. Compare list/detail/update/delete/export behavior across owners, roles, teams, and tenants.",
        "proof": "Show the unauthorized role or tenant, the exact object ID, the expected denial, and the actual data or state change.",
        "skills": "bb-web-audit, bb-api-audit, bb-vuln-validation",
    },
    "authentication": {
        "hunt": "Map account recovery, invite, SSO, MFA, session, email/phone change, and OAuth/OIDC transitions.",
        "proof": "Show the attacker starting state, missing verification step, victim-independent impact, and session/account result.",
        "skills": "bb-web-audit, bb-api-audit, bb-browser-assisted-testing",
    },
    "xss-client-injection": {
        "hunt": "Trace user-controlled text through renderers, markdown, rich text, file previews, emails, admin views, and SPA routing.",
        "proof": "Show the injection point, storage/reflection path, browser execution context, affected viewer role, and CSP or sanitizer gap.",
        "skills": "bb-web-audit, bb-browser-assisted-testing, bb-vuln-validation",
    },
    "ssrf-url-fetch": {
        "hunt": "Review URL fetchers: webhooks, importers, image fetch, PDF generation, link unfurlers, validators, and integrations.",
        "proof": "Use safe callbacks or local services. Show server-side request origin, reachable class of internal target, and allowlist bypass root cause.",
        "skills": "bb-web-audit, bb-api-audit, bb-local-docker-lab",
    },
    "injection-server-side": {
        "hunt": "Trace input into query builders, shell/process calls, template renderers, XML parsers, deserializers, and dynamic evaluators.",
        "proof": "Prefer local proof or non-destructive reads. Show source-to-sink path, controllable parameter, and constrained impact.",
        "skills": "bb-whitebox-audit, bb-local-docker-lab, bb-vuln-validation",
    },
    "file-upload-parser": {
        "hunt": "Inspect upload/import/export and parser flows, including archive extraction, image/PDF/CSV processing, metadata, and serving rules.",
        "proof": "Show accepted file, parser behavior, storage path, rendered/served result, and why type/path/content checks fail.",
        "skills": "bb-web-audit, bb-whitebox-audit, bb-local-docker-lab",
    },
    "information-disclosure": {
        "hunt": "Check debug routes, logs, exports, verbose errors, search/filter/sort, cache, frontend bundles, and private-resource references.",
        "proof": "Use synthetic data where possible. Show sensitivity, authorization expectation, minimum exposed sample, and redactions.",
        "skills": "bb-web-audit, bb-api-audit, bb-vuln-validation",
    },
    "business-logic": {
        "hunt": "Model workflow invariants around billing, limits, approval, invite, ownership transfer, quotas, and state changes.",
        "proof": "Show the rule, normal baseline, bypass sequence, final state, and business impact without abusing production systems.",
        "skills": "bb-initial-assessment, bb-web-audit, bb-vuln-validation",
    },
    "race-condition": {
        "hunt": "Look for single-use tokens, balance changes, coupon redemption, invite acceptance, and state transitions without atomic guards.",
        "proof": "Use low-volume tests and local reproduction first. Show duplicate acceptance or inconsistent final state.",
        "skills": "bb-local-docker-lab, bb-api-audit, bb-vuln-validation",
    },
    "csrf-clickjacking": {
        "hunt": "Review state-changing endpoints, SameSite behavior, unsafe GETs, missing CSRF tokens, and frameable sensitive actions.",
        "proof": "Show victim preconditions, forged action, missing browser/server defense, and visible state change.",
        "skills": "bb-web-audit, bb-browser-assisted-testing",
    },
    "open-redirect-cors-cache": {
        "hunt": "Inspect redirects, callback allowlists, CORS reflection, cache keys, Host header handling, and proxy boundaries.",
        "proof": "Tie behavior to security impact such as token leakage, account flow compromise, cache poisoning, or cross-origin data access.",
        "skills": "bb-web-audit, bb-api-audit, bb-vuln-validation",
    },
    "dos-resource": {
        "hunt": "Review parser complexity, unbounded loops, expensive queries, import jobs, and size/depth limits.",
        "proof": "Avoid live DoS. Use local or tiny controlled input to demonstrate asymptotic risk and guard absence.",
        "skills": "bb-whitebox-audit, bb-local-docker-lab",
    },
    "cloud-misconfig": {
        "hunt": "Check exposed admin panels, takeover candidates, storage permissions, CI/CD artifacts, DNS drift, and cloud metadata assumptions.",
        "proof": "Show ownership/control proof without accessing third-party data or causing service changes.",
        "skills": "bb-recon-planning, bb-web-audit, bb-vuln-validation",
    },
    "mobile-desktop-client": {
        "hunt": "Review custom protocols, deep links, local IPC, update channels, exported components, and client-side trust decisions.",
        "proof": "Show user interaction needs, affected platform, local reproduction, and boundary crossed.",
        "skills": "bb-whitebox-audit, bb-local-docker-lab",
    },
    "crypto-transport": {
        "hunt": "Inspect certificate validation, JWT/signature verification, encryption mode use, cleartext transport, and secret generation.",
        "proof": "Show the missing property and a practical consequence without exposing live secrets.",
        "skills": "bb-whitebox-audit, bb-vuln-validation",
    },
}


def load_records(path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        return {"record_count": len(payload)}, payload
    return payload, payload.get("records", [])


def top(counter: Counter[str], n: int = 15) -> list[tuple[str, int]]:
    return [(key, value) for key, value in counter.most_common(n) if key]


def money(value: Any) -> float | None:
    if isinstance(value, (int, float)):
        return float(value)
    return None


def write_table(lines: list[str], headers: list[str], rows: list[list[Any]]) -> None:
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join("---" for _ in headers) + " |")
    for row in rows:
        lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
    lines.append("")


def summarize(payload: dict[str, Any], records: list[dict[str, Any]]) -> str:
    category_counts: Counter[str] = Counter()
    program_counts: Counter[str] = Counter()
    vuln_counts: Counter[str] = Counter()
    source_counts: Counter[str] = Counter()
    severity_counts: Counter[str] = Counter()
    bounty_values: list[float] = []
    examples_by_category: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for record in records:
        for category in record.get("categories", []) or ["uncategorized"]:
            category_counts[category] += 1
            if len(examples_by_category[category]) < 3:
                examples_by_category[category].append(record)
        if record.get("program"):
            program_counts[record["program"]] += 1
        if record.get("vulnerability_type"):
            vuln_counts[record["vulnerability_type"]] += 1
        if record.get("severity"):
            severity_counts[record["severity"]] += 1
        for source in record.get("sources", []):
            source_counts[source.get("name", "unknown")] += 1
        bounty = money(record.get("bounty_amount"))
        if bounty is not None and bounty > 0:
            bounty_values.append(bounty)

    lines: list[str] = []
    lines.append("# Public Report Pattern Summary")
    lines.append("")
    lines.append(f"Generated: {dt.datetime.now(dt.UTC).isoformat()}")
    lines.append(f"Records: {len(records)}")
    lines.append(f"Input generated: {payload.get('generated_at', 'unknown')}")
    lines.append("")
    lines.append("This file summarizes public report metadata and inferred patterns. It does not contain full report bodies or attachments.")
    lines.append("")

    write_table(lines, ["Top Category", "Records"], top(category_counts, 18))
    write_table(lines, ["Top Vulnerability Type", "Records"], top(vuln_counts, 15))
    write_table(lines, ["Top Program", "Records"], top(program_counts, 15))
    write_table(lines, ["Source", "Records Referenced"], top(source_counts, 10))
    if severity_counts:
        write_table(lines, ["Severity", "Records"], top(severity_counts, 8))

    if bounty_values:
        lines.append("## Bounty Metadata")
        lines.append("")
        lines.append(f"Records with positive bounty metadata: {len(bounty_values)}")
        lines.append(f"Median positive bounty: {statistics.median(bounty_values):.2f}")
        lines.append(f"Average positive bounty: {statistics.mean(bounty_values):.2f}")
        lines.append(f"Highest positive bounty: {max(bounty_values):.2f}")
        lines.append("")

    lines.append("## Category Playbooks")
    lines.append("")
    for category, count in category_counts.most_common():
        guidance = CATEGORY_GUIDANCE.get(category)
        if not guidance:
            continue
        lines.append(f"### {category} ({count})")
        lines.append("")
        lines.append(f"- Hunt prompt: {guidance['hunt']}")
        lines.append(f"- Validation proof: {guidance['proof']}")
        lines.append(f"- Route to: {guidance['skills']}")
        examples = examples_by_category.get(category, [])
        if examples:
            lines.append("- Metadata examples:")
            for example in examples:
                title = (example.get("title") or "Untitled").replace("|", "\\|")
                program = (example.get("program") or "unknown").replace("|", "\\|")
                lines.append(f"  - {program}: {title} ({example.get('url')})")
        lines.append("")

    lines.append("## Report Writing Patterns")
    lines.append("")
    lines.append("- Strong public report titles usually include the vulnerability class, affected component, and concrete impact.")
    lines.append("- Reproduction should isolate one bug, one role, one asset, and one expected-versus-actual security property.")
    lines.append("- Impact should be stated as data exposed, action performed, boundary crossed, or invariant violated.")
    lines.append("- Evidence should be minimal and redacted: request/response excerpts, screenshots, local logs, source traces, and timestamps.")
    lines.append("- Avoid overclaiming. If impact depends on chaining, state the chain preconditions and which step is proven.")
    lines.append("")
    lines.append("## Use In Skills")
    lines.append("")
    lines.append("- `bb-program-triage`: compare programs by historical category density, duplicate risk, and target fit.")
    lines.append("- `bb-web-audit` and `bb-api-audit`: turn category playbooks into focused manual hypotheses.")
    lines.append("- `bb-whitebox-audit`: map category playbooks to source-to-sink review targets.")
    lines.append("- `bb-vuln-validation`: use validation proof prompts to decide what evidence is still missing.")
    lines.append("- `bb-report-writing`: use report writing patterns for title, impact, evidence, and remediation structure.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    payload, records = load_records(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(summarize(payload, records), encoding="utf-8")
    print(f"wrote summary for {len(records)} records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
