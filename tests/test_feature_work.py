import base64
import copy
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


class WorkflowFixture:
    schema_version = 2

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
        if self.schema_version == 2:
            self.feature = WORK.init_feature(self.repo, KEY, URL)
        else:
            self.feature = self.repo / "feature-work" / KEY
            sources = self.feature / "initial/sources"
            sources.mkdir(parents=True)
            (self.feature / "initial/assessment.md").write_text(
                WORK.render_template("assessment.md", feature_key=KEY, assessment_title="Initial assessment"),
                encoding="utf-8",
            )
            (self.feature / "decisions.md").write_text("# Decisions\n", encoding="utf-8")
            (sources / "manifest.json").write_text(WORK.json_text({
                "feature_url": URL, "captured_at": None, "status": "pending",
                "pages": [], "attachments": [], "repositories": [],
                "additional_context": [], "missing": [],
            }), encoding="utf-8")
            (self.feature / "versions.md").write_text(
                f"# {KEY}\n\n{WORK.START}\n{WORK.END}\n", encoding="utf-8",
            )
            WORK.save_state(self.feature, {
                "schema_version": 1, "feature_key": KEY, "feature_url": URL,
                "phase": "initial", "latest_version": 0, "review_dir": "initial",
                "approval": None, "versions": [],
            })

    def records(self, directory):
        return directory / "ai" if self.schema_version == 2 else directory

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
        records = self.records(review)
        if self.schema_version == 2:
            (records / "analysis.md").write_text(
                "# Evidence\nAK1: reuse the existing application capability; see sources/feature-page.html.\n",
                encoding="utf-8",
            )
        (records / "sources/feature-page.html").write_text("<p>AK1: application capability.</p>", encoding="utf-8")
        manifest_path = records / "sources/manifest.json"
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
        if self.schema_version == 2:
            self.complete_changes(version)
        else:
            (version / "changes.md").write_text(
                "# Changes\nAK1 is covered by architecture row 1 and decision D1.\n", encoding="utf-8",
            )

    def complete_changes(self, version, correction_summary="Correct the diagram without new requirements."):
        WORK.compare_version(self.feature, self.state())
        path = version / "ai/changes.json"
        record = WORK.read_json(path)
        record["status"] = "complete"
        for category in record["categories"].values():
            category.update(status="unchanged", summary="Approved scope unchanged.", items=[])
        before = {point["id"]: point for point in record["fa"]["baseline"]}
        after = {point["id"]: point for point in record["fa"]["current"]}
        for point in record["fa"]["points"]:
            status = point["status"]
            if status in {"added", "initial"}:
                point.update(kind=status, after=after[point["id"]]["text"], related=["AK1"])
            elif status == "removed":
                point.update(kind=status, before=before[point["id"]]["text"], related=["AK1"])
            elif status == "changed" and point["kind"] != "roll-up":
                point.update(
                    kind="substantive", before=before[point["id"]]["text"],
                    after=after[point["id"]]["text"], related=["D1"],
                )
        for correction in record["corrections"]:
            if not correction["summary"]:
                correction.update(summary=correction_summary, artifacts=[f"{KEY}-architecture.drawio"])
        path.write_text(WORK.json_text(record), encoding="utf-8")
        WORK.sync_changes(self.feature, self.state())
        return record

    def ready(self):
        version = self.draft()
        self.artifacts(version)
        WORK.mark_ready(self.repo, self.feature, self.state(), "test fixture", "Gate test only; no feature generated.")
        return version


