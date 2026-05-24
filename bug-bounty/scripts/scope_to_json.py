#!/usr/bin/env python3
"""Convert pasted program scope notes into a structured JSON starter file."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


DOMAIN_RE = re.compile(r"(?i)(?<![a-z0-9-])(?:\*\.)?(?:[a-z0-9-]+\.)+[a-z]{2,}\b")
URL_RE = re.compile(r"(?i)\bhttps?://[^\s)>\"]+")
RATE_LIMIT_RE = re.compile(r"(?i)\b(?:rate limit|requests? per|rps|throttle|burst)\b")
ACCOUNT_RE = re.compile(r"(?i)\b(?:accounts?|credentials?|test users?|roles?|tenants?|login)\b")
DISCLOSURE_RE = re.compile(r"(?i)\b(?:disclosure|disclose|report within|publicly|embargo)\b")


def unique(values: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for value in values:
        key = value.rstrip(".,;").lower()
        if key not in seen:
            seen.add(key)
            result.append(value.rstrip(".,;"))
    return result


def clean_line(raw: str) -> str:
    line = raw.strip()
    return re.sub(r"^\s*[-*]\s+", "", line)


def classify_lines(text: str) -> dict[str, list[str]]:
    included: list[str] = []
    excluded: list[str] = []
    notes: list[str] = []
    for raw in text.splitlines():
        line = clean_line(raw)
        if not line:
            continue
        lower = line.lower()
        if any(token in lower for token in ("out of scope", "excluded", "do not test", "not allowed")):
            excluded.append(line)
        elif any(token in lower for token in ("in scope", "eligible", "allowed", "target")):
            included.append(line)
        else:
            notes.append(line)
    return {"included": included, "excluded": excluded, "notes": notes}


def line_status(line: str, current_status: str | None) -> tuple[str | None, bool]:
    lower = line.lower()
    if any(token in lower for token in ("out of scope", "excluded", "do not test", "not allowed")):
        return "excluded", True
    if any(token in lower for token in ("in scope", "eligible", "allowed", "target")):
        return "included", True
    return current_status, False


def asset_key(value: str, status: str) -> tuple[str, str]:
    return value.rstrip(".,;").lower(), status


def asset_record(value: str, asset_type: str, status: str, source_line: str) -> dict[str, object]:
    clean = value.rstrip(".,;")
    host = clean
    if asset_type == "url":
        host = re.sub(r"(?i)^https?://", "", clean).split("/", 1)[0]
    return {
        "value": clean,
        "type": asset_type,
        "status": status,
        "wildcard": host.startswith("*."),
        "host": host,
        "source_line": source_line,
    }


def extract_assets(text: str) -> list[dict[str, object]]:
    assets: list[dict[str, object]] = []
    seen: set[tuple[str, str]] = set()
    current_status: str | None = None
    for raw in text.splitlines():
        line = clean_line(raw)
        if not line:
            continue
        current_status, section_line = line_status(line, current_status)
        status = current_status or "unknown"
        urls = unique(URL_RE.findall(line))
        domains = unique(DOMAIN_RE.findall(line))
        url_hosts = {
            re.sub(r"(?i)^https?://", "", url).split("/", 1)[0].rstrip(".,;").lower()
            for url in urls
        }
        for url in urls:
            key = asset_key(url, status)
            if key not in seen:
                seen.add(key)
                assets.append(asset_record(url, "url", status, line))
        for domain in domains:
            if domain.rstrip(".,;").lower() in url_hosts:
                continue
            key = asset_key(domain, status)
            if key not in seen:
                seen.add(key)
                assets.append(asset_record(domain, "domain", status, line))
        if section_line and not urls and not domains:
            continue
    return assets


def matching_lines(text: str, pattern: re.Pattern[str]) -> list[str]:
    return unique([clean_line(raw) for raw in text.splitlines() if pattern.search(raw)])


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract starter scope JSON from text or markdown.")
    parser.add_argument("input", help="Path to scope text/markdown")
    parser.add_argument("--output", "-o", help="Output JSON path; defaults to stdout")
    args = parser.parse_args()

    text = Path(args.input).read_text(encoding="utf-8")
    classified = classify_lines(text)
    data = {
        "source": str(Path(args.input).resolve()),
        "urls": unique(URL_RE.findall(text)),
        "domains": unique(DOMAIN_RE.findall(text)),
        "assets": extract_assets(text),
        "included": classified["included"],
        "excluded": classified["excluded"],
        "notes": classified["notes"],
        "rate_limits": matching_lines(text, RATE_LIMIT_RE),
        "accounts": matching_lines(text, ACCOUNT_RE),
        "disclosure_rules": matching_lines(text, DISCLOSURE_RE),
        "assumptions": [
            "Verify every generated asset against the official program scope before testing.",
            "Treat ambiguous assets as out of scope until confirmed.",
        ],
    }
    payload = json.dumps(data, indent=2) + "\n"
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
