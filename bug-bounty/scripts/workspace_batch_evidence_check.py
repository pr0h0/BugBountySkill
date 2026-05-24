#!/usr/bin/env python3
"""Run evidence QA across multiple bug bounty workspaces."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any, Iterable


SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from workspace_evidence_check import Issue, run_checks  # noqa: E402


LADDER_TERMS = [
    "static candidate",
    "local hardening",
    "local poc",
    "practical local poc",
    "owned live proof",
    "bounty-grade",
    "closed-no-finding",
]


def discover_workspaces(root: Path) -> list[Path]:
    return sorted(path for path in root.iterdir() if path.is_dir() and (path / "scope.json").exists())


def report_files(workspace: Path) -> Iterable[Path]:
    reports = workspace / "reports"
    if reports.exists():
        files = sorted(reports.glob("*.md"))
        if files:
            yield from files
            return
    draft = workspace / "draft-report.md"
    if draft.exists() and draft.stat().st_size > 200:
        yield draft


def validation_ladder_issues(workspace: Path) -> list[Issue]:
    issues: list[Issue] = []
    for path in report_files(workspace):
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        if "validation level" not in text and not any(term in text for term in LADDER_TERMS):
            issues.append(
                Issue(
                    "error",
                    "missing-validation-ladder",
                    path.relative_to(workspace).as_posix(),
                    "report lacks a validation level or recognized validation ladder term",
                )
            )
    return issues


def run_one(workspace: Path, require_validation_ladder: bool = False) -> dict[str, Any]:
    result = run_checks(workspace)
    issues = list(result["issues"])
    if require_validation_ladder:
        issues.extend(asdict(issue) for issue in validation_ladder_issues(workspace))
    error_count = sum(1 for issue in issues if issue["severity"] == "error")
    return {
        "workspace": str(workspace),
        "status": "fail" if error_count else "pass",
        "error_count": error_count,
        "issue_count": len(issues),
        "issues": issues,
    }


def run_batch(workspaces: list[Path], require_validation_ladder: bool = False) -> dict[str, Any]:
    results = [run_one(path.expanduser().resolve(), require_validation_ladder) for path in workspaces]
    error_count = sum(result["error_count"] for result in results)
    return {
        "status": "fail" if error_count else "pass",
        "workspace_count": len(results),
        "error_count": error_count,
        "issue_count": sum(result["issue_count"] for result in results),
        "workspaces": results,
    }


def render_markdown(result: dict[str, Any]) -> str:
    lines = [
        "# Workspace Batch Evidence Check",
        "",
        f"Status: {result['status'].upper()}",
        f"Workspaces: {result['workspace_count']}",
        f"Issues: {result['issue_count']} ({result['error_count']} errors)",
        "",
        "| Workspace | Status | Issues | Errors |",
        "| --- | --- | --- | --- |",
    ]
    for workspace in result["workspaces"]:
        lines.append(
            f"| `{workspace['workspace']}` | {workspace['status']} | {workspace['issue_count']} | {workspace['error_count']} |"
        )
    if result["issue_count"]:
        lines.extend(["", "## Issues", ""])
        for workspace in result["workspaces"]:
            for issue in workspace["issues"]:
                lines.append(
                    f"- `{workspace['workspace']}` `{issue['path']}` {issue['kind']}: {issue['detail']}"
                )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", nargs="*", type=Path, help="Workspace directories to check")
    parser.add_argument("--root", type=Path, help="Discover immediate child workspaces under this root")
    parser.add_argument("--require-validation-ladder", action="store_true")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    workspaces = list(args.workspace)
    if args.root:
        workspaces.extend(discover_workspaces(args.root.expanduser().resolve()))
    if not workspaces:
        parser.error("provide at least one workspace or --root")

    result = run_batch(workspaces, require_validation_ladder=args.require_validation_ladder)
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(render_markdown(result))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
