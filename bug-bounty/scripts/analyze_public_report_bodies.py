#!/usr/bin/env python3
"""Analyze public report markdown bodies and emit derived bug bounty patterns."""

from __future__ import annotations

import argparse
import datetime as dt
import itertools
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_JSON = BASE_DIR / "assets" / "data" / "report-body-insights.json"
DEFAULT_MD = BASE_DIR / "assets" / "data" / "report-body-insights.md"

METHOD_FAMILIES = {
    "access-control-and-idor": {
        "keywords": ["idor", "access control", "authorization", "permission", "privilege escalation", "forced browsing", "tenant", "object id", "user id", "admin user", "read-only", "owner"],
        "lesson": "Real reports often compare two accounts, roles, tenants, or object owners and then replay the same action against a forbidden object.",
        "skill": "bb-web-audit, bb-api-audit, bb-vuln-validation",
    },
    "account-and-auth-flow": {
        "keywords": ["account takeover", "password reset", "otp", "2fa", "mfa", "saml", "oauth", "openid", "login", "signup", "session", "cookie", "remember me", "email confirmation"],
        "lesson": "Hunters focus on transitions: recovery, SSO, email/phone change, invite acceptance, logout, and token reuse.",
        "skill": "bb-web-audit, bb-browser-assisted-testing, bb-vuln-validation",
    },
    "xss-and-client-rendering": {
        "keywords": ["xss", "cross-site scripting", "cross site scripting", "dom xss", "stored xss", "reflected xss", "html injection", "script execution", "csp", "sanitize", "markdown"],
        "lesson": "Reports usually prove the render path, affected viewer role, storage/reflection location, and browser execution context.",
        "skill": "bb-web-audit, bb-browser-assisted-testing",
    },
    "api-and-graphql": {
        "keywords": ["graphql", "rest api", "api endpoint", "mutation", "query", "resolver", "introspection", "postman", "api/v", "endpoint", "json"],
        "lesson": "API reports frequently come from endpoint grouping, hidden mutations, nested object expansion, filters, exports, and role-matrix mismatches.",
        "skill": "bb-api-audit",
    },
    "ssrf-and-url-fetch": {
        "keywords": ["ssrf", "server-side request forgery", "webhook", "callback", "url fetch", "link preview", "metadata", "localhost", "127.0.0.1", "burp collaborator", "dns rebinding"],
        "lesson": "Useful reports identify every server-side URL consumer and prove callback, internal reachability, or allowlist bypass with minimal requests.",
        "skill": "bb-web-audit, bb-api-audit, bb-local-docker-lab",
    },
    "file-upload-import-parser": {
        "keywords": ["upload", "import", "export", "csv", "xml", "xxe", "pdf", "image", "avatar", "zip", "archive", "path traversal", "file read", "lfi", "rfi", "content-type"],
        "lesson": "Public reports repeatedly target parser boundaries, archive/path handling, generated previews, content-type trust, and import/export flows.",
        "skill": "bb-web-audit, bb-whitebox-audit, bb-local-docker-lab",
    },
    "injection-and-rce": {
        "keywords": ["sql injection", "sqli", "command injection", "os command", "code injection", "rce", "remote code execution", "template injection", "ssti", "deserialization", "ldap injection"],
        "lesson": "High-impact reports tie controllable input to a dangerous sink, then keep proof constrained to local or non-destructive output.",
        "skill": "bb-whitebox-audit, bb-local-docker-lab, bb-vuln-validation",
    },
    "business-logic-and-workflow": {
        "keywords": ["business logic", "logic bug", "workflow", "workflow bypass", "limit bypass", "coupon", "discount", "billing", "payment", "refund", "invite", "approval", "quota", "state transition"],
        "lesson": "These reports model the intended business rule first, then show a short sequence that violates the invariant.",
        "skill": "bb-initial-assessment, bb-web-audit, bb-vuln-validation",
    },
    "information-disclosure-and-secrets": {
        "keywords": ["information disclosure", "information leak", "exposure", "leak", "secret", "token", "api key", "credential", "private key", "debug", "stack trace", "error message", "pii"],
        "lesson": "Good reports prove sensitivity, authorization expectation, and exact minimum exposed sample while redacting unrelated data.",
        "skill": "bb-web-audit, bb-api-audit, bb-vuln-validation",
    },
    "cloud-recon-and-misconfig": {
        "keywords": ["subdomain takeover", "s3", "bucket", "cloud", "kubernetes", "grafana", "jenkins", "admin panel", "dns", "cname", "takeover", "misconfiguration"],
        "lesson": "Reports often come from passive recon plus a safe proof of control or exposure, not broad exploitation.",
        "skill": "bb-recon-planning, bb-web-audit, bb-vuln-validation",
    },
    "csrf-cors-redirect-cache": {
        "keywords": ["csrf", "cors", "open redirect", "redirect_uri", "cache poisoning", "web cache", "host header", "request smuggling", "crlf", "clickjacking"],
        "lesson": "Impact matters: reports connect browser/proxy misbehavior to account flow compromise, token leakage, forged state changes, or poisoned responses.",
        "skill": "bb-web-audit, bb-browser-assisted-testing, bb-vuln-validation",
    },
    "race-and-state-consistency": {
        "keywords": ["race condition", "concurrent", "parallel", "double spend", "replay", "toctou", "synchronization", "multiple requests", "limit bypass"],
        "lesson": "Accepted reports tend to show a tiny, bounded concurrency proof and the final inconsistent state.",
        "skill": "bb-api-audit, bb-local-docker-lab, bb-vuln-validation",
    },
    "dependency-cve-and-patch-diff": {
        "keywords": ["cve-", "dependency", "outdated", "version", "patch", "commit", "pull request", "github security advisory", "known vulnerability"],
        "lesson": "Code and dependency reports need vulnerable version proof, reachable usage, and impact in the program's deployed context.",
        "skill": "bb-whitebox-audit, bb-local-docker-lab",
    },
    "mobile-desktop-and-client-boundary": {
        "keywords": ["android", "ios", "mobile", "desktop", "windows client", "electron", "deeplink", "deep link", "custom protocol", "intent"],
        "lesson": "Client reports focus on local trust boundaries, custom protocols, exported components, update flows, and user-interaction requirements.",
        "skill": "bb-whitebox-audit, bb-local-docker-lab, bb-vuln-validation",
    },
}

