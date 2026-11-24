import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("validate_confluence_html.py")
HEADER = "<tr><th>#</th><th>Component</th><th>FF?</th><th>Description</th></tr>"
ROW = (
    "<tr><td><strong>1a</strong></td><td><code>example-scs</code></td>"
    "<td>No</td><td><p><strong>Modify existing use cases</strong></p>"
    "<ul><li>Extend tenant-scoped access.</li></ul></td></tr>"
)


class ComponentTableValidationTest(unittest.TestCase):
    def validate(self, row=ROW, header=HEADER, details=""):
        html = (
            '<div class="content-wrapper">'
            '<ac:structured-macro ac:name="drawio" ac:schema-version="1" '
            'ac:macro-id="558d21ce-c9fa-46a5-bcb4-88b9e6da2978">'
            '<ac:parameter ac:name="diagramName">DFEA-XXXX-architecture</ac:parameter>'
            '<ac:parameter ac:name="revision">1</ac:parameter>'
            '</ac:structured-macro><table class="wrapped"><tbody>'
            f"{header}{row}</tbody></table>{details}</div>"
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "architecture.html"
            path.write_text(html, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path)],
                capture_output=True,
                text=True,
                check=False,
            )

    def assert_invalid(self, result, message):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout)

    def test_component_table_and_unrelated_detail_table(self):
        details = (
            '<table class="wrapped"><tbody><tr><th>Criterion</th>'
            "<th>References</th></tr><tr><td>AK1.0</td><td>1a</td></tr>"
            "</tbody></table>"
        )
        result = self.validate(details=details)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 numbered change rows", result.stdout)

    def test_english_flag_values(self):
        for flag in ("Yes", "No", "TBD"):
            with self.subTest(flag=flag):
                result = self.validate(row=ROW.replace("<td>No</td>", f"<td>{flag}</td>"))
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_legacy_two_column_format_is_rejected(self):
        header = "<tr><th>#</th><th>Description</th></tr>"
        row = "<tr><td><strong>1</strong></td><td>Change scope.</td></tr>"
        self.assert_invalid(self.validate(row=row, header=header), "change table headers")

    def test_wrong_cell_count_is_rejected(self):
        row = ROW.replace("<td>No</td>", "")
        self.assert_invalid(self.validate(row=row), "expected 4 cells")

    def test_empty_component_is_rejected(self):
        row = ROW.replace("<code>example-scs</code>", "")
        self.assert_invalid(self.validate(row=row), "empty Component cell")

    def test_non_english_flag_value_is_rejected(self):
        row = ROW.replace("<td>No</td>", "<td>Nein</td>")
        self.assert_invalid(self.validate(row=row), "FF? must be Yes, No or TBD")

    def test_duplicate_identifier_is_rejected(self):
        self.assert_invalid(self.validate(row=ROW + ROW), "duplicate change identifier")

    def test_number_requires_bold_markup(self):
        row = ROW.replace("<strong>1a</strong>", "1a")
        self.assert_invalid(self.validate(row=row), "wrap the number in <strong>")

    def test_invalid_identifier_is_rejected(self):
        row = ROW.replace("<strong>1a</strong>", "<strong>A</strong>")
        self.assert_invalid(self.validate(row=row), "invalid change identifier")

    def test_empty_description_is_rejected(self):
        row = (
            "<tr><td><strong>1a</strong></td><td>example-scs</td>"
            "<td>No</td><td></td></tr>"
        )
        self.assert_invalid(self.validate(row=row), "empty Description cell")


if __name__ == "__main__":
    unittest.main()
