#!/usr/bin/env python3
"""Check whether an owned GitHub repository is publicly exposed without credentials."""

from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, NamedTuple


DEFAULT_BRANCHES = ["main", "master"]
OPTIONAL_ALERT_ENDPOINTS = ["code-scanning/alerts", "secret-scanning/alerts"]
SENSITIVE_NOTE_RE = re.compile(
    r"(?i)\b(?:ghp|github_pat|gho|ghu|ghs|ghr)_[A-Za-z0-9_]+|\bBearer\s+[A-Za-z0-9._~+/=-]+|\btoken\s+[A-Za-z0-9._~+/=-]+"
)


class Probe(NamedTuple):
    label: str
    url: str
    required: bool = True


class ProbeResult(NamedTuple):
    label: str
    url: str
    required: bool
    status_code: int | None
    classification: str
    note: str


def parse_repo(value: str) -> tuple[str, str]:
    target = value.strip()
    if target.startswith("git@github.com:"):
        target = target.removeprefix("git@github.com:").removesuffix(".git")
    elif "github.com/" in target:
        parsed = urllib.parse.urlparse(target if "://" in target else f"https://{target}")
        target = parsed.path.strip("/").removesuffix(".git")
    target = target.strip("/")
    parts = target.split("/")
    if len(parts) < 2 or not parts[0] or not parts[1]:
        raise ValueError("target must be owner/repo or a github.com repository URL")
    owner = parts[0]
    repo = parts[1].removesuffix(".git")
    return owner, repo


def quote_path(value: str) -> str:
    return urllib.parse.quote(value.strip("/"), safe="/")


def build_probe_plan(
    target: str,
    branches: list[str] | None = None,
    commits: list[str] | None = None,
    paths: list[str] | None = None,
    include_optional_alerts: bool = True,
) -> list[Probe]:
    owner, repo = parse_repo(target)
    repo_q = urllib.parse.quote(repo, safe="")
    owner_q = urllib.parse.quote(owner, safe="")
    branches = branches or DEFAULT_BRANCHES
    commits = commits or []
    paths = paths or []

    probes = [
        Probe("repo-api", f"https://api.github.com/repos/{owner_q}/{repo_q}"),
        Probe("repo-html", f"https://github.com/{owner_q}/{repo_q}"),
        Probe("git-info-refs", f"https://github.com/{owner_q}/{repo_q}.git/info/refs?service=git-upload-pack"),
        Probe("contents-root", f"https://api.github.com/repos/{owner_q}/{repo_q}/contents"),
        Probe("branches-api", f"https://api.github.com/repos/{owner_q}/{repo_q}/branches"),
        Probe("tags-api", f"https://api.github.com/repos/{owner_q}/{repo_q}/tags"),
        Probe("archive-zip-main", f"https://github.com/{owner_q}/{repo_q}/archive/refs/heads/main.zip"),
        Probe("codeload-main", f"https://codeload.github.com/{owner_q}/{repo_q}/zip/refs/heads/main"),
        Probe("repo-search", f"https://api.github.com/search/repositories?q={repo_q}+user:{owner_q}"),
    ]

    for branch in branches:
        branch_q = urllib.parse.quote(branch, safe="")
        probes.append(Probe(f"git-ref-{branch}", f"https://api.github.com/repos/{owner_q}/{repo_q}/git/ref/heads/{branch_q}"))
        for path in paths:
            path_q = quote_path(path)
            probes.append(Probe(f"raw-branch-{path}", f"https://raw.githubusercontent.com/{owner_q}/{repo_q}/{branch_q}/{path_q}"))
            probes.append(Probe(f"contents-branch-{path}", f"https://api.github.com/repos/{owner_q}/{repo_q}/contents/{path_q}?ref={branch_q}"))

    for commit in commits:
        commit_q = urllib.parse.quote(commit, safe="")
        probes.append(Probe(f"commit-api-{commit[:12]}", f"https://api.github.com/repos/{owner_q}/{repo_q}/commits/{commit_q}"))
        for path in paths:
            path_q = quote_path(path)
            probes.append(Probe(f"raw-commit-{path}", f"https://raw.githubusercontent.com/{owner_q}/{repo_q}/{commit_q}/{path_q}"))

    if include_optional_alerts:
        for endpoint in OPTIONAL_ALERT_ENDPOINTS:
            probes.append(Probe(endpoint.replace("/", "-"), f"https://api.github.com/repos/{owner_q}/{repo_q}/{endpoint}", False))

    return probes


def is_rate_limited(status_code: int | None, body: str, headers: dict[str, str]) -> bool:
    remaining = headers.get("x-ratelimit-remaining") or headers.get("X-RateLimit-Remaining")
    if remaining == "0":
        return True
    text = body.lower()
    return status_code in {403, 429} and ("rate limit" in text or "api rate limit exceeded" in text)


