from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"


def load_script(name: str):
    path = SCRIPTS / name
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class OwnedRepoPublicAccessCheckTests(unittest.TestCase):
    def test_private_repo_probe_plan_uses_public_unauthenticated_surfaces(self) -> None:
        checker = load_script("owned_repo_public_access_check.py")

        plan = checker.build_probe_plan(
            "https://github.com/example/private-repo",
            branches=["main"],
            commits=["abc123"],
            paths=["src/App.jsx"],
        )
        labels = {probe.label for probe in plan}
        urls = "\n".join(probe.url for probe in plan)

        self.assertIn("repo-api", labels)
        self.assertIn("repo-html", labels)
        self.assertIn("git-info-refs", labels)
        self.assertIn("raw-branch-src/App.jsx", labels)
        self.assertIn("raw-commit-src/App.jsx", labels)
        self.assertNotIn("Authorization", urls)

    def test_optional_rate_limit_does_not_hide_closed_required_checks(self) -> None:
        checker = load_script("owned_repo_public_access_check.py")

        results = [
            checker.ProbeResult("repo-api", "https://api.github.com/repos/o/r", True, 404, "closed", ""),
            checker.ProbeResult("repo-html", "https://github.com/o/r", True, 404, "closed", ""),
            checker.ProbeResult("secret-scanning-alerts", "https://api.github.com/repos/o/r/secret-scanning/alerts", False, 403, "inconclusive", "rate limited"),
        ]
        summary = checker.summarize_results("o/r", results)

        self.assertEqual(summary["status"], "pass")
        self.assertEqual(summary["closed_count"], 2)
        self.assertEqual(summary["inconclusive_count"], 1)

    def test_redacted_markdown_never_includes_response_bodies(self) -> None:
        checker = load_script("owned_repo_public_access_check.py")

        results = [
            checker.ProbeResult("raw-branch-secret.txt", "https://raw.githubusercontent.com/o/r/main/secret.txt", True, 200, "exposed", "token ghp_secret"),
        ]
        rendered = checker.render_markdown(checker.summarize_results("o/r", results))

        self.assertIn("FAIL", rendered)
        self.assertIn("raw-branch-secret.txt", rendered)
        self.assertNotIn("ghp_secret", rendered)


class WorkspaceBatchEvidenceCheckTests(unittest.TestCase):
    def make_workspace(self, root: Path, name: str) -> Path:
        workspace = root / name
        (workspace / "reports").mkdir(parents=True)
        for filename in ["scope.json", "targets.md", "hypotheses.md", "evidence-log.md"]:
            (workspace / filename).write_text("{}\n" if filename.endswith(".json") else "# ok\n", encoding="utf-8")
        (workspace / "draft-report.md").write_text("# Draft\n", encoding="utf-8")
        (workspace / "engagement-summary.md").write_text("# Summary\n", encoding="utf-8")
        (workspace / "related-reports.md").write_text("# Related\n", encoding="utf-8")
        (workspace / "reports" / "finding.md").write_text("## Validation Level\n\nowned live proof\n", encoding="utf-8")
        return workspace

    def test_batch_runner_reports_all_workspaces(self) -> None:
        batch = load_script("workspace_batch_evidence_check.py")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            one = self.make_workspace(root, "one")
            two = self.make_workspace(root, "two")

            result = batch.run_batch([one, two], require_validation_ladder=True)

        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["workspace_count"], 2)
        self.assertEqual(result["error_count"], 0)


class PluginEvaluationV1Tests(unittest.TestCase):
    def test_v1_rubric_requires_owned_asset_validation_and_ladder(self) -> None:
        evaluator = load_script("evaluate_plugin.py")

        owned = evaluator.evaluate_check(
            {
                "id": "owned-asset-validation",
                "description": "owned asset gate",
                "kind": "owned-asset-validation",
            }
        )
        ladder = evaluator.evaluate_check(
            {
                "id": "validation-ladder",
                "description": "validation ladder",
                "kind": "validation-ladder",
            }
        )

        self.assertTrue(owned["passed"], owned["detail"])
        self.assertTrue(ladder["passed"], ladder["detail"])

    def test_manifest_is_v1_or_newer(self) -> None:
        manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))

        major = int(manifest["version"].split(".", 1)[0])

        self.assertGreaterEqual(major, 1)


if __name__ == "__main__":
    unittest.main()
