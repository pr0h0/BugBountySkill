#!/usr/bin/env python3
"""Create a structured bug bounty engagement workspace."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = BASE_DIR / "assets" / "templates"
DIRS = [
    "scope",
    "recon",
    "notes",
    "evidence/screenshots",
    "evidence/requests",
    "findings",
    "reports",
]
TEMPLATE_FILES = {
    "scope.json": "scope.json",
    "evidence-log.md": "evidence-log.md",
    "targets.md": "targets.md",
    "hypotheses.md": "hypotheses.md",
    "related-reports.md": "related-reports.md",
    "engagement-summary.md": "engagement-summary.md",
    "notes/local-lab-end-to-end-checklist.md": "local-lab-end-to-end-checklist.md",
    "draft-report.md": "report.md",
}


def slugify(value: str) -> str:
    cleaned = []
    last_dash = False
    for char in value.lower():
        if char.isalnum():
            cleaned.append(char)
            last_dash = False
        elif not last_dash:
            cleaned.append("-")
            last_dash = True
    return "".join(cleaned).strip("-") or "engagement"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a bug bounty workspace skeleton.")
    parser.add_argument("name", help="Program or engagement name")
    parser.add_argument("--root", default=".", help="Directory where the workspace should be created")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    workspace = root / slugify(args.name)
    workspace.mkdir(parents=True, exist_ok=True)

    for rel in DIRS:
        (workspace / rel).mkdir(parents=True, exist_ok=True)

    metadata = {
        "name": args.name,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "authorization": "Record program URL, handle, and scope before testing.",
        "status": "draft",
    }
    (workspace / "engagement.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    for destination, source in TEMPLATE_FILES.items():
        source_path = TEMPLATE_DIR / source
        destination_path = workspace / destination
        if source_path.exists() and not destination_path.exists():
            shutil.copyfile(source_path, destination_path)
    (workspace / "notes" / "next-actions.md").write_text(
        "# Next Actions\n\n- Confirm scope and exclusions.\n- Fill `scope.json` and `targets.md`.\n- Use `related-reports.md` for public pattern searches.\n- For local practice labs, follow `notes/local-lab-end-to-end-checklist.md`.\n- Track hypotheses in `hypotheses.md`.\n- Record validation evidence in `evidence-log.md`.\n- Draft only validated findings in `draft-report.md`.\n- Keep the engagement overview current in `engagement-summary.md`.\n- Before finalizing evidence or reports, run `scripts/workspace_evidence_check.py` from the plugin root against this workspace.\n",
        encoding="utf-8",
    )

    print(workspace)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