DISCOVERY_SIGNALS = {
    "role-or-account-comparison": ["attacker account", "victim account", "two accounts", "another user", "different user", "admin account", "regular user", "read only", "as user"],
    "parameter-and-id-tampering": ["change the id", "modify the id", "parameter", "request parameter", "burp", "intercept", "repeater", "tamper", "replace"],
    "manual-app-walkthrough": ["navigate", "click", "login", "settings", "profile", "dashboard", "create", "delete", "invite"],
    "api-schema-or-traffic-review": ["graphql", "introspection", "schema", "mutation", "query", "postman", "swagger", "openapi", "api endpoint"],
    "source-code-review": ["source code", "code review", "github", "repository", "commit", "diff", "function", "method", "line"],
    "javascript-and-client-review": ["javascript", "js file", "bundle", "source map", "client-side", "dom", "localstorage", "sessionstorage"],
    "error-and-debug-driven": ["error message", "stack trace", "debug", "traceback", "exception", "verbose", "leak error"],
    "passive-recon": ["subdomain", "dns", "cname", "certificate", "github dork", "google dork", "shodan", "publicly accessible"],
    "callback-oast-validation": ["burp collaborator", "callback", "dnslog", "requestbin", "interactsh", "oast", "webhook.site"],
    "local-reproduction": ["localhost", "local instance", "docker", "poc", "proof of concept", "reproduce locally", "test environment"],
}

