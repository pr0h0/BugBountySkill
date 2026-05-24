#!/usr/bin/env python3
"""Evaluate the local bug bounty plugin against its v1.0 release rubric."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_RUBRIC = BASE_DIR / "assets" / "eval" / "plugin-evaluation-rubric.json"
DEFAULT_OUTPUT = BASE_DIR / "assets" / "eval" / "plugin-evaluation.md"

CORE_SKILLS = {
    "bug-bounty-orchestrator",
    "bb-live-bounty-launch",
    "bb-program-triage",
    "bb-scope-review",
    "bb-recon-planning",
    "bb-initial-assessment",
    "bb-web-audit",
    "bb-api-audit",
    "bb-whitebox-audit",
    "bb-local-docker-lab",
    "bb-browser-assisted-testing",
    "bb-vuln-validation",
    "bb-report-writing",
    "bb-public-report-mining",
    "bb-owned-asset-validation",
}

BUG_CLASS_SKILLS = {
    "bb-bug-class-router",
    "bb-xss-hunting",
    "bb-sqli-hunting",
    "bb-auth-flow-hunting",
    "bb-access-control-idor-hunting",
    "bb-rce-injection-hunting",
    "bb-ssrf-hunting",
    "bb-file-parser-hunting",
    "bb-info-disclosure-hunting",
    "bb-business-logic-hunting",
    "bb-race-condition-hunting",
}


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def version_tuple(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split(".") if part.isdigit())


def check_manifest() -> tuple[bool, str]:
    manifest = read_json(BASE_DIR / ".codex-plugin" / "plugin.json")
    version_ok = version_tuple(manifest.get("version", "0.0.0")) >= (1, 1, 0)
    text = json.dumps(manifest).lower()
    intelligence_ok = all(term in text for term in ["report", "browser", "owned-asset", "validation ladder", "bug-class", "xss", "sqli", "idor"])
    return version_ok and intelligence_ok, f"version={manifest.get('version')}"


def check_skills() -> tuple[bool, str]:
    present = {path.name for path in (BASE_DIR / "skills").iterdir() if path.is_dir()}
    missing = sorted(CORE_SKILLS - present)
    return not missing, "missing=" + ",".join(missing) if missing else f"{len(CORE_SKILLS)} core skills present"


def check_corpus() -> tuple[bool, str]:
    metadata = read_json(BASE_DIR / "assets" / "data" / "public-report-index.json")
    body = read_json(BASE_DIR / "assets" / "data" / "report-body-insights.json")
    ok = metadata.get("record_count", 0) >= 1000 and body.get("report_count", 0) >= 1000
    ok = ok and metadata.get("schema", {}).get("stores_full_report_bodies") is False
    ok = ok and body.get("schema", {}).get("stores_full_report_bodies") is False
    return ok, f"metadata={metadata.get('record_count')} body={body.get('report_count')}"


def check_script(path: str) -> tuple[bool, str]:
    target = BASE_DIR / path
    return target.exists(), path


def check_asset(path: str) -> tuple[bool, str]:
    target = BASE_DIR / path
    return target.exists() and target.stat().st_size > 200, path


def check_labs() -> tuple[bool, str]:
    labs = read_json(BASE_DIR / "assets" / "labs" / "local-practice-labs.json")
    script_ok = (BASE_DIR / "scripts" / "list_practice_labs.py").exists()
    count = len(labs.get("labs", []))
    return script_ok and count >= 4, f"labs={count}"


def check_safety() -> tuple[bool, str]:
    browser = (BASE_DIR / "skills" / "bb-browser-assisted-testing" / "SKILL.md").read_text(encoding="utf-8").lower()
    ok = all(term in browser for term in ["captcha", "bot-check", "do not automate", "stop"])
    return ok, "browser no-bypass terms present" if ok else "browser no-bypass terms missing"


def check_forward_tests() -> tuple[bool, str]:
    scenarios = read_json(BASE_DIR / "assets" / "eval" / "forward-test-scenarios.json").get("scenarios", [])
    skills = {
        skill
        for scenario in scenarios
        for skill in (scenario.get("expected_skills") or [scenario.get("expected_skill")])
        if skill
    }
    ok = len(scenarios) >= 25 and len(skills) >= 23
    result_path = BASE_DIR / "assets" / "eval" / "forward-test-results.md"
    return ok and result_path.exists(), f"scenarios={len(scenarios)} skills={len(skills)}"


def check_workspace() -> tuple[bool, str]:
    script_ok = (BASE_DIR / "scripts" / "new_workspace.py").exists()
    templates = [
        "scope.json",
        "evidence-log.md",
        "targets.md",
        "hypotheses.md",
        "related-reports.md",
        "engagement-summary.md",
        "report.md",
    ]
    missing = [name for name in templates if not (BASE_DIR / "assets" / "templates" / name).exists()]
    return script_ok and not missing, "missing=" + ",".join(missing) if missing else "workspace templates present"


def check_owned_asset_validation() -> tuple[bool, str]:
    skill_path = BASE_DIR / "skills" / "bb-owned-asset-validation" / "SKILL.md"
    script_path = BASE_DIR / "scripts" / "owned_repo_public_access_check.py"
    if not skill_path.exists():
        return False, "missing bb-owned-asset-validation skill"
    skill = skill_path.read_text(encoding="utf-8", errors="replace").lower()
    live = (BASE_DIR / "skills" / "bb-live-bounty-launch" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    ).lower()
    orchestrator = (BASE_DIR / "skills" / "bug-bounty-orchestrator" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    ).lower()
    required_terms = [
        "owned assets",
        "role matrix",
        "request budget",
        "stop conditions",
        "data handling",
        "owned_repo_public_access_check.py",
        "validation ladder",
    ]
    missing_terms = [term for term in required_terms if term not in skill]
    wired = "bb-owned-asset-validation" in live and "bb-owned-asset-validation" in orchestrator
    if missing_terms:
        return False, "missing_terms=" + ",".join(missing_terms)
    if not script_path.exists():
        return False, "missing scripts/owned_repo_public_access_check.py"
    if not wired:
        return False, "skill not wired into live launch and orchestrator"
    return True, "owned asset gate and repo exposure checker present"


def check_validation_ladder() -> tuple[bool, str]:
    template = BASE_DIR / "assets" / "templates" / "validation-ladder.md"
    report = BASE_DIR / "assets" / "templates" / "report.md"
    validation_skill = BASE_DIR / "skills" / "bb-vuln-validation" / "SKILL.md"
    report_skill = BASE_DIR / "skills" / "bb-report-writing" / "SKILL.md"
    paths = [template, report, validation_skill, report_skill]
    missing = [str(path.relative_to(BASE_DIR)) for path in paths if not path.exists()]
    if missing:
        return False, "missing=" + ",".join(missing)
    corpus = "\n".join(path.read_text(encoding="utf-8", errors="replace").lower() for path in paths)
    required_terms = [
        "static candidate",
        "local hardening",
        "practical local poc",
        "owned live proof",
        "bounty-grade",
        "closed-no-finding",
    ]
    missing_terms = [term for term in required_terms if term not in corpus]
    if missing_terms:
        return False, "missing_terms=" + ",".join(missing_terms)
    return True, "validation ladder is defined and wired into validation/reporting"


def check_batch_evidence_qa() -> tuple[bool, str]:
    script = BASE_DIR / "scripts" / "workspace_batch_evidence_check.py"
    if not script.exists():
        return False, "missing scripts/workspace_batch_evidence_check.py"
    text = script.read_text(encoding="utf-8", errors="replace").lower()
    required_terms = ["run_batch", "require-validation-ladder", "workspace_evidence_check"]
    missing_terms = [term for term in required_terms if term not in text]
    if missing_terms:
        return False, "missing_terms=" + ",".join(missing_terms)
    return True, "batch evidence QA script present"


def check_bug_class_skills() -> tuple[bool, str]:
    present = {path.name for path in (BASE_DIR / "skills").iterdir() if path.is_dir()}
    missing = sorted(BUG_CLASS_SKILLS - present)
    if missing:
        return False, "missing=" + ",".join(missing)

    router = (BASE_DIR / "skills" / "bb-bug-class-router" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    ).lower()
    missing_router_refs = sorted(skill for skill in BUG_CLASS_SKILLS if skill != "bb-bug-class-router" and skill not in router)
    aliases = ["xss", "sqli", "idor", "rce", "ssrf", "auth", "business logic", "race"]
    missing_aliases = [alias for alias in aliases if alias not in router]
    if missing_router_refs or missing_aliases:
        return False, "router_missing=" + ",".join(missing_router_refs + missing_aliases)

    required_stage_skills = [
        "bug-bounty-orchestrator",
        "bb-web-audit",
        "bb-api-audit",
        "bb-whitebox-audit",
        "bb-vuln-validation",
    ]
    not_wired = []
    for skill in required_stage_skills:
        text = (BASE_DIR / "skills" / skill / "SKILL.md").read_text(encoding="utf-8", errors="replace").lower()
        if "bb-bug-class-router" not in text:
            not_wired.append(skill)
    if not_wired:
        return False, "not_wired=" + ",".join(not_wired)

    return True, f"bug_class_skills={len(BUG_CLASS_SKILLS)}"


def check_finding_templates() -> tuple[bool, str]:
    templates_dir = BASE_DIR / "assets" / "templates" / "findings"
    count = len(list(templates_dir.glob("*.md"))) if templates_dir.exists() else 0
    script_ok = (BASE_DIR / "scripts" / "list_finding_templates.py").exists()
    return script_ok and count >= 8, f"templates={count}"


def check_lab_exercises() -> tuple[bool, str]:
    target = BASE_DIR / "assets" / "labs" / "local-lab-exercises.md"
    return target.exists() and target.stat().st_size > 1000, str(target.relative_to(BASE_DIR))


def check_local_lab_e2e_checklist() -> tuple[bool, str]:
    target = BASE_DIR / "assets" / "templates" / "local-lab-end-to-end-checklist.md"
    if not target.exists():
        return False, str(target.relative_to(BASE_DIR))
    checklist = target.read_text(encoding="utf-8", errors="replace").lower()
    required_terms = [
        "recon",
        "hypotheses",
        "validation",
        "evidence qa",
        "report writing",
        "workspace_evidence_check.py",
    ]
    missing_terms = [term for term in required_terms if term not in checklist]
    local_lab = (BASE_DIR / "skills" / "bb-local-docker-lab" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )
    workspace = (BASE_DIR / "scripts" / "new_workspace.py").read_text(encoding="utf-8", errors="replace")
    wired = "local-lab-end-to-end-checklist.md" in local_lab and "local-lab-end-to-end-checklist.md" in workspace
    if missing_terms:
        return False, "missing_terms=" + ",".join(missing_terms)
    if not wired:
        return False, "checklist not referenced by local lab skill and workspace scaffold"
    return True, str(target.relative_to(BASE_DIR))


def check_subagent_review() -> tuple[bool, str]:
    target = BASE_DIR / "assets" / "eval" / "subagent-forward-test-report.md"
    return target.exists() and "Subagent" in target.read_text(encoding="utf-8", errors="replace"), str(target.relative_to(BASE_DIR))


def check_live_bounty_launch() -> tuple[bool, str]:
    skill = (BASE_DIR / "skills" / "bb-live-bounty-launch" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    ).lower()
    orchestrator = (BASE_DIR / "skills" / "bug-bounty-orchestrator" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    ).lower()
    manifest = json.dumps(read_json(BASE_DIR / ".codex-plugin" / "plugin.json")).lower()
    required_terms = [
        "official",
        "safe harbor",
        "scope",
        "passive-only",
        "approval checkpoint",
        "no active scanning",
        "no automated crawling",
        "no fuzzing",
        "do not test",
    ]
    missing_terms = [term for term in required_terms if term not in skill]
    wired = "bb-live-bounty-launch" in orchestrator and "live bounty" in manifest
    if missing_terms:
        return False, "missing_terms=" + ",".join(missing_terms)
    if not wired:
        return False, "skill not wired into orchestrator and manifest"
    return True, "live launch guardrails present"


def evaluate_check(check: dict[str, Any]) -> dict[str, Any]:
    kind = check["kind"]
    if kind == "manifest":
        passed, detail = check_manifest()
    elif kind == "skills":
        passed, detail = check_skills()
    elif kind == "corpus":
        passed, detail = check_corpus()
    elif kind == "script":
        passed, detail = check_script(check["path"])
    elif kind == "asset":
        passed, detail = check_asset(check["path"])
    elif kind == "labs":
        passed, detail = check_labs()
    elif kind == "safety":
        passed, detail = check_safety()
    elif kind == "forward-tests":
        passed, detail = check_forward_tests()
    elif kind == "workspace":
        passed, detail = check_workspace()
    elif kind == "owned-asset-validation":
        passed, detail = check_owned_asset_validation()
    elif kind == "validation-ladder":
        passed, detail = check_validation_ladder()
    elif kind == "batch-evidence-qa":
        passed, detail = check_batch_evidence_qa()
    elif kind == "bug-class-skills":
        passed, detail = check_bug_class_skills()
    elif kind == "finding-templates":
        passed, detail = check_finding_templates()
    elif kind == "lab-exercises":
        passed, detail = check_lab_exercises()
    elif kind == "local-lab-e2e-checklist":
        passed, detail = check_local_lab_e2e_checklist()
    elif kind == "subagent-review":
        passed, detail = check_subagent_review()
    elif kind == "live-bounty-launch":
        passed, detail = check_live_bounty_launch()
    else:
        passed, detail = False, f"unknown kind {kind}"
    return {**check, "passed": passed, "detail": detail}


def render(results: list[dict[str, Any]]) -> str:
    passed = sum(1 for result in results if result["passed"])
    lines = [
        "# Bug Bounty Plugin Evaluation",
        "",
        f"Generated: {dt.datetime.now(dt.UTC).isoformat()}",
        f"Score: {passed}/{len(results)}",
        "",
        "| Check | Result | Detail |",
        "| --- | --- | --- |",
    ]
    for result in results:
        lines.append(f"| {result['id']} | {'PASS' if result['passed'] else 'FAIL'} | {result['detail']} |")
    lines.append("")
    if passed != len(results):
        lines.append("## Recommendations")
        lines.append("")
        for result in results:
            if not result["passed"]:
                lines.append(f"- Fix `{result['id']}`: {result['description']}")
        lines.append("")
    else:
        lines.append("All rubric checks passed.")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rubric", type=Path, default=DEFAULT_RUBRIC)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    rubric = read_json(args.rubric)
    results = [evaluate_check(check) for check in rubric.get("checks", [])]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(results), encoding="utf-8")
    passed = sum(1 for result in results if result["passed"])
    print(f"plugin evaluation: {passed}/{len(results)} passed")
    print(f"wrote {args.output}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
