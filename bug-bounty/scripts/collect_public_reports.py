#!/usr/bin/env python3
"""Collect public bug bounty report metadata into a deduplicated local index."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_JSON = BASE_DIR / "assets" / "data" / "public-report-index.json"
DEFAULT_CSV = BASE_DIR / "assets" / "data" / "public-report-index.csv"

SOURCES = {
    "reddelexc": {
        "name": "reddelexc/hackerone-reports",
        "url": "https://github.com/reddelexc/hackerone-reports",
        "raw_url": "https://raw.githubusercontent.com/reddelexc/hackerone-reports/master/data.csv",
    },
    "codebygk": {
        "name": "codebygk/hackerone-bug-bounty-reports",
        "url": "https://github.com/codebygk/hackerone-bug-bounty-reports",
        "raw_url": "https://raw.githubusercontent.com/codebygk/hackerone-bug-bounty-reports/master/data/reports.json",
    },
    "pwnpanda": {
        "name": "pwnpanda/Bug_Bounty_Reports",
        "url": "https://github.com/pwnpanda/Bug_Bounty_Reports",
        "raw_url": "https://raw.githubusercontent.com/pwnpanda/Bug_Bounty_Reports/master/reports.md",
    },
    "marcotuliocnd": {
        "name": "marcotuliocnd/bugbounty-disclosed-reports",
        "url": "https://github.com/marcotuliocnd/bugbounty-disclosed-reports",
        "raw_url": "https://api.github.com/repos/marcotuliocnd/bugbounty-disclosed-reports/git/trees/main?recursive=1",
    },
}

CATEGORY_RULES = [
    ("access-control", ["idor", "access control", "authorization", "authz", "permission", "privilege escalation", "tenant", "forced browsing", "read-only", "bypass role", "admin-only"]),
    ("authentication", ["authentication bypass", "login", "password reset", "account takeover", "ato", "mfa", "2fa", "otp", "saml", "oauth", "openid", "session fixation", "session expiration"]),
    ("xss-client-injection", ["xss", "cross site scripting", "html injection", "dom", "content spoofing", "css injection", "resource injection"]),
    ("ssrf-url-fetch", ["ssrf", "server side request forgery", "url fetch", "webhook", "dns rebinding", "gopher", "metadata service"]),
    ("injection-server-side", ["sql injection", "sqli", "nosql", "command injection", "code injection", "rce", "remote code execution", "ssti", "template injection", "ldap injection", "xxe", "deserialization"]),
    ("file-upload-parser", ["upload", "file read", "file reading", "path traversal", "directory traversal", "archive", "zip", "image", "pdf", "csv", "import", "export", "activex", "active storage"]),
    ("information-disclosure", ["information disclosure", "information leak", "sensitive information", "exposure", "leak", "debug", "directory listing", "private", "secret", "token", "credential", "pii"]),
    ("business-logic", ["business logic", "workflow", "limit", "quota", "billing", "payment", "refund", "coupon", "invite", "approval", "state transition", "logic error"]),
    ("race-condition", ["race", "concurrent", "synchronization", "double spend", "time-of-check", "toctou"]),
    ("csrf-clickjacking", ["csrf", "cross site request forgery", "clickjacking", "frame", "same-site", "samesite"]),
    ("open-redirect-cors-cache", ["open redirect", "cors", "cache poisoning", "web cache", "host header", "request smuggling", "response splitting", "crlf"]),
    ("dos-resource", ["denial of service", " dos", "redos", "resource consumption", "crash", "infinite loop", "memory exhaustion"]),
    ("cloud-misconfig", ["misconfiguration", "subdomain takeover", "bucket", "s3", "grafana", "kubernetes", "cloud", "dns drift"]),
    ("mobile-desktop-client", ["android", "ios", "mobile", "desktop", "windows client", "custom protocol", "electron"]),
    ("crypto-transport", ["certificate", "tls", "cleartext", "encryption", "cryptographic", "signature", "jwt"]),
]


def fetch_text(url: str, timeout: int) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "bug-bounty-report-intelligence/0.3",
            "Accept": "application/json,text/csv,text/markdown,text/plain,*/*",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = response.read()
    return data.decode("utf-8", errors="replace")


def clean_text(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).replace("\u00a0", " ").strip()
    text = re.sub(r"\s+", " ", text)
    text = text.strip("`*_ \t\r\n")
    return text or None


def parse_int(value: Any) -> int | None:
    text = clean_text(value)
    if not text:
        return None
    match = re.search(r"-?\d+", text.replace(",", ""))
    return int(match.group(0)) if match else None


def parse_float(value: Any) -> float | None:
    text = clean_text(value)
    if not text:
        return None
    if text.lower() in {"none", "n/a", "na", "-"}:
        return None
    match = re.search(r"-?\d+(?:\.\d+)?", text.replace(",", ""))
    return float(match.group(0)) if match else None


def canonical_report_url(value: Any) -> tuple[str | None, str | None, str]:
    text = clean_text(value)
    if not text:
        return None, None, "unknown"
    match = re.search(r"(?:https?://)?(?:www\.)?hackerone\.com/reports/(\d+)", text, re.I)
    if match:
        report_id = match.group(1)
        return f"https://hackerone.com/reports/{report_id}", report_id, "hackerone"
    return text, None, "unknown"


def infer_categories(*parts: Any) -> list[str]:
    haystack = " ".join(clean_text(part) or "" for part in parts).lower()
    categories: list[str] = []
    for category, needles in CATEGORY_RULES:
        if any(needle in haystack for needle in needles):
            categories.append(category)
    return categories or ["uncategorized"]


def make_record(
    *,
    source_key: str,
    report_url: Any,
    title: Any = None,
    program: Any = None,
    vulnerability_type: Any = None,
    bounty: Any = None,
    bounty_display: Any = None,
    upvotes: Any = None,
    severity: Any = None,
    asset_type: Any = None,
    state: Any = None,
    submitted_at: Any = None,
    disclosed_at: Any = None,
    source_record_url: str | None = None,
) -> dict[str, Any] | None:
    url, report_id, platform = canonical_report_url(report_url)
    if not url:
        return None
    source = SOURCES[source_key]
    title_text = clean_text(title)
    vuln_text = clean_text(vulnerability_type)
    program_text = clean_text(program)
    bounty_amount = parse_float(bounty)
    return {
        "platform": platform,
        "report_id": report_id,
        "url": url,
        "title": title_text,
        "program": program_text,
        "vulnerability_type": vuln_text,
        "categories": infer_categories(title_text, vuln_text),
        "bounty_amount": bounty_amount,
        "bounty_display": clean_text(bounty_display) or (str(bounty_amount) if bounty_amount is not None else None),
        "upvotes": parse_int(upvotes),
        "severity": clean_text(severity),
        "asset_type": clean_text(asset_type),
        "state": clean_text(state),
        "submitted_at": clean_text(submitted_at),
        "disclosed_at": clean_text(disclosed_at),
        "sources": [
            {
                "name": source["name"],
                "url": source_record_url or source["url"],
            }
        ],
    }


def collect_reddelexc(timeout: int) -> list[dict[str, Any]]:
    text = fetch_text(SOURCES["reddelexc"]["raw_url"], timeout)
    reader = csv.DictReader(io.StringIO(text))
    records = []
    for row in reader:
        record = make_record(
            source_key="reddelexc",
            report_url=row.get("link"),
            title=row.get("title"),
            program=row.get("program"),
            vulnerability_type=row.get("vuln_type"),
            bounty=row.get("bounty"),
            bounty_display=row.get("bounty"),
            upvotes=row.get("upvotes"),
        )
        if record:
            records.append(record)
    return records


def collect_codebygk(timeout: int) -> list[dict[str, Any]]:
    data = json.loads(fetch_text(SOURCES["codebygk"]["raw_url"], timeout))
    records = []
    for item in data.get("reports", []):
        record = make_record(
            source_key="codebygk",
            report_url=item.get("url"),
            title=item.get("title"),
            program=item.get("program"),
            vulnerability_type=item.get("vulnerability_type"),
            bounty=item.get("bounty"),
            bounty_display=item.get("bounty"),
            upvotes=item.get("upvotes"),
            severity=item.get("severity"),
            asset_type=item.get("asset_type"),
            state=item.get("state"),
            submitted_at=item.get("submitted_at"),
            disclosed_at=item.get("disclosed_at"),
        )
        if record:
            records.append(record)
    return records


def collect_pwnpanda(timeout: int) -> list[dict[str, Any]]:
    text = fetch_text(SOURCES["pwnpanda"]["raw_url"], timeout)
    records = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or "hackerone.com/reports/" not in stripped:
            continue
        parts = [clean_text(part) for part in stripped.strip("|").split("|")]
        if len(parts) < 6:
            continue
        _, category, description, bounty, program, url = parts[:6]
        record = make_record(
            source_key="pwnpanda",
            report_url=url,
            title=description,
            program=program,
            vulnerability_type=category,
            bounty=bounty,
            bounty_display=bounty,
        )
        if record:
            records.append(record)
    return records


def title_from_report_path(path: str) -> tuple[str | None, str | None]:
    match = re.match(r"reports/(\d+)_([^/]+)\.md$", path)
    if not match:
        return None, None
    report_id, slug = match.groups()
    title = re.sub(r"[_-]+", " ", slug)
    title = re.sub(r"\s+", " ", title).strip()
    return report_id, title or None


def collect_marcotuliocnd(timeout: int) -> list[dict[str, Any]]:
    data = json.loads(fetch_text(SOURCES["marcotuliocnd"]["raw_url"], timeout))
    records = []
    for item in data.get("tree", []):
        path = item.get("path", "")
        if item.get("type") != "blob" or not path.startswith("reports/") or not path.endswith(".md"):
            continue
        report_id, title = title_from_report_path(path)
        if not report_id:
            continue
        source_record_url = f"https://github.com/marcotuliocnd/bugbounty-disclosed-reports/blob/main/{path}"
        record = make_record(
            source_key="marcotuliocnd",
            report_url=f"https://hackerone.com/reports/{report_id}",
            title=title,
            source_record_url=source_record_url,
        )
        if record:
            records.append(record)
    return records


COLLECTORS: dict[str, Callable[[int], list[dict[str, Any]]]] = {
    "reddelexc": collect_reddelexc,
    "codebygk": collect_codebygk,
    "pwnpanda": collect_pwnpanda,
    "marcotuliocnd": collect_marcotuliocnd,
}


def merge_records(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for record in records:
        key = record["url"].rstrip("/")
        existing = merged.get(key)
        if existing is None:
            record["url"] = key
            merged[key] = record
            continue
        for field in [
            "platform",
            "report_id",
            "title",
            "program",
            "vulnerability_type",
            "bounty_amount",
            "bounty_display",
            "upvotes",
            "severity",
            "asset_type",
            "state",
            "submitted_at",
            "disclosed_at",
        ]:
            if existing.get(field) in {None, ""} and record.get(field) not in {None, ""}:
                existing[field] = record[field]
            elif field == "upvotes" and record.get(field) is not None:
                existing[field] = max(existing.get(field) or 0, record[field])
        existing["categories"] = sorted(set(existing.get("categories", [])) | set(record.get("categories", [])))
        seen_sources = {(src["name"], src["url"]) for src in existing.get("sources", [])}
        for source in record.get("sources", []):
            identity = (source["name"], source["url"])
            if identity not in seen_sources:
                existing.setdefault("sources", []).append(source)
                seen_sources.add(identity)
    return sorted(
        merged.values(),
        key=lambda item: (-(item.get("upvotes") or 0), item.get("report_id") or "", item.get("url") or ""),
    )


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path: Path, records: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "platform",
        "report_id",
        "url",
        "title",
        "program",
        "vulnerability_type",
        "categories",
        "bounty_amount",
        "bounty_display",
        "upvotes",
        "severity",
        "asset_type",
        "state",
        "submitted_at",
        "disclosed_at",
        "source_names",
        "source_urls",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            row = {field: record.get(field) for field in fields}
            row["categories"] = ";".join(record.get("categories", []))
            row["source_names"] = ";".join(src["name"] for src in record.get("sources", []))
            row["source_urls"] = ";".join(src["url"] for src in record.get("sources", []))
            writer.writerow(row)


def selected_sources(raw: str) -> list[str]:
    if raw == "all":
        return list(COLLECTORS)
    names = [name.strip() for name in raw.split(",") if name.strip()]
    unknown = sorted(set(names) - set(COLLECTORS))
    if unknown:
        raise SystemExit(f"Unknown source(s): {', '.join(unknown)}")
    return names


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", default="all", help="Comma-separated source names or 'all'.")
    parser.add_argument("--limit", type=int, default=0, help="Limit records after dedupe; 0 means no limit.")
    parser.add_argument("--timeout", type=int, default=45, help="Network timeout per source in seconds.")
    parser.add_argument("--output-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--output-csv", type=Path, default=DEFAULT_CSV)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    all_records: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for source_key in selected_sources(args.sources):
        try:
            records = COLLECTORS[source_key](args.timeout)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, csv.Error) as exc:
            errors.append({"source": source_key, "error": str(exc)})
            continue
        all_records.extend(records)
        if not args.quiet:
            print(f"{source_key}: {len(records)} records", file=sys.stderr)

    records = merge_records(all_records)
    if args.limit and args.limit > 0:
        records = records[: args.limit]

    payload = {
        "generated_at": dt.datetime.now(dt.UTC).isoformat(),
        "record_count": len(records),
        "sources_requested": selected_sources(args.sources),
        "source_catalog": SOURCES,
        "errors": errors,
        "schema": {
            "stores_full_report_bodies": False,
            "dedupe_key": "url",
            "category_method": "keyword inference from title and vulnerability_type metadata",
        },
        "records": records,
    }
    write_json(args.output_json, payload)
    write_csv(args.output_csv, records)
    if not args.quiet:
        print(f"wrote {len(records)} records to {args.output_json}", file=sys.stderr)
        print(f"wrote CSV to {args.output_csv}", file=sys.stderr)
        if errors:
            print(f"{len(errors)} source error(s); see JSON errors field", file=sys.stderr)
    return 1 if errors and not records else 0


if __name__ == "__main__":
    raise SystemExit(main())