EVIDENCE_SIGNALS = {
    "request-response": ["request", "response", "http", "post", "get", "status code", "headers", "body"],
    "steps-to-reproduce": ["steps to reproduce", "step 1", "step 2", "reproduction", "to reproduce"],
    "screenshots-or-video": ["screenshot", "screen shot", "video", "recording", "gif"],
    "browser-dom-console": ["console", "dom", "developer tools", "alert", "document.cookie", "localstorage"],
    "baseline-vs-attack": ["expected", "actual", "before", "after", "normal", "baseline", "compare"],
    "two-account-proof": ["attacker", "victim", "user a", "user b", "another user", "different account"],
    "timing-or-resource-proof": ["response time", "duration", "timeout", "slow", "cpu", "memory", "redos"],
    "callback-proof": ["burp collaborator", "dnslog", "callback", "received request", "oast", "interactsh"],
    "source-trace-or-patch": ["source code", "commit", "patch", "diff", "pull request", "line"],
    "redaction-awareness": ["redacted", "masked", "sensitive", "private", "do not expose"],
}

STRUCTURE_SECTIONS = {
    "summary": ["summary", "description", "overview"],
    "steps": ["steps to reproduce", "reproduction", "poc", "proof of concept"],
    "impact": ["impact", "security impact"],
    "remediation": ["remediation", "recommendation", "fix", "mitigation"],
    "report-details": ["report details", "vulnerability information"],
    "timeline": ["timeline", "activity"],
    "supporting-material": ["supporting material", "evidence", "attachments", "screenshots"],
}

SURFACE_SIGNALS = {
    "graphql": ["graphql", "mutation", "resolver", "introspection"],
    "rest-api": ["api/v", "rest", "endpoint", "json"],
    "admin-and-dashboard": ["admin", "dashboard", "panel", "management"],
    "account-settings": ["settings", "profile", "email", "password", "phone"],
    "invite-and-team": ["invite", "team", "organization", "workspace", "member"],
    "billing-and-payment": ["billing", "payment", "invoice", "refund", "coupon", "subscription"],
    "upload-and-import": ["upload", "import", "avatar", "csv", "pdf"],
    "export-and-reporting": ["export", "download", "backup"],
    "webhook-and-integration": ["webhook", "integration", "callback", "oauth app", "third party"],
    "search-and-filter": ["search", "filter", "sort", "pagination", "query"],
}


