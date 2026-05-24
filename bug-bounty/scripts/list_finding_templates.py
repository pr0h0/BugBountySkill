#!/usr/bin/env python3
"""List finding-specific report templates."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_DIR = BASE_DIR / "assets" / "templates" / "findings"


def title(path: Path) -> str:
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--templates-dir", type=Path, default=DEFAULT_DIR)
    parser.add_argument("--query", help="Filter template filename/title.")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    records = []
    for path in sorted(args.templates_dir.glob("*.md")):
        record = {"id": path.stem, "title": title(path), "path": str(path)}
        if args.query:
            haystack = f"{record['id']} {record['title']}".lower()
            if args.query.lower() not in haystack:
                continue
        records.append(record)

    if args.format == "json":
        print(json.dumps({"count": len(records), "templates": records}, indent=2, sort_keys=True))
        return 0

    print("# Finding Templates\n")
    if not records:
        print("No finding templates matched.")
        return 0
    for record in records:
        print(f"- `{record['id']}`: {record['title']} ({record['path']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