def classify_response(probe: Probe, status_code: int | None, body: str = "", headers: dict[str, str] | None = None) -> tuple[str, str]:
    headers = headers or {}
    if status_code is None:
        return "inconclusive", "request failed before an HTTP status was available"
    if is_rate_limited(status_code, body, headers):
        return "inconclusive", "rate limited"
    if status_code == 200:
        if probe.label == "repo-search":
            try:
                total = int(json.loads(body or "{}").get("total_count", 0))
            except (TypeError, ValueError, json.JSONDecodeError):
                return "inconclusive", "repo search response was not parseable"
            return ("exposed", "repository appears in public search") if total > 0 else ("closed", "repository absent from public search")
        return "exposed", "public unauthenticated response returned 200"
    if status_code in {401, 404}:
        return "closed", f"private-style response returned {status_code}"
    if status_code == 403:
        return "closed", "forbidden without credentials"
    if 300 <= status_code < 400:
        return "inconclusive", f"redirect returned {status_code}"
    return "inconclusive", f"unexpected status {status_code}"


def fetch_probe(probe: Probe, timeout: float) -> ProbeResult:
    request = urllib.request.Request(
        probe.url,
        headers={
            "User-Agent": "bug-bounty-owned-repo-public-access-check/1.0",
            "Accept": "application/vnd.github+json,text/html;q=0.8,*/*;q=0.5",
        },
        method="GET",
    )
    status_code: int | None
    body = ""
    headers: dict[str, str] = {}
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status_code = response.status
            headers = dict(response.headers.items())
            body = response.read(4096).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        status_code = error.code
        headers = dict(error.headers.items()) if error.headers else {}
        body = error.read(4096).decode("utf-8", errors="replace")
    except urllib.error.URLError as error:
        return ProbeResult(probe.label, probe.url, probe.required, None, "inconclusive", error.reason.__class__.__name__)

    classification, note = classify_response(probe, status_code, body, headers)
    return ProbeResult(probe.label, probe.url, probe.required, status_code, classification, note)


def run_checks(probes: list[Probe], timeout: float = 10.0, delay: float = 0.0) -> list[ProbeResult]:
    results: list[ProbeResult] = []
    for index, probe in enumerate(probes):
        if index and delay > 0:
            time.sleep(delay)
        results.append(fetch_probe(probe, timeout))
    return results


def summarize_results(target: str, results: list[ProbeResult]) -> dict[str, Any]:
    exposed = [result for result in results if result.classification == "exposed"]
    required_inconclusive = [result for result in results if result.required and result.classification == "inconclusive"]
    status = "fail" if exposed else "inconclusive" if required_inconclusive else "pass"
    return {
        "target": target,
        "status": status,
        "probe_count": len(results),
        "closed_count": sum(1 for result in results if result.classification == "closed"),
        "exposed_count": len(exposed),
        "inconclusive_count": sum(1 for result in results if result.classification == "inconclusive"),
        "results": [
            {
                "label": result.label,
                "url": result.url,
                "required": result.required,
                "status_code": result.status_code,
                "classification": result.classification,
                "note": result.note,
            }
            for result in results
        ],
        "redaction": "Response bodies are not stored in this summary.",
    }


def render_markdown(summary: dict[str, Any]) -> str:
    heading = "FAIL" if summary["status"] == "fail" else summary["status"].upper()
    lines = [
        "# Owned Repository Public Access Check",
        "",
        f"Target: `{summary['target']}`",
        f"Status: {heading}",
        f"Probes: {summary['probe_count']} closed={summary['closed_count']} exposed={summary['exposed_count']} inconclusive={summary['inconclusive_count']}",
        "",
        "| Probe | Required | HTTP | Classification | Note |",
        "| --- | --- | --- | --- | --- |",
    ]
    for result in summary["results"]:
        http = "" if result["status_code"] is None else str(result["status_code"])
        note = SENSITIVE_NOTE_RE.sub("<redacted>", result["note"])
        lines.append(
            f"| `{result['label']}` | {result['required']} | {http} | {result['classification']} | {note} |"
        )
    lines.extend(["", "Response bodies are intentionally omitted."])
    return "\n".join(lines) + "\n"


def write_output(content: str, output: Path | None) -> None:
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(content, encoding="utf-8")
    else:
        print(content, end="")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="GitHub repository as owner/repo or URL")
    parser.add_argument("--branch", action="append", dest="branches", help="Known branch to probe; repeatable")
    parser.add_argument("--commit", action="append", dest="commits", default=[], help="Known commit SHA to probe; repeatable")
    parser.add_argument("--path", action="append", dest="paths", default=[], help="Known file path to probe without printing contents; repeatable")
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--delay", type=float, default=0.2, help="Delay between requests in seconds")
    parser.add_argument("--no-alerts", action="store_true", help="Skip optional code/secret scanning alert endpoints")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    owner, repo = parse_repo(args.target)
    target = f"{owner}/{repo}"
    probes = build_probe_plan(
        target,
        branches=args.branches,
        commits=args.commits,
        paths=args.paths,
        include_optional_alerts=not args.no_alerts,
    )
    summary = summarize_results(target, run_checks(probes, timeout=args.timeout, delay=args.delay))
    if args.format == "json":
        write_output(json.dumps(summary, indent=2) + "\n", args.output)
    else:
        write_output(render_markdown(summary), args.output)
    return 1 if summary["status"] == "fail" else 2 if summary["status"] == "inconclusive" else 0


if __name__ == "__main__":
    raise SystemExit(main())
