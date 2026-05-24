#!/usr/bin/env python3
"""Generate local lab exercise workflows from lab metadata."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_LABS = BASE_DIR / "assets" / "labs" / "local-practice-labs.json"
DEFAULT_OUTPUT = BASE_DIR / "assets" / "labs" / "local-lab-exercises.md"


def load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def render(payload: dict[str, Any]) -> str:
    lines = [
        "# Local Lab Exercise Workflows",
        "",
        f"Generated: {dt.datetime.now(dt.UTC).isoformat()}",
        "",
        "Use these workflows only on localhost or controlled local networks. Do not expose vulnerable labs to the public internet.",
        "",
    ]
    for lab in payload.get("labs", []):
        docker = lab.get("docker", {})
        focus = ", ".join(lab.get("category_focus", []))
        lines.extend(
            [
                f"## {lab['name']} (`{lab['id']}`)",
                "",
                f"- Local URL: {docker.get('url')}",
                f"- Start command: `{docker.get('command')}`",
                f"- Focus: {focus}",
                "",
                "### Recon Plan",
                "",
                "- Confirm the service is bound to localhost.",
                "- If the default host port is occupied, remap only the host side to a free localhost port and record the adapted URL.",
                "- Map login, roles, object types, state-changing actions, APIs, uploads, exports, and integrations.",
                "- Create disposable local accounts and data.",
                "",
                "### Audit Plan",
                "",
            ]
        )
        for step in lab.get("practice_workflow", []):
            lines.append(f"- {step}")
        lines.extend(
            [
                "- Use compact category playbooks to choose one hypothesis.",
                "- Use related-report search for similar proof patterns.",
                "",
                "### Validation Checklist",
                "",
                "- Record baseline behavior.",
                "- Perform one controlled local action.",
                "- Capture request/response, screenshot, DOM/console, local logs, or source trace as appropriate.",
                "- State the violated boundary and affected role/object/data.",
                "",
                "### Report Draft Prompt",
                "",
                "- Use `draft-report.md` and the closest finding template from `assets/templates/findings/`.",
                "- Keep facts, assumptions, local-only limits, and remediation separate.",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labs", type=Path, default=DEFAULT_LABS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    payload = load(args.labs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(payload), encoding="utf-8")
    print(f"wrote lab exercises for {len(payload.get('labs', []))} labs to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
