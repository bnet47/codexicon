from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

from scripts import scaffold as scaffold_module
from scripts import codexicon
import contextlib


ROOT = Path(__file__).resolve().parents[1]
class ScaffoldTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix=f"codexicon-scaffold-{uuid.uuid4().hex}-"))
        self.addCleanup(shutil.rmtree, self.root, True)

    def create_starter(self) -> Path:
        target = self.root / "starter with spaces"
        scaffold_module.scaffold(target, source=ROOT)
        return target

    def test_clean_starter_contains_harness_and_excludes_development_state(self) -> None:
        target = self.create_starter()

        self.assertTrue((target / ".codex/hooks/codex_hook.py").is_file())
        self.assertTrue((target / ".agents/skills/discover/SKILL.md").is_file())
        self.assertTrue((target / "scripts/codexicon.py").is_file())
        self.assertTrue((target / "docs/scaffolding.md").is_file())
        self.assertFalse((target / "SPEC.md").exists())
        self.assertFalse((target / "TASKS.md").exists())

        excluded_parts = {
            ".codex-state",
            "briefs",
            "plans",
            "sessions",
            "receipts",
            "checkpoints",
            "evals",
            "evaluation",
        }
        generated = {
            path.relative_to(target).as_posix()
            for path in target.rglob("*")
            if path.is_file()
        }
        self.assertFalse(
            [path for path in generated if any(part in excluded_parts for part in Path(path).parts)]
        )
        self.assertNotIn("CODEXICON_EVOLUTION_EVALUATION_BRIEF-1.md", generated)

        manifest = json.loads((target / ".codexicon.json").read_text(encoding="utf-8"))
        manifest_paths = {item["path"] for item in manifest["files"]}
        self.assertIn("scripts/scaffold.py", manifest_paths)
        self.assertTrue(manifest_paths <= generated)
        self.assertFalse(any("eval" in path.lower() for path in manifest_paths))

    def test_documented_starter_smoke_command_passes_without_a_contract(self) -> None:
        target = self.create_starter()
        result = subprocess.run(
            [
                sys.executable,
                str(target / "scripts/codexicon.py"),
                "doctor",
                "--root",
                str(target),
            ],
            cwd=target,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("doctor: 0 error(s)", result.stdout)
        self.assertNotIn("bnet47", (target / "AGENTS.md").read_text(encoding="utf-8"))
        verify = subprocess.run(
            [sys.executable, "scripts/codexicon.py", "verify"],
            cwd=target, text=True, capture_output=True, timeout=60,
        )
        self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)
        self.assertIn("[starter] test passed", verify.stdout)

    def test_invalid_starter_checks_exit_unsuccessfully(self) -> None:
        target = self.create_starter()
        checker = target / "scripts/starter_check.py"
        checker.write_bytes(checker.read_bytes().replace(b"| T-001 | TODO", b"| T-001 | DONE"))
        result = subprocess.run(
            [sys.executable, "scripts/codexicon.py", "verify", "test"],
            cwd=target, text=True, capture_output=True, timeout=60,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("did not return READY", result.stdout + result.stderr)
        checker.unlink()
        result = subprocess.run(
            [sys.executable, "scripts/codexicon.py", "verify", "lint"],
            cwd=target, text=True, capture_output=True, timeout=60,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("starter_check.py", result.stdout + result.stderr)

    @unittest.skipIf(os.name == "nt", "POSIX wrapper")
    def test_shell_syntax_failure_stops_starter_lint(self) -> None:
        target = self.create_starter()
        (target / "scripts/setup.sh").write_text("if\n", encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "scripts/codexicon.py", "verify", "lint"],
            cwd=target, text=True, capture_output=True, timeout=60,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("syntax error", result.stdout + result.stderr)
        self.assertNotIn("[starter] lint passed", result.stdout)

    def test_dry_run_reports_allowlist_without_creating_target(self) -> None:
        target = self.root / "starter"
        output = io.StringIO()
        listed = scaffold_module.scaffold(target, source=ROOT, dry_run=True, output=output)

        self.assertFalse(target.exists())
        self.assertEqual(listed[0], ".codexicon.json")
        self.assertIn("scripts/scaffold.py", output.getvalue())
        self.assertNotIn("SPEC.md\n", output.getvalue())
        self.assertNotIn("TASKS.md\n", output.getvalue())

    def test_scaffold_refuses_existing_or_protected_targets(self) -> None:
        existing = self.root / "existing"
        existing.mkdir(parents=True)
        with self.assertRaisesRegex(scaffold_module.ScaffoldError, "already exists"):
            scaffold_module.scaffold(existing, source=ROOT)

        protected = self.root / "secrets" / "starter"
        with self.assertRaisesRegex(scaffold_module.ScaffoldError, "protected"):
            scaffold_module.scaffold(protected, source=ROOT)

    def test_allowlist_is_explicit_and_source_files_are_present(self) -> None:
        self.assertEqual(tuple(scaffold_module.format_allowlist()), scaffold_module.STARTER_FILES)
        for relative in scaffold_module.STARTER_FILES:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_real_adoption_installs_starter_skills_and_preserves_project_guidance(self) -> None:
        target = self.root / "adopted"
        target.mkdir()
        guidance = "# My app\nFollow docs/build-contracts.md for authorized local fixes.\n"
        (target / "AGENTS.md").write_text(guidance, encoding="utf-8")
        (target / "scripts").mkdir()
        for name in codexicon.CANONICAL_CHECKS:
            for suffix in ("sh", "ps1"):
                (target / "scripts" / f"{name}.{suffix}").write_text("project command\n", encoding="utf-8")
                if suffix == "sh":
                    (target / "scripts" / f"{name}.{suffix}").chmod(0o755)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(codexicon.run_install(ROOT, target, apply=True, update=False), 0)
            self.assertEqual(codexicon.doctor(target), 0)
        self.assertNotIn("missing workflow skill", output.getvalue())
        self.assertNotIn("no docs/build-contracts.md reference", output.getvalue())
        for relative in scaffold_module.STARTER_FILES:
            if relative.startswith(".agents/skills/"):
                self.assertEqual((target / relative).read_bytes(), (ROOT / relative).read_bytes())
        self.assertEqual((target / "AGENTS.md").read_text(encoding="utf-8"), guidance)
        self.assertEqual((target / "scripts/lint.ps1").read_text(), "project command\n")

    def test_first_application_change_can_be_verified_after_scaffold_or_adoption(self) -> None:
        starter = self.create_starter()
        adopted = self.root / "existing project"
        (adopted / "scripts").mkdir(parents=True)
        good = (ROOT / "tests/fixtures/first_change_cli.py").read_text(encoding="utf-8")
        broken = good.replace(" if values else None", "")
        (adopted / "report.py").write_text(broken, encoding="utf-8")
        (adopted / "check_report.py").write_text(
            "import json, subprocess, sys\n"
            "result = subprocess.run([sys.executable, 'report.py'], check=True, capture_output=True)\n"
            "sys.exit(json.loads(result.stdout) != {'count': 0, 'mean': None})\n",
            encoding="utf-8",
        )
        original = {"AGENTS.md": "# Existing project\n"}
        for name in codexicon.CANONICAL_CHECKS:
            original.setdefault(f"scripts/{name}.ps1", "# Local check\n")
            original[f"scripts/{name}.sh"] = "#!/usr/bin/env bash\nexit 0\n"
        original["scripts/test.ps1"] = "python check_report.py\nexit $LASTEXITCODE\n"
        original["scripts/test.sh"] = "#!/usr/bin/env bash\nexec python3 check_report.py\n"
        for relative, content in original.items():
            path = adopted / relative
            path.write_text(content, encoding="utf-8")
            if path.suffix == ".sh":
                path.chmod(0o755)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(codexicon.main(["inspect", str(adopted), "--source", str(ROOT)]), 0)
            self.assertIn("project-owned, 0 need attention", output.getvalue())
            self.assertFalse((adopted / ".codexicon.lock.json").exists())
            self.assertEqual(codexicon.run_install(ROOT, adopted, apply=True, update=False), 0)
            self.assertEqual((adopted / "report.py").read_text(encoding="utf-8"), broken)
            previous = None
            for _ in range(2):
                self.assertEqual(codexicon.run_install(ROOT, adopted, apply=True, update=True), 0)
                state = json.loads((adopted / ".codexicon.lock.json").read_text(encoding="utf-8"))
                state.pop("updated_at")
                if previous is not None:
                    self.assertEqual(previous, state)
                previous = state
        for relative, content in original.items():
            self.assertEqual((adopted / relative).read_text(encoding="utf-8"), content)
        adopted_verify = [sys.executable, "scripts/codexicon.py", "verify", "test"]
        self.assertNotEqual(subprocess.run(adopted_verify, cwd=adopted, capture_output=True).returncode, 0)
        for target in (starter, adopted):
            app = target / "report.py"
            app.write_text(good.replace(" if values else None", ""), encoding="utf-8")
            failed = subprocess.run([sys.executable, "report.py"], cwd=target, capture_output=True)
            self.assertNotEqual(failed.returncode, 0)
            app.write_text(good, encoding="utf-8")
            for args, expected in (([], {"count": 0, "mean": None}), (["2", "4"], {"count": 2, "mean": 3})):
                result = subprocess.run(
                    [sys.executable, "report.py", *args], cwd=target, capture_output=True, check=True,
                )
                self.assertEqual(json.loads(result.stdout), expected)
        result = subprocess.run(adopted_verify, cwd=adopted, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_doctor_warns_about_missing_workflow_without_requiring_project_contract(self) -> None:
        target = self.create_starter()
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(codexicon.doctor(target), 0)
        self.assertNotIn("WARN", output.getvalue())
        (target / ".agents/skills/quick/SKILL.md").unlink()
        (target / "AGENTS.md").write_text("# My app\n", encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            codexicon.doctor(target)
        self.assertIn("missing workflow skill: .agents/skills/quick/SKILL.md", output.getvalue())
        self.assertIn("no docs/build-contracts.md reference", output.getvalue())
        self.assertEqual((target / "AGENTS.md").read_text(), "# My app\n")

    def test_legacy_subset_updates_missing_skills_but_preserves_local_deletions(self) -> None:
        legacy = self.create_starter()
        manifest_path = legacy / ".codexicon.json"
        manifest = json.loads(manifest_path.read_text())
        manifest["files"] = [item for item in manifest["files"]
                             if not item["path"].startswith(".agents/skills/quick/")]
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        target = self.root / "legacy-project"
        target.mkdir()
        for item in manifest["files"]:
            if item["policy"] == "project":
                path = target / item["path"]
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(legacy / item["path"], path)
                if item.get("executable"):
                    path.chmod(0o755)
        guidance = (target / "AGENTS.md").read_bytes()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(codexicon.run_install(legacy, target, apply=True, update=False), 0)
            self.assertFalse((target / ".agents/skills/quick/SKILL.md").exists())
            self.assertEqual(codexicon.run_install(ROOT, target, apply=True, update=True), 0)
            self.assertTrue((target / ".agents/skills/quick/SKILL.md").is_file())
            (target / ".agents/skills/quick/SKILL.md").unlink()
            self.assertEqual(codexicon.run_install(ROOT, target, apply=True, update=True), 2)
        self.assertFalse((target / ".agents/skills/quick/SKILL.md").exists())
        self.assertEqual((target / "AGENTS.md").read_bytes(), guidance)


if __name__ == "__main__":
    unittest.main()
