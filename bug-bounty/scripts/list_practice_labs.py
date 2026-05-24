#!/usr/bin/env python3
"""List local practice lab workflows by category."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_LABS = BASE_DIR / "assets" / "labs" / "local-practice-labs.json"


def load_labs(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def render_lab(lab: dict[str, Any]) -> list[str]:
    docker = lab.get("docker", {})
    lines = [
        f"## {lab['name']} (`{lab['id']}`)",
        "",
        f"- Focus: {', '.join(lab.get('category_focus', []))}",
        f"- URL: {docker.get('url')}",
        f"- Command: `{docker.get('command')}`",
        "- Workflow:",
    ]
    for step in lab.get("practice_workflow", []):
        lines.append(f"  - {step}")
    lines.append("")
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labs", type=Path, default=DEFAULT_LABS)
    parser.add_argument("--category", help="Filter by category/focus substring.")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    payload = load_labs(args.labs)
    labs = payload.get("labs", [])
    if args.category:
        needle = args.category.lower()
        labs = [
            lab
            for lab in labs
            if needle in " ".join(lab.get("category_focus", []) + [lab.get("id", ""), lab.get("name", "")]).lower()
        ]

    if args.format == "json":
        print(json.dumps({"count": len(labs), "labs": labs}, indent=2, sort_keys=True))
        return 0

    lines = ["# Local Practice Labs", ""]
    lines.append(payload.get("safety", {}).get("network", "Bind labs locally."))
    lines.append("")
    if not labs:
        lines.append("No local labs matched the filter.")
        lines.append("")
    for lab in labs:
        lines.extend(render_lab(lab))
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