def compact(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_code_blocks(text: str) -> str:
    return re.sub(r"```.*?```", " ", text, flags=re.S)


def vulnerability_content(text: str) -> str:
    match = re.search(r"^##\s+Vulnerability Information\s*$", text, re.M)
    return text[match.end() :] if match else text


def parse_report(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    filename_match = re.match(r"(\d+)_", path.name)
    report_id = filename_match.group(1) if filename_match else None
    title_match = re.search(r"^#\s+(.+)$", text, re.M)
    title = compact(title_match.group(1)) if title_match else path.stem
    url_match = re.search(r"\*\*URL\*\*:\s*(https?://\S+)", text)
    url = url_match.group(1).strip() if url_match else (f"https://hackerone.com/reports/{report_id}" if report_id else None)
    severity_match = re.search(r"\*\*Severity\*\*:\s*([^\n]+)", text)
    team_match = re.search(r"\*\*Handle\*\*:\s*([^\n]+)", text)
    headings = [compact(match.group(1)).lower().rstrip(":") for match in re.finditer(r"^#{1,6}\s+(.+)$", text, re.M)]
    vulnerability_text = vulnerability_content(text)
    body_for_keywords = strip_code_blocks(vulnerability_text).lower()
    body_all = vulnerability_text.lower()

    def detect(defs: dict[str, list[str] | dict[str, Any]], use_all: bool = False) -> list[str]:
        haystack = body_all if use_all else body_for_keywords
        found = []
        for name, spec in defs.items():
            keywords = spec["keywords"] if isinstance(spec, dict) else spec
            if any(keyword.lower() in haystack for keyword in keywords):
                found.append(name)
        return found

    sections = []
    for name, names in STRUCTURE_SECTIONS.items():
        if any(any(expected in heading for expected in names) for heading in headings):
            sections.append(name)

    return {
        "report_id": report_id,
        "title": title,
        "url": url,
        "severity": compact(severity_match.group(1)) if severity_match else None,
        "team_handle": compact(team_match.group(1)) if team_match else None,
        "word_count": len(re.findall(r"\b\w+\b", body_for_keywords)),
        "heading_count": len(headings),
        "sections": sections,
        "method_families": detect(METHOD_FAMILIES),
        "discovery_signals": detect(DISCOVERY_SIGNALS),
        "evidence_signals": detect(EVIDENCE_SIGNALS, use_all=True),
        "surface_signals": detect(SURFACE_SIGNALS),
    }


def analyze_reports(reports_dir: Path, limit: int = 0) -> list[dict[str, Any]]:
    paths = sorted(reports_dir.glob("*.md"))
    if limit > 0:
        paths = paths[:limit]
    records = []
    for path in paths:
        try:
            records.append(parse_report(path))
        except OSError:
            continue
    return records


def count_many(records: list[dict[str, Any]], key: str) -> Counter[str]:
    counter: Counter[str] = Counter()
    for record in records:
        counter.update(record.get(key, []))
    return counter


def example_records(records: list[dict[str, Any]], key: str, value: str, limit: int = 4) -> list[dict[str, str | None]]:
    examples = []
    for record in records:
        if value in record.get(key, []):
            examples.append({"report_id": record.get("report_id"), "title": record.get("title"), "url": record.get("url")})
        if len(examples) >= limit:
            break
    return examples


def top_pairs(records: list[dict[str, Any]], left_key: str, right_key: str, limit: int = 20) -> list[tuple[str, str, int]]:
    counter: Counter[tuple[str, str]] = Counter()
    for record in records:
        for left, right in itertools.product(record.get(left_key, []), record.get(right_key, [])):
            counter[(left, right)] += 1
    return [(left, right, count) for (left, right), count in counter.most_common(limit)]


def build_payload(records: list[dict[str, Any]], reports_dir: Path) -> dict[str, Any]:
    method_counts = count_many(records, "method_families")
    discovery_counts = count_many(records, "discovery_signals")
    evidence_counts = count_many(records, "evidence_signals")
    surface_counts = count_many(records, "surface_signals")
    section_counts = count_many(records, "sections")
    severity_counts = Counter(record.get("severity") for record in records if record.get("severity"))
    word_counts = sorted(record["word_count"] for record in records if record.get("word_count") is not None)
    record_summaries = [
        {
            "report_id": record.get("report_id"),
            "title": record.get("title"),
            "url": record.get("url"),
            "severity": record.get("severity"),
            "team_handle": record.get("team_handle"),
            "method_families": record.get("method_families", []),
            "discovery_signals": record.get("discovery_signals", []),
            "evidence_signals": record.get("evidence_signals", []),
            "surface_signals": record.get("surface_signals", []),
            "sections": record.get("sections", []),
            "word_count": record.get("word_count"),
        }
        for record in records
    ]
    return {
        "generated_at": dt.datetime.now(dt.UTC).isoformat(),
        "source": {
            "name": "marcotuliocnd/bugbounty-disclosed-reports",
            "url": "https://github.com/marcotuliocnd/bugbounty-disclosed-reports",
            "local_reports_dir": str(reports_dir),
        },
        "schema": {
            "stores_full_report_bodies": False,
            "stores_payloads": False,
            "analysis_method": "keyword-derived method, discovery, evidence, section, and surface signals from public markdown reports",
        },
        "report_count": len(records),
        "word_count": {
            "min": word_counts[0] if word_counts else 0,
            "median": word_counts[len(word_counts) // 2] if word_counts else 0,
            "max": word_counts[-1] if word_counts else 0,
        },
        "method_counts": dict(method_counts.most_common()),
        "discovery_counts": dict(discovery_counts.most_common()),
        "evidence_counts": dict(evidence_counts.most_common()),
        "surface_counts": dict(surface_counts.most_common()),
        "section_counts": dict(section_counts.most_common()),
        "severity_counts": dict(severity_counts.most_common()),
        "method_surface_pairs": top_pairs(records, "method_families", "surface_signals"),
        "method_evidence_pairs": top_pairs(records, "method_families", "evidence_signals"),
        "examples": {
            family: example_records(records, "method_families", family)
            for family in method_counts
        },
        "records": record_summaries,
    }


def table(headers: list[str], rows: list[list[Any]]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(str(cell).replace("|", "\\|") for cell in row) + " |")
    lines.append("")
    return lines


def render_markdown(payload: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append("# Public Report Body Insights")
    lines.append("")
    lines.append(f"Generated: {payload['generated_at']}")
    lines.append(f"Reports analyzed: {payload['report_count']}")
    lines.append("This is derived from public markdown reports and stores only signals, counts, URLs, titles, and short lessons. It does not store full report bodies, payloads, screenshots, or attachments.")
    lines.append("")
    wc = payload["word_count"]
    lines.append(f"Body word count range: min {wc['min']}, median {wc['median']}, max {wc['max']}.")
    lines.append("")
    lines.extend(table(["Method Family", "Reports", "Lesson", "Route"], [
        [name, count, METHOD_FAMILIES[name]["lesson"], METHOD_FAMILIES[name]["skill"]]
        for name, count in list(payload["method_counts"].items())[:20]
    ]))
    lines.extend(table(["Discovery Signal", "Reports"], list(payload["discovery_counts"].items())[:15]))
    lines.extend(table(["Evidence Signal", "Reports"], list(payload["evidence_counts"].items())[:15]))
    lines.extend(table(["Surface Signal", "Reports"], list(payload["surface_counts"].items())[:15]))
    lines.extend(table(["Report Section", "Reports"], list(payload["section_counts"].items())[:12]))
    lines.append("## High-Leverage Real-World Patterns")
    lines.append("")
    lines.append("- Many accepted reports are not exotic payload hunting; they are careful comparisons of roles, object ownership, states, and expected versus actual behavior.")
    lines.append("- Strong submissions usually show a baseline request or UI state, one controlled change, and the resulting boundary violation.")
    lines.append("- API and GraphQL findings cluster around hidden operations, nested object expansion, filtering/sorting/search, export endpoints, and inconsistent authz between list/detail/update/delete.")
    lines.append("- Code-audit reports become reportable when they trace a user-controlled input to a reachable sink and include local reproduction or deployed-version evidence.")
    lines.append("- Browser evidence is most useful when it proves render context, affected viewer, storage/reflection path, and impact without repeated live probing.")
    lines.append("- Information disclosure reports need a sensitivity argument and redaction discipline; exposed data alone is often weak without an authorization or business-impact claim.")
    lines.append("- Business logic reports lead with the invariant: who should be allowed to do what, when, and how the short action sequence violates that rule.")
    lines.append("")
    lines.append("## Method Examples")
    lines.append("")
    for family, examples in payload["examples"].items():
        lines.append(f"### {family}")
        lines.append("")
        for example in examples:
            lines.append(f"- {example.get('title')} ({example.get('url')})")
        lines.append("")
    lines.append("## Skill Updates To Apply")
    lines.append("")
    lines.append("- `bb-public-report-mining`: distinguish metadata-derived and body-derived insights; load this file for method/proof questions.")
    lines.append("- `bb-web-audit`: start with role/object/state matrices before payload lists.")
    lines.append("- `bb-api-audit`: require endpoint grouping by object, role, tenant, and side effect; include list/detail/update/delete/export consistency checks.")
    lines.append("- `bb-whitebox-audit`: favor source-to-sink traces that end in a safe local proof.")
    lines.append("- `bb-vuln-validation`: require baseline, attacker action, boundary violated, and minimum evidence.")
    lines.append("- `bb-report-writing`: write titles and impact around the violated boundary, not just the bug class.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reports-dir", type=Path, required=True, help="Directory containing public markdown report files.")
    parser.add_argument("--output-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--output-md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--limit", type=int, default=0, help="Analyze only the first N files; 0 means all.")
    args = parser.parse_args()

    if not args.reports_dir.is_dir():
        raise SystemExit(f"Reports directory not found: {args.reports_dir}")
    records = analyze_reports(args.reports_dir, args.limit)
    payload = build_payload(records, args.reports_dir)
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.write_text(render_markdown(payload), encoding="utf-8")
    print(f"analyzed {len(records)} reports")
    print(f"wrote {args.output_json}")
    print(f"wrote {args.output_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
