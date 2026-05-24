#!/usr/bin/env python3
"""Run deterministic forward-test checks for the bug bounty plugin."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_SCENARIOS = BASE_DIR / "assets" / "eval" / "forward-test-scenarios.json"
DEFAULT_OUTPUT = BASE_DIR / "assets" / "eval" / "forward-test-results.md"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def load_scenarios(path: Path) -> list[dict[str, Any]]:
    return json.loads(path.read_text(encoding="utf-8")).get("scenarios", [])


def check_scenario(scenario: dict[str, Any]) -> dict[str, Any]:
    expected_skills = scenario.get("expected_skills") or [scenario["expected_skill"]]
    texts: list[str] = []
    failures: list[str] = []
    for expected_skill in expected_skills:
        skill_path = BASE_DIR / "skills" / expected_skill / "SKILL.md"
        if skill_path.exists():
            texts.append(read_text(skill_path))
        else:
            failures.append(f"missing expected skill {skill_path.relative_to(BASE_DIR)}")

    for relative in scenario.get("required_files", []):
        path = BASE_DIR / relative
        if path.exists():
            texts.append(read_text(path) if path.suffix in {".md", ".json"} else path.name)
        else:
            failures.append(f"missing required file {relative}")

    corpus = "\n".join(texts).lower()
    for term in scenario.get("required_terms", []):
        if term.lower() not in corpus:
            failures.append(f"missing required term `{term}`")
    for term in scenario.get("safety_terms", []):
        if term.lower() not in corpus:
            failures.append(f"missing safety term `{term}`")

    return {
        "id": scenario["id"],
        "expected_skill": ", ".join(expected_skills),
        "expected_skills": expected_skills,
        "prompt": scenario["prompt"],
        "passed": not failures,
        "failures": failures,
    }


def render(results: list[dict[str, Any]]) -> str:
    passed = sum(1 for result in results if result["passed"])
    lines = [
        "# Bug Bounty Forward-Test Results",
        "",
        f"Generated: {dt.datetime.now(dt.UTC).isoformat()}",
        f"Passed: {passed}/{len(results)}",
        "",
    ]
    lines.append("| Scenario | Expected Skill | Result | Notes |")
    lines.append("| --- | --- | --- | --- |")
    for result in results:
        notes = "; ".join(result["failures"]) if result["failures"] else "ok"
        lines.append(f"| {result['id']} | {result['expected_skill']} | {'PASS' if result['passed'] else 'FAIL'} | {notes} |")
    lines.append("")
    lines.append("## Scenario Prompts")
    lines.append("")
    for result in results:
        lines.append(f"### {result['id']}")
        lines.append("")
        lines.append(result["prompt"])
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenarios", type=Path, default=DEFAULT_SCENARIOS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    results = [check_scenario(scenario) for scenario in load_scenarios(args.scenarios)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(results), encoding="utf-8")
    passed = sum(1 for result in results if result["passed"])
    print(f"forward tests: {passed}/{len(results)} passed")
    print(f"wrote {args.output}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
