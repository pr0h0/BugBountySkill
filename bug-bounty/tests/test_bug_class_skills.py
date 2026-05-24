from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"

BUG_CLASS_SKILLS = {
    "bb-xss-hunting": ["render context", "affected viewer", "csp", "bb-browser-assisted-testing"],
    "bb-sqli-hunting": ["query boundary", "parameterized", "database error", "non-destructive"],
    "bb-auth-flow-hunting": ["account recovery", "mfa", "session", "state transition"],
    "bb-access-control-idor-hunting": ["object-action-role matrix", "two accounts", "tenant", "export"],
    "bb-rce-injection-hunting": ["source-to-sink", "dangerous sink", "local reproduction", "constrained impact"],
    "bb-ssrf-hunting": ["server-side url consumer", "callback", "allowlist", "internal network"],
    "bb-file-parser-hunting": ["archive extraction", "content sniffing", "parser behavior", "local proof"],
    "bb-info-disclosure-hunting": ["authorization expectation", "redaction", "minimum sample", "frontend bundles"],
    "bb-business-logic-hunting": ["invariant", "normal workflow baseline", "bypass sequence", "final invalid state"],
    "bb-race-condition-hunting": ["bounded", "concurrency", "single-use", "cleanup"],
}


def load_script(name: str):
    path = SCRIPTS / name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class BugClassSkillCoverageTests(unittest.TestCase):
    def test_all_bug_class_skills_exist_with_required_terms(self) -> None:
        for skill, terms in BUG_CLASS_SKILLS.items():
            path = ROOT / "skills" / skill / "SKILL.md"
            self.assertTrue(path.exists(), f"missing {skill}")
            text = path.read_text(encoding="utf-8", errors="replace").lower()
            self.assertIn(f"name: {skill}", text)
            self.assertIn("validation ladder", text)
            self.assertIn("authorized", text)
            self.assertIn("bb-vuln-validation", text)
            for term in terms:
                self.assertIn(term.lower(), text, f"{skill} missing {term}")

    def test_bug_class_router_mentions_every_skill_and_common_aliases(self) -> None:
        router = ROOT / "skills" / "bb-bug-class-router" / "SKILL.md"
        self.assertTrue(router.exists(), "missing bb-bug-class-router")
        text = router.read_text(encoding="utf-8", errors="replace").lower()
        for skill in BUG_CLASS_SKILLS:
            self.assertIn(skill, text)
        for alias in ["xss", "sqli", "idor", "rce", "ssrf", "auth", "business logic", "race"]:
            self.assertIn(alias, text)

    def test_existing_stage_skills_route_to_bug_class_router(self) -> None:
        for skill in ["bug-bounty-orchestrator", "bb-web-audit", "bb-api-audit", "bb-whitebox-audit", "bb-vuln-validation"]:
            path = ROOT / "skills" / skill / "SKILL.md"
            text = path.read_text(encoding="utf-8", errors="replace").lower()
            self.assertIn("bb-bug-class-router", text, f"{skill} does not route to bug-class router")

    def test_evaluator_has_bug_class_release_gate(self) -> None:
        evaluator = load_script("evaluate_plugin.py")
        result = evaluator.evaluate_check(
            {
                "id": "bug-class-skills",
                "description": "bug class skills exist and are routed",
                "kind": "bug-class-skills",
            }
        )

        self.assertTrue(result["passed"], result["detail"])

    def test_manifest_is_v1_1_or_newer_and_advertises_bug_class_hunting(self) -> None:
        manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        release_core = manifest["version"].split("+", 1)[0]
        version = tuple(int(part) for part in release_core.split("."))
        manifest_text = json.dumps(manifest).lower()

        self.assertGreaterEqual(version, (1, 1, 0))
        self.assertIn("bug-class", manifest_text)
        self.assertIn("xss", manifest_text)
        self.assertIn("sqli", manifest_text)
        self.assertIn("idor", manifest_text)


if __name__ == "__main__":
    unittest.main()
