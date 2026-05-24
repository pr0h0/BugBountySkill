#!/usr/bin/env python3
"""Check a bug bounty workspace for missing artifacts and risky evidence leaks."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


CORE_FILES = ["scope.json", "targets.md", "hypotheses.md", "evidence-log.md"]
CORE_MARKDOWN_FILES = [
    "draft-report.md",
    "engagement-summary.md",
    "related-reports.md",
    "targets.md",
    "hypotheses.md",
    "evidence-log.md",
]
ARTIFACT_DIRS = ["evidence", "reports", "recon", "findings", "notes", "scope"]
TEXT_SUFFIXES = {
    ".csv",
    ".har",
    ".html",
    ".json",
    ".log",
    ".md",
    ".txt",
    ".yaml",
    ".yml",
}
REFERENCE_RE = re.compile(
    r"(?<![\w./:-])"
    r"((?:evidence|reports|recon|findings|notes|scope)/[A-Za-z0-9._~+/@=%:-]+"
    r"|(?:scope\.json|targets\.md|hypotheses\.md|evidence-log\.md|draft-report\.md|engagement-summary\.md))"
)
SECRET_PATTERNS = [
    (
        "jwt-like-token",
        re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b"),
    ),
    (
        "bearer-token",
        re.compile(r"\bBearer\s+(?!<redacted>|\[redacted\]|redacted\b)[A-Za-z0-9._~+/=-]{16,}\b", re.I),
    ),
    (
        "authorization-header",
        re.compile(r"(?im)^\s*Authorization\s*:\s*(?!<redacted>|\[redacted\]|redacted\b).+"),
    ),
]


@dataclass
class Issue:
    severity: str
    kind: str
    path: str
    detail: str


def iter_text_files(workspace: Path) -> Iterable[Path]:
    seen: set[Path] = set()

    for name in [*CORE_FILES, *CORE_MARKDOWN_FILES]:
        path = workspace / name
        if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
            seen.add(path)
            yield path

    for dirname in ARTIFACT_DIRS:
        base = workspace / dirname
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if path in seen or not path.is_file():
                continue
            if path.suffix.lower() in TEXT_SUFFIXES:
                seen.add(path)
                yield path


def iter_markdown_files(workspace: Path) -> Iterable[Path]:
    for path in iter_text_files(workspace):
        if path.suffix.lower() == ".md":
            yield path


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def relpath(path: Path, workspace: Path) -> str:
    return path.relative_to(workspace).as_posix()


def clean_reference(reference: str) -> str:
    cleaned = reference.rstrip(".,;)]}\"'")
    cleaned = re.sub(r":\d+$", "", cleaned)
    return cleaned


def check_core_files(workspace: Path) -> list[Issue]:
    issues: list[Issue] = []
    for name in CORE_FILES:
        if not (workspace / name).exists():
            issues.append(Issue("error", "missing-core-file", name, "required workspace tracking file is missing"))
    return issues


def check_reports(workspace: Path) -> list[Issue]:
    reports_dir = workspace / "reports"
    reports = list(reports_dir.glob("*.md")) if reports_dir.exists() else []
    if reports:
        return []
    return [Issue("error", "missing-report", "reports/*.md", "no report markdown files were found")]


def check_secret_patterns(workspace: Path) -> list[Issue]:
    issues: list[Issue] = []
    for path in iter_text_files(workspace):
        text = read_text(path)
        for label, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                issues.append(
                    Issue(
                        "error",
                        "possible-secret",
                        f"{relpath(path, workspace)}:{line}",
                        f"{label} matched; redact or replace with a synthetic placeholder",
                    )
                )
    return issues


def check_markdown_references(workspace: Path) -> list[Issue]:
    issues: list[Issue] = []
    seen: set[tuple[str, str]] = set()
    for path in iter_markdown_files(workspace):
        text = read_text(path)
        for match in REFERENCE_RE.finditer(text):
            reference = clean_reference(match.group(1))
            if "*" in reference:
                continue
            target = workspace / reference
            key = (relpath(path, workspace), reference)
            if key in seen:
                continue
            seen.add(key)
            if not target.exists():
                line = text.count("\n", 0, match.start()) + 1
                issues.append(
                    Issue(
                        "error",
                        "missing-artifact-reference",
                        f"{relpath(path, workspace)}:{line}",
                        f"referenced artifact does not exist: {reference}",
                    )
                )
    return issues


def run_checks(workspace: Path) -> dict[str, object]:
    issues: list[Issue] = []
    issues.extend(check_core_files(workspace))
    issues.extend(check_reports(workspace))
    issues.extend(check_secret_patterns(workspace))
    issues.extend(check_markdown_references(workspace))
    error_count = sum(1 for issue in issues if issue.severity == "error")
    return {
        "workspace": str(workspace),
        "status": "fail" if error_count else "pass",
        "error_count": error_count,
        "issue_count": len(issues),
        "issues": [asdict(issue) for issue in issues],
    }


def render_markdown(result: dict[str, object]) -> str:
    lines = [
        "# Workspace Evidence Check",
        "",
        f"Workspace: `{result['workspace']}`",
        f"Status: {str(result['status']).upper()}",
        f"Issues: {result['issue_count']} ({result['error_count']} errors)",
        "",
    ]
    issues = result["issues"]
    if not issues:
        lines.append("No missing artifacts or high-risk secret patterns were detected.")
        lines.append("")
        return "\n".join(lines)

    lines.extend(["| Severity | Kind | Path | Detail |", "| --- | --- | --- | --- |"])
    for issue in issues:  # type: ignore[assignment]
        lines.append(f"| {issue['severity']} | {issue['kind']} | `{issue['path']}` | {issue['detail']} |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path, help="Bug bounty workspace directory")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    workspace = args.workspace.expanduser().resolve()
    if not workspace.exists() or not workspace.is_dir():
        print(f"workspace does not exist or is not a directory: {workspace}")
        return 1

    result = run_checks(workspace)
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(render_markdown(result))
    return 0 if result["error_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
