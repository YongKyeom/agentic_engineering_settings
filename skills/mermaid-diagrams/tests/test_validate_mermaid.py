"""Targeted regression tests without a Mermaid CLI or network dependency."""

import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_mermaid as validator


class ExtractTests(unittest.TestCase):
    def test_multiple_fences_and_lines(self):
        source = "# Title\n```mermaid\nflowchart LR\n```\n\n~~~mermaid\nsequenceDiagram\n~~~\n"
        self.assertEqual(validator.extract_diagrams(source), [
            validator.Diagram(2, "flowchart LR", True), validator.Diagram(6, "sequenceDiagram", True),
        ])

    def test_examples_inside_other_fences_are_ignored(self):
        source = "````markdown\n```mermaid\nexample\n```\n````\n```mermaid\nactual\n```"
        self.assertEqual(validator.extract_diagrams(source), [validator.Diagram(6, "actual", True)])

    def test_closing_fence_must_match_marker_length_and_trailing_text(self):
        source = "~~~~mermaid\n```\n~~~\n~~~~ comment\n~~~~~\n"
        self.assertEqual(validator.extract_diagrams(source), [validator.Diagram(1, "```\n~~~\n~~~~ comment", True)])

    def test_unclosed_mermaid(self):
        self.assertEqual(validator.extract_diagrams("```mermaid\nflowchart LR"), [
            validator.Diagram(1, "flowchart LR", False),
        ])

    def test_indent_and_case(self):
        self.assertEqual(validator.extract_diagrams("   ```Mermaid\nA-->B\n   ```"), [
            validator.Diagram(1, "A-->B", True),
        ])

    def test_indented_content_removes_only_opening_indent(self):
        source = "  ```mermaid\n  ---\n    title: Demo\n ---\n  ```"
        self.assertEqual(validator.extract_diagrams(source), [
            validator.Diagram(1, "---\n  title: Demo\n---", True),
        ])

    def test_non_mermaid_language_and_unclosed_example(self):
        self.assertEqual(validator.extract_diagrams("```mermaid-example\nfoo\n```\n````text\n```mermaid\n"), [])


class RenderTests(unittest.TestCase):
    @patch.object(validator.subprocess, "run")
    def test_success_uses_local_cli_and_removes_temporary_files(self, run):
        paths = []

        def fake_render(command, **kwargs):
            self.assertEqual(command[0], "/local/mmdc")
            self.assertEqual(kwargs["timeout"], 7)
            source, output = Path(command[2]), Path(command[4])
            self.assertEqual(source.read_text(), "flowchart LR\n")
            output.write_text("<svg/>")
            paths.extend([source, output])
            return subprocess.CompletedProcess(command, 0, "", "")

        run.side_effect = fake_render
        self.assertEqual(validator.render_diagram("flowchart LR", "/local/mmdc", 7)[0], "PASS")
        self.assertTrue(paths)
        self.assertTrue(all(not path.exists() for path in paths))

    @patch.object(validator.subprocess, "run", return_value=subprocess.CompletedProcess([], 1, "", "parse error"))
    def test_renderer_failure(self, run):
        self.assertEqual(validator.render_diagram("bad", "mmdc", 5), ("FAIL", "parse error"))

    @patch.object(validator.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", ""))
    def test_success_without_output_is_failure(self, run):
        self.assertEqual(validator.render_diagram("bad", "mmdc", 5)[0], "FAIL")

    @patch.object(validator.subprocess, "run", side_effect=subprocess.TimeoutExpired("mmdc", 1))
    def test_timeout(self, run):
        self.assertIn("timed out", validator.render_diagram("bad", "mmdc", 1)[1])

    @patch.object(validator.subprocess, "run", side_effect=FileNotFoundError("mmdc"))
    def test_launch_unavailable(self, run):
        self.assertEqual(validator.render_diagram("flowchart LR", "mmdc", 5)[0], "SKIP")


class CliTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.doc = self.root / "architecture.md"
        self.doc.write_text("# Title\n```mermaid\nflowchart LR\n```\n", encoding="utf-8")

    def invoke(self, *paths):
        output = io.StringIO()
        with redirect_stdout(output):
            status = validator.main(list(paths))
        return status, output.getvalue()

    @patch.object(validator.shutil, "which", return_value=None)
    def test_missing_renderer_is_not_pass(self, which):
        status, output = self.invoke(str(self.doc))
        self.assertEqual(status, 2)
        self.assertIn("SKIP", output)
        self.assertIn(":2:", output)

    @patch.object(validator.shutil, "which", return_value="mmdc")
    @patch.object(validator, "render_diagram", return_value=("PASS", "local render succeeded"))
    def test_directory_deduplication_and_non_markdown(self, render, which):
        nested = self.root / "sub"
        nested.mkdir()
        (nested / "second.MD").write_text(self.doc.read_text())
        (nested / "ignore.txt").write_text(self.doc.read_text())
        status, output = self.invoke(str(self.root), str(self.doc))
        self.assertEqual(status, 0)
        self.assertEqual(render.call_count, 2)
        self.assertIn("2 rendered", output)

    @patch.object(validator.shutil, "which", return_value=None)
    def test_unclosed_and_empty_fail_even_without_cli(self, which):
        self.doc.write_text("```mermaid\n```\n~~~mermaid\nflowchart LR")
        status, output = self.invoke(str(self.doc))
        self.assertEqual(status, 1)
        self.assertIn("empty Mermaid block", output)
        self.assertIn("unclosed Mermaid fence", output)

    def test_bad_input(self):
        self.assertEqual(self.invoke(str(self.root / "missing.md"))[0], 1)

    def test_no_diagrams_is_explicit(self):
        self.doc.write_text("# Overview\nNo diagrams.")
        status, output = self.invoke(str(self.doc))
        self.assertEqual(status, 0)
        self.assertIn("nothing rendered", output)

    def test_bad_utf8(self):
        self.doc.write_bytes(b"\xff\xfe")
        self.assertEqual(self.invoke(str(self.doc))[0], 1)


if __name__ == "__main__":
    unittest.main()