class FeatureWorkflowTest(WorkflowFixture, unittest.TestCase):
    def test_initial_intake_does_not_create_a_version_and_requires_assessment(self):
        state = self.state()
        self.assertFalse((self.feature / "v1").exists())
        with self.assertRaisesRegex(ValueError, "Complete the assessment"):
            WORK.approve(self.feature, state, "User approved.")
        with self.assertRaisesRegex(ValueError, "expected"):
            WORK.new_version(self.feature, state, "Scope")

    def test_duplicate_intake_and_invalid_key_cannot_overwrite_or_escape(self):
        state_path = self.records(self.feature) / "state.json"
        original = state_path.read_bytes()
        with self.assertRaisesRegex(ValueError, "already exists"):
            WORK.init_feature(self.repo, KEY, URL)
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--repo", str(self.repo), "init", "../../outside", "--url", URL],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertFalse((Path(self.temporary.name) / "outside").exists())
        self.assertEqual(state_path.read_bytes(), original)

    def test_approval_is_invalidated_by_changed_sources_or_decisions(self):
        review = self.assess()
        for path in (self.records(review) / "sources/feature-page.html", self.feature / "decisions.md"):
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
        self.assertFalse((self.records(version) / "validation.md").exists())
        self.artifacts(version)
        (version / f"{KEY}-architecture.png").unlink()
        with self.assertRaisesRegex(ValueError, "Required version artifact"):
            WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Gate test")

    def test_explicit_diagram_deferral_approves_html_without_generating_a_preview(self):
        version = self.draft()
        self.artifacts(version)
        drawio = version / f"{KEY}-architecture.drawio"
        original = drawio.read_bytes()
        (version / f"{KEY}-architecture.png").unlink()
        state = self.state()
        approved_input = state["approval"]["input_sha256"]

        WORK.approve_version(
            self.repo, self.feature, state,
            "User approved the architecture and explicitly deferred diagram validation.",
            defer_diagram=True, diagram_from="v1",
        )

        self.assertEqual(self.state()["versions"][0]["status"], "Approved")
        self.assertEqual(self.state()["versions"][0]["input_sha256"], approved_input)
        self.assertEqual(drawio.read_bytes(), original)
        self.assertFalse((version / f"{KEY}-architecture.png").exists())
        self.assertIn("Approved (diagram deferred)", (self.feature / "versions.md").read_text())
        report = (self.records(version) / "validation.md").read_text()
        self.assertIn("not a fully validated Ready", report)
        snapshot = WORK.digest_files(WORK.directory_files(version))
        WORK.start_review(self.feature, self.state())
        self.assess()
        WORK.approve(self.feature, self.state(), "User approved the next review.")
        second = WORK.new_version(self.feature, self.state(), "Changed scope")
        self.assertEqual(WORK.digest_files(WORK.directory_files(version)), snapshot)
        self.artifacts(second)
        for extension in ("drawio", "png"):
            (second / f"{KEY}-architecture.{extension}").unlink()
        WORK.approve_version(
            self.repo, self.feature, self.state(), "User approved HTML only.",
            defer_diagram=True, diagram_from="v1",
        )
        self.assertFalse((second / f"{KEY}-architecture.drawio").exists())
        self.assertFalse((second / f"{KEY}-architecture.png").exists())
        (version / "changes.md").write_text("Manual edit", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Approved v1 has changed"):
            WORK.start_review(self.feature, self.state())
        self.assertEqual((version / "changes.md").read_text(), "Manual edit")
        self.assertFalse((self.feature / "reviews/v3").exists())

    def test_diagram_deferral_cannot_bypass_approval_inputs_or_html_validation(self):
        version = self.draft()
        self.artifacts(version)
        for note, deferred in (("User approved.", False), (" ", True)):
            with self.subTest(note=note, deferred=deferred), self.assertRaisesRegex(ValueError, "explicit user"):
                WORK.approve_version(self.repo, self.feature, self.state(), note, deferred)
        for relative in (("ai/analysis.md",) if self.schema_version == 2 else ("assessment.md",)):
            path = version / relative
            original = path.read_bytes()
            path.write_text("Unapproved input", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Approved inputs changed"):
                WORK.approve_version(self.repo, self.feature, self.state(), "User approved.", True)
            path.write_bytes(original)
        self.artifacts(version, flag="Nein")
        with self.assertRaisesRegex(ValueError, "FF\\? must be Yes, No or TBD"):
            WORK.approve_version(self.repo, self.feature, self.state(), "User approved.", True)
        self.assertEqual(self.state()["phase"], "draft")
        self.assertFalse((self.records(version) / "output-approval.json").exists())
        self.artifacts(version)
        if self.schema_version == 2:
            path = version / "ai/changes.json"
            record = WORK.read_json(path)
            record["status"] = "pending"
            path.write_text(WORK.json_text(record), encoding="utf-8")
        else:
            (version / "changes.md").write_text("<!-- changes-pending -->", encoding="utf-8")
        with self.assertRaises(ValueError):
            WORK.approve_version(self.repo, self.feature, self.state(), "User approved.", True)
        self.assertEqual(self.state()["phase"], "draft")

    def test_diagram_deferral_cannot_finish_an_in_place_ready_correction(self):
        self.ready()
        WORK.correct_version(self.feature, self.state(), "User requested an output-only correction.")
        with self.assertRaisesRegex(ValueError, "normal Ready validation"):
            WORK.approve_version(self.repo, self.feature, self.state(), "User approved.", True)

    def test_explicit_approved_output_correction_retains_diagram_deferral_and_version(self):
        version = self.draft()
        self.artifacts(version)
        drawio = version / f"{KEY}-architecture.drawio"
        source = drawio.read_bytes()
        (version / f"{KEY}-architecture.png").unlink()
        WORK.approve_version(
            self.repo, self.feature, self.state(), "User approved with diagrams deferred.",
            defer_diagram=True, diagram_from="v1",
        )
        original = self.state()["versions"][0]
        self.assertEqual(
            WORK.correct_version(self.feature, self.state(), "User: correct v1 HTML in place."),
            version,
        )
        html = version / f"{KEY}-architecture.html"
        html.write_text(
            html.read_text().replace("Modify application capability", "Clarify application capability"),
            encoding="utf-8",
        )
        if self.schema_version == 2:
            self.complete_changes(version, correction_summary="Correct the requested HTML wording.")
        WORK.approve_version(
            self.repo, self.feature, self.state(), "User approved the exact output-only correction.",
            defer_diagram=True, diagram_from="v1",
        )
        state = self.state()
        current = state["versions"][0]
        correction = current["corrections"][-1]
        self.assertEqual(state["phase"], "version-approved")
        self.assertEqual(state["latest_version"], 1)
        self.assertEqual(current["status"], "Approved")
        self.assertEqual(current["input_sha256"], original["input_sha256"])
        self.assertEqual(correction["previous_status"], "Approved")
        self.assertEqual(correction["previous_snapshot_sha256"], original["snapshot_sha256"])
        self.assertEqual(correction["status"], "Approved")
        self.assertEqual(correction["snapshot_sha256"], current["snapshot_sha256"])
        self.assertNotEqual(current["snapshot_sha256"], original["snapshot_sha256"])
        self.assertEqual(drawio.read_bytes(), source)
        self.assertFalse((version / f"{KEY}-architecture.png").exists())
        self.assertFalse((self.feature / "v2").exists())
        WORK.verify_ready_versions(self.feature, state)

    def test_approved_output_correction_cannot_change_inputs_or_decisions(self):
        version = self.draft()
        self.artifacts(version)
        WORK.approve_version(self.repo, self.feature, self.state(), "User approved.", True)
        with self.assertRaisesRegex(ValueError, "preserve approved inputs and decisions"):
            WORK.correct_version(
                self.feature, self.state(), "User requested a correction.", update_decisions=True,
            )
        WORK.correct_version(self.feature, self.state(), "User: correct only the current output.")
        for path in (version / "assessment.md", self.feature / "decisions.md"):
            original = path.read_bytes()
            path.write_text("Unapproved input change", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Approved inputs changed"):
                WORK.approve_version(self.repo, self.feature, self.state(), "User approved.", True)
            path.write_bytes(original)
        self.assertEqual(self.state()["phase"], "draft")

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
        source = self.records(review) / "sources/feature-page.html"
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
        if self.schema_version == 2:
            self.complete_changes(first)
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
        self.assertIn(
            "Correct the diagram" if self.schema_version == 2 else "no new version",
            (self.feature / "versions.md").read_text(encoding="utf-8"),
        )
        self.assertFalse((self.feature / "v2").exists())
        WORK.verify_ready_versions(self.feature, state)

    def test_explicit_adoption_preserves_edited_outputs_and_records_both_snapshots(self):
        first = self.ready()
        previous_hash = self.state()["versions"][0]["snapshot_sha256"]
        html = first / f"{KEY}-architecture.html"
        edited = html.read_bytes().replace(
            b"</div>", b"<!-- Architect's manual output edit. -->\n</div>", 1,
        )
        html.write_bytes(edited)
        current_hash = WORK.digest_files(WORK.directory_files(first))

        corrected = WORK.correct_version(
            self.feature, self.state(), "User explicitly authorized adopting the edited baseline.",
            adopt_current_snapshot=current_hash,
        )

        self.assertEqual(corrected, first)
        self.assertEqual(html.read_bytes(), edited)
        self.assertEqual(self.state()["phase"], "draft")
        correction = self.state()["versions"][0]["corrections"][-1]
        self.assertEqual(correction["previous_snapshot_sha256"], previous_hash)
        self.assertEqual(correction["adopted_snapshot_sha256"], current_hash)
        self.assertEqual(correction["status"], "Draft")
        if self.schema_version == 2:
            self.complete_changes(first, correction_summary="Adopt the architect's manual output edit.")
        WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Adopted baseline gate test.")
        WORK.verify_ready_versions(self.feature, self.state())

    def test_adoption_rejects_missing_authorization_and_an_inexact_snapshot(self):
        first = self.ready()
        html = first / f"{KEY}-architecture.html"
        html.write_bytes(html.read_bytes() + b"\n<!-- Manual edit. -->\n")
        current_hash = WORK.digest_files(WORK.directory_files(first))
        with self.assertRaisesRegex(ValueError, "explicit user's authorization"):
            WORK.correct_version(
                self.feature, self.state(), " ", adopt_current_snapshot=current_hash,
            )
        for value in ("not-a-sha256", "0" * 64):
            with self.subTest(hash=value), self.assertRaisesRegex(ValueError, "snapshot"):
                WORK.correct_version(
                    self.feature, self.state(), "User authorized baseline adoption.",
                    adopt_current_snapshot=value,
                )
        html.write_bytes(html.read_bytes() + b"\n<!-- Later edit. -->\n")
        with self.assertRaisesRegex(ValueError, "current snapshot changed"):
            WORK.correct_version(
                self.feature, self.state(), "User authorized baseline adoption.",
                adopt_current_snapshot=current_hash,
            )
        self.assertEqual(self.state()["phase"], "ready")

    def test_adoption_still_rejects_changed_approved_inputs(self):
        first = self.ready()
        paths = [
            first / "assessment.md",
            first / "decisions.md",
            self.records(first) / "sources/feature-page.html",
            self.feature / "decisions.md",
        ]
        if self.schema_version == 2:
            paths.append(self.records(first) / "analysis.md")
        for path in paths:
            with self.subTest(path=path.relative_to(self.feature)):
                original = path.read_bytes()
                path.write_bytes(original + b"\nChanged approved input.\n")
                current_hash = WORK.digest_files(WORK.directory_files(first))
                try:
                    with self.assertRaisesRegex(ValueError, "Approved inputs changed"):
                        WORK.correct_version(
                            self.feature, self.state(), "User authorized adopting outputs only.",
                            adopt_current_snapshot=current_hash,
                        )
                finally:
                    path.write_bytes(original)
                self.assertEqual(self.state()["phase"], "ready")

    def test_adoption_does_not_ignore_changed_older_ready_versions(self):
        first = self.ready()
        WORK.start_review(self.feature, self.state())
        self.assess()
        WORK.approve(self.feature, self.state(), "User approved v2.")
        second = WORK.new_version(self.feature, self.state(), "Agreed second version")
        self.artifacts(second)
        WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Second version gate test.")
        for version in (first, second):
            html = version / f"{KEY}-architecture.html"
            html.write_bytes(html.read_bytes() + b"\n<!-- Manual edit. -->\n")
        current_hash = WORK.digest_files(WORK.directory_files(second))
        with self.assertRaisesRegex(ValueError, "Ready v1 has changed"):
            WORK.correct_version(
                self.feature, self.state(), "User authorized adopting v2 outputs only.",
                adopt_current_snapshot=current_hash,
            )
        self.assertEqual(self.state()["phase"], "ready")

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
        context = self.records(review) / "sources/additional-context.md"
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
        if self.schema_version == 2:
            self.complete_changes(first, correction_summary="Curate the agreed decision log.")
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
        (self.records(review) / "sources/external.html").symlink_to(self.feature / "decisions.md")
        with self.assertRaisesRegex(ValueError, "symlinks"):
            WORK.approve(self.feature, self.state(), "User approved.")
        with self.assertRaisesRegex(ValueError, "Workspace not found"):
            WORK.resolve_repo(self.temporary.name)


class LegacyFeatureWorkflowTest(FeatureWorkflowTest):
    schema_version = 1

    def test_pre_upgrade_untouched_review_can_still_be_discarded_for_a_correction(self):
        first = self.ready()
        review = WORK.start_review(self.feature, self.state())
        state = self.state()
        state.pop("review_seed_sha256")
        WORK.save_state(self.feature, state)
        WORK.correct_version(self.feature, self.state(), "User explicitly requested correcting v1.")
        self.assertFalse(review.exists())
        self.assertTrue(first.exists())


class ReadableOutputTest(WorkflowFixture, unittest.TestCase):
    def write_rows(self, version, rows):
        path = version / f"{KEY}-architecture.html"
        html = path.read_text(encoding="utf-8")
        start = html.index("<table")
        end = html.index("</table>", start) + len("</table>")
        table = (
            '<table class="wrapped"><tbody><tr><th>#</th><th>Component</th>'
            '<th>FF?</th><th>Description</th></tr>'
            + "".join(
                f"<tr><td><strong>{number}</strong></td><td>component-{number}</td>"
                f"<td>{flag}</td><td>{description}</td></tr>"
                for number, flag, description in rows
            ) + "</tbody></table>"
        )
        path.write_text(html[:start] + table + html[end:], encoding="utf-8")

    def next_draft(self):
        WORK.start_review(self.feature, self.state(), supersede_draft=True)
        self.assess()
        WORK.approve(self.feature, self.state(), "User approved the changed FA points.")
        return WORK.new_version(self.feature, self.state(), "Apply the agreed point changes.")

    def test_analysis_is_required_and_fingerprinted_in_both_review_and_snapshot(self):
        review = self.assess()
        analysis = review / "ai/analysis.md"
        original = analysis.read_text(encoding="utf-8")
        analysis.write_text("<!-- analysis-pending -->", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Complete ai/analysis.md"):
            WORK.approve(self.feature, self.state(), "User approved.")
        analysis.write_text(original, encoding="utf-8")
        WORK.approve(self.feature, self.state(), "User approved.")
        analysis.write_text(original + "\nChanged baseline.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "changed after approval"):
            WORK.new_version(self.feature, self.state(), "Scope")
        WORK.approve(self.feature, self.state(), "User approved the new evidence.")
        version = WORK.new_version(self.feature, self.state(), "Scope")
        self.artifacts(version)
        (version / "ai/analysis.md").write_text("Changed snapshot evidence.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Approved inputs changed"):
            WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Gate test")
        self.assertFalse((self.feature / "state.json").exists())
        self.assertFalse((version / "sources").exists())
        self.assertFalse((version / "validation.md").exists())

    def test_point_views_cover_changed_unchanged_added_and_removed_subsections(self):
        first = self.draft()
        self.artifacts(first)
        self.write_rows(first, [
            (1, "No", "<p><strong>A) Rule</strong></p><p>Old rule.</p>"
                      "<p><strong>B) Search</strong></p><p>Keep this rule.</p>"),
            (2, "No", "<p><strong>A) Obsolete flow</strong></p><p>Remove this flow.</p>"),
            (3, "No", "<p>Existing shared type.</p>"),
        ])
        self.complete_changes(first)
        second = self.next_draft()
        self.artifacts(second)
        self.write_rows(second, [
            (1, "No", "<p><strong>A) Rule</strong></p><p>New rule.</p>"
                      "<p><strong>B) Search</strong></p><p>Keep this rule.</p>"),
            (3, "No", "<p>Existing shared type.</p>"),
            (4, "Yes", "<p><strong>A) New integration</strong></p><p>Fetch details by API.</p>"),
        ])
        record = self.complete_changes(second)
        expected = {
            "#1": "changed", "#1A": "changed", "#1B": "unchanged",
            "#2": "removed", "#2A": "removed", "#3": "unchanged",
            "#4": "added", "#4A": "added",
        }
        self.assertEqual({point["id"]: point["status"] for point in record["fa"]["points"]}, expected)
        record["categories"]["business"] = {
            "status": "changed", "summary": "B1 answered; B2 reopened.",
            "items": [
                {"id": "B1", "status": "answered", "before": "Open", "after": "Use the new rule.", "note": ""},
                {"id": "B2", "status": "reopened", "before": "Agreed", "after": "Open", "note": "Await business."},
            ],
        }
        (second / "ai/changes.json").write_text(WORK.json_text(record), encoding="utf-8")
        WORK.sync_changes(self.feature, self.state())
        history = (self.feature / "versions.md").read_text(encoding="utf-8")
        detail = (second / "changes.md").read_text(encoding="utf-8")
        self.assertIn("**FA changed:** #1, #1A", history)
        self.assertIn("**FA unchanged:** #1B, #3", history)
        self.assertIn("**FA removed:** #2, #2A", history)
        self.assertIn("v1 (Superseded Draft)", history)
        self.assertLess(history.index("## [v2]"), history.index("## [v1]"))
        self.assertIn("| #1A | Changed (substantive) | A) Rule Old rule. -> A) Rule New rule.", detail)
        self.assertIn("| #1B | Unchanged |", detail)
        self.assertIn("| B1 | Answered |", detail)
        self.assertIn("| B2 | Reopened |", detail)
        self.assertNotIn("User approved", history)
        self.assertNotIn("sha256", history)

    def test_ready_rejects_missing_duplicate_stale_pending_and_false_unchanged_points(self):
        first = self.draft()
        self.artifacts(first)
        self.write_rows(first, [(1, "No", "<p><strong>A) Rule</strong></p><p>Old rule.</p>")])
        self.complete_changes(first)
        second = self.next_draft()
        self.artifacts(second)
        self.write_rows(second, [(1, "No", "<p><strong>A) Rule</strong></p><p>New rule.</p>")])
        record = self.complete_changes(second)
        state = self.state()
        mutations = [
            ("missing", lambda value: value["fa"]["points"].pop(), "every row and subsection"),
            ("duplicate", lambda value: value["fa"]["points"].append(value["fa"]["points"][0]), "every row and subsection"),
            ("stale", lambda value: value["fa"]["current"].pop(), "stale or incomplete"),
            ("pending", lambda value: value.update(status="pending"), "Complete ai/changes.json"),
            ("unreviewed", lambda value: value["fa"]["points"][1].update(kind="pending"), "pending FA comparison"),
            ("false unchanged", lambda value: value["fa"]["points"][0].update(status="unchanged"), "row roll-up"),
            ("malformed", lambda value: value["fa"].update(points={}), "Invalid or missing fa.points"),
            ("category pending", lambda value: value["categories"]["business"].update(status="pending"), "pending business"),
        ]
        for label, mutate, message in mutations:
            with self.subTest(label=label):
                invalid = copy.deepcopy(record)
                mutate(invalid)
                (second / "ai/changes.json").write_text(WORK.json_text(invalid), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, message):
                    WORK.mark_ready(self.repo, self.feature, state, "fixture", "Gate test")
                self.assertEqual(state["phase"], "draft")

    def test_compare_detects_wording_link_and_flag_changes_without_rewriting_unchanged_sections(self):
        first = self.draft()
        self.artifacts(first)
        self.write_rows(first, [(1, "No", "<p><strong>A) Rule</strong></p><p>Allow the action.</p>"
                               '<p><strong>B) Link</strong></p><p><a href="https://example.test/old">Details</a></p>')])
        self.complete_changes(first)
        second = self.next_draft()
        self.artifacts(second)
        self.write_rows(second, [(1, "Yes", "<p><strong>A) Rule</strong></p><p>Permit the action.</p>"
                                '<p><strong>B) Link</strong></p><p><a href="https://example.test/new">Details</a></p>')])
        record = self.complete_changes(second)
        points = {point["id"]: point for point in record["fa"]["points"]}
        self.assertEqual({key: value["status"] for key, value in points.items()},
                         {"#1": "changed", "#1A": "changed", "#1B": "changed"})
        points["#1A"]["kind"] = "wording"
        (second / "ai/changes.json").write_text(WORK.json_text(record), encoding="utf-8")
        WORK.sync_changes(self.feature, self.state())
        self.assertIn("| #1A | Changed (wording)", (second / "changes.md").read_text(encoding="utf-8"))
        before = (second / f"{KEY}-architecture.html").read_bytes()
        WORK.compare_version(self.feature, self.state())
        self.assertEqual((second / f"{KEY}-architecture.html").read_bytes(), before)
        self.assertEqual(WORK.read_json(second / "ai/changes.json")["fa"]["points"][1]["kind"], "wording")

    def test_formatting_only_changes_require_a_recorded_exception_not_a_false_scope_change(self):
        first = self.draft()
        self.artifacts(first)
        self.write_rows(first, [(1, "No", "<p><strong>A) Rule</strong></p><p>Keep the rule.</p>")])
        self.complete_changes(first)
        second = self.next_draft()
        self.artifacts(second)
        self.write_rows(second, [(1, "No", "<p><u>A)\n  Rule</u></p><p>Keep the rule.</p>")])
        WORK.compare_version(self.feature, self.state())
        path = second / "ai/changes.json"
        record = WORK.read_json(path)
        self.assertTrue(all(point["status"] == "unchanged" for point in record["fa"]["points"]))
        record["status"] = "complete"
        for category in record["categories"].values():
            category.update(status="unchanged", summary="Scope unchanged.")
        path.write_text(WORK.json_text(record), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "explicit authorization for formatting-only"):
            WORK.sync_changes(self.feature, self.state())
        record["artifact_changes"] = [{
            "summary": "Authorized heading markup correction; FA scope unchanged.",
            "points": ["#1", "#1A"], "authorization": "User explicitly requested this markup correction.",
        }]
        path.write_text(WORK.json_text(record), encoding="utf-8")
        WORK.sync_changes(self.feature, self.state())
        self.assertIn("**FA unchanged:** #1, #1A", (self.feature / "versions.md").read_text(encoding="utf-8"))

    def test_html_edits_reset_comparison_and_untouched_ready_ai_files_are_protected(self):
        version = self.draft()
        self.artifacts(version)
        before = WORK.read_json(version / "ai/changes.json")
        path = version / f"{KEY}-architecture.html"
        path.write_text(
            path.read_text(encoding="utf-8").replace("Modify application capability", "Extend the capability"),
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "stale or incomplete"):
            WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Gate test")
        WORK.compare_version(self.feature, self.state())
        record = WORK.read_json(version / "ai/changes.json")
        self.assertEqual(record["status"], "pending")
        self.assertNotEqual(record["fa"]["current"], before["fa"]["current"])
        self.complete_changes(version)
        WORK.mark_ready(self.repo, self.feature, self.state(), "fixture", "Gate test")
        (version / "ai/validation.md").write_text("Manually changed report.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Ready v1 has changed"):
            WORK.start_review(self.feature, self.state())

    def test_nested_or_duplicate_headings_cannot_hide_missing_fa_points(self):
        version = self.draft()
        self.artifacts(version)
        for description, message in (
            ("<div><p><strong>A) Nested section</strong></p><p>Rule.</p></div>", "Nested FA headings"),
            ("<p><strong>A) First</strong></p><p><strong>A) Reused ID</strong></p>", "Duplicate FA subsection"),
        ):
            with self.subTest(message=message):
                self.write_rows(version, [(1, "No", description)])
                with self.assertRaisesRegex(ValueError, message):
                    WORK.compare_version(self.feature, self.state())

    def test_literal_example_whitespace_is_not_hidden_as_a_layout_change(self):
        first = self.draft()
        self.artifacts(first)
        self.write_rows(first, [(1, "No", "<p><strong>A) Rule</strong></p>"
                               "<pre>if allowed:\n    cancel()\nrecord()</pre>")])
        self.complete_changes(first)
        second = self.next_draft()
        self.artifacts(second)
        self.write_rows(second, [(1, "No", "<p><strong>A) Rule</strong></p>"
                                "<pre>if allowed:\n    cancel()\n    record()</pre>")])
        WORK.compare_version(self.feature, self.state())
        record = WORK.read_json(second / "ai/changes.json")
        self.assertEqual(
            {point["id"]: point["status"] for point in record["fa"]["points"]},
            {"#1": "changed", "#1A": "changed"},
        )
        self.assertEqual(record["fa"]["baseline"][1]["text"], record["fa"]["current"][1]["text"])
        self.assertNotEqual(record["fa"]["baseline"][1]["literals"], record["fa"]["current"][1]["literals"])

    def test_published_baseline_must_be_captured_before_approval(self):
        review = self.assess()
        captured = review / "ai/sources/published-cell.html"
        captured.write_text(
            '<div class="content-wrapper"><table><tr><th>#</th><th>Component</th><th>FF?</th>'
            '<th>Description</th></tr><tr><td>1</td><td>example-service</td>'
            '<td>No</td><td><strong>Modify application capability</strong></td></tr></table></div>',
            encoding="utf-8",
        )
        WORK.approve(self.feature, self.state(), "User approved comparison against the published cell.")
        version = WORK.new_version(self.feature, self.state(), "Published baseline.")
        self.artifacts(version)
        with self.assertRaisesRegex(ValueError, "approved sources"):
            WORK.compare_version(self.feature, self.state(), "decisions.md", "Not captured FA")
        WORK.compare_version(
            self.feature, self.state(), "v1/ai/sources/published-cell.html", "Confluence revision 7",
        )
        record = WORK.read_json(version / "ai/changes.json")
        self.assertEqual(record["fa"]["points"][0]["status"], "unchanged")
        self.assertEqual(record["baseline"]["label"], "Confluence revision 7")
        self.assertEqual(record["status"], "pending")


class LegacyReadingViewTest(WorkflowFixture, unittest.TestCase):
    schema_version = 1

    def test_opt_in_export_preserves_originals_and_protects_manual_reading_edits(self):
        self.ready()
        before = {label: path.read_bytes() for label, path in WORK.directory_files(self.feature)}
        exported = WORK.export_reading_view(self.feature, self.state())
        for label, content in before.items():
            self.assertEqual((self.feature / label).read_bytes(), content, label)
        self.assertIn("pending human review", (exported / "versions.md").read_text(encoding="utf-8"))
        initial = (exported / "ai/manifest.json").read_bytes()
        WORK.export_reading_view(self.feature, self.state())
        self.assertEqual((exported / "ai/manifest.json").read_bytes(), initial)
        (self.feature / "TODO.md").write_text("New manual publication action.", encoding="utf-8")
        WORK.export_reading_view(self.feature, self.state())
        self.assertNotEqual((exported / "ai/manifest.json").read_bytes(), initial)
        history = exported / "versions.md"
        history.write_text("Manual reading notes.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "manual edits or extra files"):
            WORK.export_reading_view(self.feature, self.state())
        self.assertEqual(history.read_text(encoding="utf-8"), "Manual reading notes.")

    def test_ambiguous_historical_fa_stays_pending_instead_of_claiming_unchanged(self):
        version = self.draft()
        self.artifacts(version)
        path = version / f"{KEY}-architecture.html"
        html = path.read_text(encoding="utf-8").replace(
            "<strong>Modify application capability</strong>",
            "<p><strong>A) First</strong></p><p><strong>A) Duplicate</strong></p>",
        )
        path.write_text(html, encoding="utf-8")
        exported = WORK.export_reading_view(self.feature, self.state())
        history = (exported / "versions.md").read_text(encoding="utf-8")
        self.assertIn("Comparison blocked", history)
        self.assertIn("Duplicate FA subsection #1A", history)
        self.assertNotIn("**FA unchanged:**", history)
        WORK.load_feature(self.repo, KEY)


if __name__ == "__main__":
    unittest.main()
