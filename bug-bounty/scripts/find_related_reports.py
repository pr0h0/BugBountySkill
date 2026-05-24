#!/usr/bin/env python3
"""Find related public bug bounty reports from local metadata and body-derived signals."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_INDEX = BASE_DIR / "assets" / "data" / "public-report-index.json"
DEFAULT_BODY = BASE_DIR / "assets" / "data" / "report-body-insights.json"


def words(text: str) -> list[str]:
    return [term for term in re.findall(r"[a-z0-9][a-z0-9_.-]{1,}", text.lower()) if term not in STOP_WORDS]


STOP_WORDS = {
    "the",
    "and",
    "for",
    "with",
    "from",
    "this",
    "that",
    "into",
    "using",
    "user",
    "users",
    "able",
    "can",
    "via",
    "http",
    "https",
    "com",
}

SAFETY_LABEL_RULES = {
    "noisy-or-abusive-technique": [
        "brute force",
        "bruteforce",
        "bruteforced",
        "credential stuffing",
        "password spraying",
        "ip rotation",
        "rate limit bypass",
        "account enumeration",
    ],
    "availability-risk": ["denial of service", "dos", "ddos", "resource exhaustion"],
    "social-or-malware-risk": ["phishing", "malware", "spam", "credential theft"],
}


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def body_by_url(path: Path) -> dict[str, dict[str, Any]]:
    if not path.exists():
        return {}
    payload = load_json(path)
    return {record.get("url"): record for record in payload.get("records", []) if record.get("url")}


def as_set(values: list[str] | None) -> set[str]:
    return {value.strip().lower() for value in values or [] if value.strip()}


def split_filter(raw: str | None) -> set[str]:
    if not raw:
        return set()
    return {part.strip().lower() for part in raw.split(",") if part.strip()}


def record_text(record: dict[str, Any], body: dict[str, Any] | None) -> str:
    parts = [
        record.get("title"),
        record.get("program"),
        record.get("vulnerability_type"),
        record.get("severity"),
        " ".join(record.get("categories", [])),
    ]
    if body:
        for key in ["method_families", "discovery_signals", "evidence_signals", "surface_signals", "sections"]:
            parts.append(" ".join(body.get(key, [])))
    return " ".join(str(part or "") for part in parts).lower()


def safety_labels(record: dict[str, Any], body: dict[str, Any] | None) -> list[str]:
    text = record_text(record, body)
    labels = []
    for label, terms in SAFETY_LABEL_RULES.items():
        if any(term in text for term in terms):
            labels.append(label)
    return labels


def score_record(
    record: dict[str, Any],
    body: dict[str, Any] | None,
    query_terms: list[str],
    filters: dict[str, set[str]],
) -> tuple[int, list[str]]:
    reasons: list[str] = []
    score = 0
    text = record_text(record, body)

    for term in query_terms:
        if term in text:
            score += 2
            reasons.append(f"query:{term}")

    categories = as_set(record.get("categories"))
    if filters["category"]:
        matches = categories & filters["category"]
        if not matches:
            return 0, []
        score += 8 * len(matches)
        reasons.extend(f"category:{value}" for value in sorted(matches))

    if body:
        for filter_name, body_key, weight in [
            ("method", "method_families", 8),
            ("surface", "surface_signals", 6),
            ("evidence", "evidence_signals", 5),
            ("discovery", "discovery_signals", 5),
        ]:
            wanted = filters[filter_name]
            if not wanted:
                continue
            values = as_set(body.get(body_key))
            matches = values & wanted
            if not matches:
                return 0, []
            score += weight * len(matches)
            reasons.extend(f"{filter_name}:{value}" for value in sorted(matches))
    elif any(filters[name] for name in ["method", "surface", "evidence", "discovery"]):
        return 0, []

    if filters["program"]:
        program = (record.get("program") or "").lower()
        if not any(value in program for value in filters["program"]):
            return 0, []
        score += 6
        reasons.append("program")

    if filters["severity"]:
        severity = (record.get("severity") or "").lower()
        if severity not in filters["severity"]:
            return 0, []
        score += 4
        reasons.append(f"severity:{severity}")

    if record.get("upvotes"):
        score += min(int(record["upvotes"]), 50) // 10
    if record.get("bounty_amount"):
        score += 1
    return score, reasons


def related_reports(args: argparse.Namespace) -> list[dict[str, Any]]:
    index = load_json(args.index)
    body_lookup = body_by_url(args.body)
    query_terms = words(args.query or "")
    filters = {
        "category": split_filter(args.category),
        "method": split_filter(args.method),
        "surface": split_filter(args.surface),
        "evidence": split_filter(args.evidence),
        "discovery": split_filter(args.discovery),
        "program": split_filter(args.program),
        "severity": split_filter(args.severity),
    }
    results = []
    for record in index.get("records", []):
        body = body_lookup.get(record.get("url"))
        score, reasons = score_record(record, body, query_terms, filters)
        if score <= 0:
            continue
        results.append(
            {
                "score": score,
                "url": record.get("url"),
                "title": record.get("title"),
                "program": record.get("program"),
                "severity": record.get("severity"),
                "categories": record.get("categories", []),
                "vulnerability_type": record.get("vulnerability_type"),
                "method_families": body.get("method_families", []) if body else [],
                "surface_signals": body.get("surface_signals", []) if body else [],
                "evidence_signals": body.get("evidence_signals", []) if body else [],
                "reasons": sorted(set(reasons)),
                "safety_labels": safety_labels(record, body),
            }
        )
    return sorted(results, key=lambda item: (-item["score"], item.get("title") or ""))[: args.limit]


def render_markdown(results: list[dict[str, Any]]) -> str:
    lines = ["# Related Public Reports", ""]
    if not results:
        lines.append("No related reports matched the query and filters.")
        lines.append("")
        return "\n".join(lines)
    for idx, item in enumerate(results, start=1):
        lines.append(f"## {idx}. {item.get('title') or 'Untitled'}")
        lines.append("")
        lines.append(f"- URL: {item.get('url')}")
        lines.append(f"- Program: {item.get('program') or 'unknown'}")
        lines.append(f"- Severity: {item.get('severity') or 'unknown'}")
        lines.append(f"- Score: {item['score']}")
        lines.append(f"- Categories: {', '.join(item.get('categories') or []) or 'none'}")
        lines.append(f"- Method families: {', '.join(item.get('method_families') or []) or 'none'}")
        lines.append(f"- Surfaces: {', '.join(item.get('surface_signals') or []) or 'none'}")
        lines.append(f"- Evidence: {', '.join(item.get('evidence_signals') or []) or 'none'}")
        lines.append(f"- Safety labels: {', '.join(item.get('safety_labels') or []) or 'none'}")
        lines.append(f"- Why matched: {', '.join(item.get('reasons') or [])}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="Free-text search terms.")
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    parser.add_argument("--body", type=Path, default=DEFAULT_BODY)
    parser.add_argument("--category", help="Comma-separated metadata categories.")
    parser.add_argument("--method", help="Comma-separated body-derived method families.")
    parser.add_argument("--surface", help="Comma-separated body-derived surface signals.")
    parser.add_argument("--evidence", help="Comma-separated body-derived evidence signals.")
    parser.add_argument("--discovery", help="Comma-separated body-derived discovery signals.")
    parser.add_argument("--program", help="Comma-separated program name substrings.")
    parser.add_argument("--severity", help="Comma-separated severity values.")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    results = related_reports(args)
    if args.format == "json":
        print(json.dumps({"count": len(results), "results": results}, indent=2, sort_keys=True))
    else:
        print(render_markdown(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
