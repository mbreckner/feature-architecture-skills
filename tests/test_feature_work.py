import base64
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/feature-architecture-workflow/scripts/feature_work.py"
SPEC = importlib.util.spec_from_file_location("feature_work", SCRIPT)
WORK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WORK)
KEY = "DFEA-901"
URL = "https://confluence.example.test/pages/901/DFEA-901"


class FeatureWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="prezius-workflow-tests-")
        self.addCleanup(self.temporary.cleanup)
        self.repo = Path(self.temporary.name) / "workspace"
        (self.repo / ".git").mkdir(parents=True)
        (self.repo / "feature-work").mkdir()
        marker = self.repo / "skills/feature-architecture-workflow/SKILL.md"
        marker.parent.mkdir(parents=True)
        shutil.copy2(ROOT / "skills/feature-architecture-workflow/SKILL.md", marker)
        for skill in ("dazit-feature-architecture-html", "dazit-architecture-drawio"):
            shutil.copytree(ROOT / "skills" / skill / "scripts", self.repo / "skills" / skill / "scripts")
        self.feature = WORK.init_feature(self.repo, KEY, URL)

    def state(self):
        return WORK.load_feature(self.repo, KEY)[1]

    def assess(self):
        state = self.state()
        review = self.feature / state["review_dir"]
        (review / "assessment.md").write_text(
            "# Component overview\nApplication: enable the requested application type.\n\n"
            "# Decisions\nD1: reuse the current lifecycle, confirmed by the user.\n\n"
            "# Business questions\nNo unresolved business questions.\n",
            encoding="utf-8",
        )
        (review / "sources/feature-page.html").write_text("<p>AK1: application capability.</p>", encoding="utf-8")
        manifest_path = review / "sources/manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest.update(
            status="complete", captured_at="2026-11-24T14:00:00+01:00",
            pages=[{"url": URL, "id": "901", "revision": 1, "file": "feature-page.html"}],
        )
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        (self.feature / "decisions.md").write_text(
            "# Decisions\nD1: existing lifecycle. Confirmed by user.\n", encoding="utf-8",
        )
        return review

    def draft(self):
        self.assess()
        state = self.state()
        WORK.approve(self.feature, state, "User approved D1 and requested v1.")
        return WORK.new_version(self.feature, state, "Initial agreed scope")

    def artifacts(self, version, flag="No"):
        (version / f"{KEY}-architecture.drawio").write_text(
            '<mxGraphModel background="#FFFFFF" grid="1" guides="1" style="default-style2">'
            '<root><mxCell id="0"/><mxCell id="1" parent="0" value="Layer 0"/>'
            '<mxCell id="2" parent="1" value="example-service" vertex="1" '
            'style="shape=rect;fillColor=#f9cb9c;strokeColor=#333333;">'
            '<mxGeometry as="geometry" x="20" y="20" width="180" height="80"/></mxCell>'
            '<mxCell id="3" parent="2" value="1" vertex="1" '
            'style="shape=ellipse;fillColor=#ffff00;strokeColor=#000000;">'
            '<mxGeometry as="geometry" x="150" y="0" width="26" height="26"/></mxCell>'
            '</root></mxGraphModel>', encoding="utf-8",
        )
        (version / f"{KEY}-architecture.html").write_text(
            '<div class="content-wrapper">'
            '<ac:structured-macro ac:name="drawio" ac:schema-version="1" '
            'ac:macro-id="558d21ce-c9fa-46a5-bcb4-88b9e6da2978">'
            f'<ac:parameter ac:name="diagramName">{KEY}-architecture</ac:parameter>'
            '<ac:parameter ac:name="revision">1</ac:parameter></ac:structured-macro>'
            '<table class="wrapped"><tbody>'
            '<tr><th>#</th><th>Component</th><th>FF?</th><th>Description</th></tr>'
            f'<tr><td><strong>1</strong></td><td>example-service</td><td>{flag}</td>'
            '<td><strong>Modify application capability</strong></td></tr>'
            '</tbody></table></div>', encoding="utf-8",
        )
        (version / f"{KEY}-architecture.png").write_bytes(base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j+1sAAAAASUVORK5CYII="
        ))
        (version / "documentation-updates.md").write_text(
            "# Documentation updates\nUpdate the linked application use-case input table.\n", encoding="utf-8",
        )
        (version / "changes.md").write_text(
            "# Changes\nAK1 is covered by architecture row 1 and decision D1.\n", encoding="utf-8",
        )

    def ready(self):
        version = self.draft()
        self.artifacts(version)
        WORK.mark_ready(self.repo, self.feature, self.state(), "test fixture", "Gate test only; no feature generated.")
        return version

    def test_initial_intake_does_not_create_a_version_and_requires_assessment(self):
        state = self.state()
        self.assertFalse((self.feature / "v1").exists())
        with self.assertRaisesRegex(ValueError, "Complete the assessment"):
            WORK.approve(self.feature, state, "User approved.")
        with self.assertRaisesRegex(ValueError, "expected"):
            WORK.new_version(self.feature, state, "Scope")

    def test_duplicate_intake_and_invalid_key_cannot_overwrite_or_escape(self):
        original = (self.feature / "state.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "already exists"):
            WORK.init_feature(self.repo, KEY, URL)
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--repo", str(self.repo), "init", "../../outside", "--url", URL],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertFalse((Path(self.temporary.name) / "outside").exists())
        self.assertEqual((self.feature / "state.json").read_bytes(), original)

    def test_approval_is_invalidated_by_changed_sources_or_decisions(self):
        review = self.assess()
        for path in (review / "sources/feature-page.html", self.feature / "decisions.md"):
            with self.subTest(path=path.name):
                state = self.state()
                WORK.approve(self.feature, state, "User approved the current scope.")
                path.write_text(path.read_text(encoding="utf-8") + "\nChanged requirement.", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "changed after approval"):
                    WORK.new_version(self.feature, state, "Scope")
                self.assertFalse((self.feature / "v1").exists())

    def test_existing_version_directory_is_never_overwritten(self):
        self.assess()
        state = self.state()
        WORK.approve(self.feature, state, "User approved.")
        existing = self.feature / "v1"
        existing.mkdir()
        marker = existing / "manual.txt"
        marker.write_text("Preserve me", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            WORK.new_version(self.feature, state, "Scope")
        self.assertEqual(marker.read_text(encoding="utf-8"), "Preserve me")
        self.assertEqual(self.state()["latest_version"], 0)

    def test_invalid_artifacts_cannot_be_marked_ready(self):
        version = self.draft()
        self.artifacts(version, flag="Nein")
        with self.assertRaisesRegex(ValueError, "FF\\? must be Yes, No or TBD"):
            WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Gate test")
        self.assertEqual(self.state()["phase"], "draft")
        self.assertFalse((version / "validation.md").exists())
        self.artifacts(version)
        (version / f"{KEY}-architecture.png").unlink()
        with self.assertRaisesRegex(ValueError, "Required version artifact"):
            WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Gate test")

    def test_ready_version_and_new_iteration_preserve_snapshots_and_manual_notes(self):
        history = self.feature / "versions.md"
        history.write_text(history.read_text(encoding="utf-8") + "\nManual publication note.\n", encoding="utf-8")
        first = self.ready()
        snapshot = WORK.digest_files(WORK.directory_files(first))
        state = self.state()
        review = WORK.start_review(self.feature, state)
        self.assertEqual(review, self.feature / "reviews/v2")
        with self.assertRaisesRegex(ValueError, "Complete the assessment"):
            WORK.approve(self.feature, state, "User approved.")
        self.assess()
        source = review / "sources/feature-page.html"
        source.write_text("<p>AK1 changed; AK2 added.</p>", encoding="utf-8")
        state = self.state()
        WORK.approve(self.feature, state, "User approved D2 for changed AKs.")
        second = WORK.new_version(self.feature, state, "AK1 changed and AK2 added")
        self.assertEqual(second, self.feature / "v2")
        self.assertEqual(WORK.digest_files(WORK.directory_files(first)), snapshot)
        self.assertIn("Manual publication note.", history.read_text(encoding="utf-8"))
        self.assertIn("AK1 changed and AK2 added", history.read_text(encoding="utf-8"))
        self.assertEqual([v["status"] for v in state["versions"]], ["Ready", "Draft"])

    def test_changed_ready_version_is_reported_not_restored(self):
        first = self.ready()
        changes = first / "changes.md"
        changes.write_text("Manual edit", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "has changed"):
            WORK.start_review(self.feature, self.state())
        with self.assertRaisesRegex(ValueError, "has changed"):
            WORK.correct_version(self.feature, self.state(), "User explicitly requested correcting v1.")
        self.assertEqual(changes.read_text(encoding="utf-8"), "Manual edit")
        self.assertFalse((self.feature / "reviews/v2").exists())

    def test_explicit_correction_keeps_version_and_records_previous_snapshot(self):
        first = self.ready()
        original = self.state()["versions"][0]
        previous_hash = original["snapshot_sha256"]
        with self.assertRaisesRegex(ValueError, "explicit user's authorization"):
            WORK.correct_version(self.feature, self.state(), " ")
        corrected = WORK.correct_version(
            self.feature, self.state(), "User: correct v1 directly, no new version.",
        )
        self.assertEqual(corrected, first)
        (first / "changes.md").write_text(
            "# Changes\nUser-authorized diagram correction without new requirements.\n",
            encoding="utf-8",
        )
        WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Correction gate test.")
        state = self.state()
        version = state["versions"][0]
        self.assertEqual(state["latest_version"], 1)
        self.assertEqual(len(state["versions"]), 1)
        self.assertEqual(version["input_sha256"], original["input_sha256"])
        correction = version["corrections"][0]
        self.assertEqual(correction["previous_snapshot_sha256"], previous_hash)
        self.assertEqual(correction["snapshot_sha256"], version["snapshot_sha256"])
        self.assertNotEqual(correction["snapshot_sha256"], previous_hash)
        self.assertEqual(correction["status"], "Ready")
        self.assertIn("no new version", (self.feature / "versions.md").read_text(encoding="utf-8"))
        self.assertFalse((self.feature / "v2").exists())
        WORK.verify_ready_versions(self.feature, state)

    def test_correction_discards_only_untouched_pending_review(self):
        first = self.ready()
        review = WORK.start_review(self.feature, self.state())
        self.assertEqual(
            WORK.correct_version(self.feature, self.state(), "User: correct v1 in place."),
            first,
        )
        self.assertFalse(review.exists())
        self.assertEqual(self.state()["review_dir"], "v1")
        self.assertEqual(self.state()["latest_version"], 1)

    def test_correction_rejects_changed_decisions_and_preserves_edited_review(self):
        self.ready()
        decisions = self.feature / "decisions.md"
        original = decisions.read_bytes()
        decisions.write_text("New business rule", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Approved inputs changed"):
            WORK.correct_version(self.feature, self.state(), "User: correct v1 in place.")
        self.assertEqual(self.state()["phase"], "ready")
        decisions.write_bytes(original)
        review = WORK.start_review(self.feature, self.state())
        context = review / "sources/additional-context.md"
        context.write_text("Preserve this discussion.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "pending review has changes"):
            WORK.correct_version(self.feature, self.state(), "User: correct v1 in place.")
        self.assertEqual(context.read_text(encoding="utf-8"), "Preserve this discussion.")
        self.assertEqual(self.state()["phase"], "review")

    def test_correction_with_update_decisions_curates_decisions_in_place(self):
        first = self.ready()
        old_input = self.state()["versions"][0]["input_sha256"]
        WORK.correct_version(
            self.feature, self.state(),
            "User requested curating decisions.md in v1.", update_decisions=True,
        )
        curated = "# DFEA-901 - Architecture Decisions\n\n| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |\n|---|---|---|---|---|---|\n| D1 | Flow | Reuse existing lifecycle | Separate flow | Less duplication | Agreed |\n"
        (self.feature / "decisions.md").write_text(curated, encoding="utf-8")
        (first / "decisions.md").write_text(curated, encoding="utf-8")
        WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Curated decisions in v1.")
        state = self.state()
        self.assertEqual(state["phase"], "ready")
        self.assertNotEqual(state["versions"][0]["input_sha256"], old_input)
        self.assertEqual(state["versions"][0]["corrections"][-1]["previous_input_sha256"], old_input)
        WORK.verify_ready_versions(self.feature, state)

    def test_changed_draft_requires_explicit_supersession_and_new_approval(self):
        first = self.draft()
        snapshot = WORK.digest_files(WORK.directory_files(first))
        (self.feature / "decisions.md").write_text("D1 changed by user", encoding="utf-8")
        state = self.state()
        with self.assertRaisesRegex(ValueError, "supersede-draft"):
            WORK.start_review(self.feature, state)
        WORK.start_review(self.feature, state, supersede_draft=True)
        with self.assertRaisesRegex(ValueError, "expected"):
            WORK.new_version(self.feature, state, "Changed scope")
        self.assess()
        state = self.state()
        WORK.approve(self.feature, state, "User explicitly approved the revised direction.")
        second = WORK.new_version(self.feature, state, "Revised scope")
        self.assertEqual(second.name, "v2")
        self.assertEqual(state["versions"][0]["status"], "Superseded Draft")
        self.assertEqual(WORK.digest_files(WORK.directory_files(first)), snapshot)

    def test_symlink_sources_and_external_workspaces_are_rejected(self):
        review = self.assess()
        (review / "sources/external.html").symlink_to(self.feature / "decisions.md")
        with self.assertRaisesRegex(ValueError, "symlinks"):
            WORK.approve(self.feature, self.state(), "User approved.")
        with self.assertRaisesRegex(ValueError, "Workspace not found"):
            WORK.resolve_repo(self.temporary.name)


if __name__ == "__main__":
    unittest.main()
