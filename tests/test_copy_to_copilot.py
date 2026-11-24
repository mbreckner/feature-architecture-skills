import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "copy-to-copilot.py"
SPEC = importlib.util.spec_from_file_location("copy_to_copilot", SCRIPT)
COPY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COPY)


class CopyToCopilotTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="prezius-copy-tests-")
        self.addCleanup(self.temporary.cleanup)
        self.destination = Path(self.temporary.name) / "copilot home"

    def test_dry_run_does_not_write(self):
        COPY.copy_to_copilot(self.destination, dry_run=True)
        self.assertFalse(self.destination.exists())

    def test_copy_preserves_unrelated_files_assets_and_repository_pointer(self):
        unrelated = self.destination / "skills/another-skill/SKILL.md"
        unrelated.parent.mkdir(parents=True)
        unrelated.write_text("Unrelated skill", encoding="utf-8")
        old = self.destination / "skills/create-feature-architecture/SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_text("Old installed version", encoding="utf-8")
        COPY.copy_to_copilot(self.destination)
        self.assertEqual(unrelated.read_text(encoding="utf-8"), "Unrelated skill")
        self.assertEqual(old.read_bytes(), (ROOT / "skills/create-feature-architecture/SKILL.md").read_bytes())
        asset = Path("skills/dazit-architecture-drawio/assets/DFEA-3319-architecture-example.png")
        self.assertEqual((self.destination / asset).read_bytes(), (ROOT / asset).read_bytes())
        pointer = self.destination / "skills/feature-architecture-workflow/workspace-root"
        self.assertEqual(pointer.read_text(encoding="utf-8").rstrip("\n"), str(ROOT))
        self.assertTrue((self.destination / "agents/feature-architect.agent.md").is_file())
        self.assertTrue((self.destination / "agents/kafka-expert.md").is_file())
        self.assertFalse((self.destination / "feature-work").exists())
        self.assertFalse(list(self.destination.rglob("__pycache__")))

    def test_symlink_target_refused_before_any_copy(self):
        outside = Path(self.temporary.name) / "outside.md"
        outside.write_text("Preserve me", encoding="utf-8")
        target = self.destination / "skills/create-feature-architecture/SKILL.md"
        target.parent.mkdir(parents=True)
        target.symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "symlink destination"):
            COPY.copy_to_copilot(self.destination)
        self.assertEqual(outside.read_text(encoding="utf-8"), "Preserve me")
        self.assertFalse((self.destination / "agents").exists())

    def test_default_destination_honors_copilot_home_and_runs_from_another_cwd(self):
        environment = os.environ.copy()
        environment["COPILOT_HOME"] = str(self.destination)
        result = subprocess.run(
            [sys.executable, str(SCRIPT)], cwd=self.temporary.name,
            env=environment, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((self.destination / "skills/feature-architecture-workflow/SKILL.md").is_file())

    def test_installed_helper_uses_workspace_pointer(self):
        COPY.copy_to_copilot(self.destination)
        skill = self.destination / "skills/feature-architecture-workflow"
        spec = importlib.util.spec_from_file_location("installed_feature_work", skill / "scripts/feature_work.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(module.resolve_repo(), ROOT)

    def test_repository_cannot_be_its_own_deployment_destination(self):
        with self.assertRaisesRegex(ValueError, "outside this repository"):
            COPY.copy_to_copilot(ROOT)

    def test_incomplete_skill_is_reported_before_copying(self):
        source = Path(self.temporary.name) / "incomplete-repo"
        (source / "skills/incomplete-skill").mkdir(parents=True)
        with patch.object(COPY, "REPO", source):
            with self.assertRaisesRegex(ValueError, "missing SKILL.md"):
                COPY.copy_to_copilot(self.destination)
        self.assertFalse(self.destination.exists())

    def test_home_is_used_when_copilot_home_is_unset(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(Path, "home", return_value=Path(self.temporary.name)):
            with patch.object(sys, "argv", [str(SCRIPT), "--dry-run"]), patch.object(COPY, "copy_to_copilot") as copy:
                COPY.main()
        copy.assert_called_once_with(str(Path(self.temporary.name) / ".copilot"), True)


if __name__ == "__main__":
    unittest.main()
