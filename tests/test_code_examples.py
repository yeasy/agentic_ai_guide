from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import check_project_rules as rules


ROOT = Path(__file__).resolve().parents[1]


def check_python(testcase: unittest.TestCase, root: Path) -> list[str]:
    testcase.assertTrue(
        hasattr(rules, "check_python_fences"),
        "check_project_rules.py must define check_python_fences()",
    )
    return rules.check_python_fences(root)


class PythonFenceTests(unittest.TestCase):
    def test_e2b_chart_round_trip_and_execution_error(self):
        chapter = (ROOT / "04_tools/4.2_tool_use.md").read_text(encoding="utf-8")
        blocks = re.findall(r"^```python\n(.*?)^```$", chapter, re.MULTILINE | re.DOTALL)
        snippet = next(block for block in blocks if "from e2b_code_interpreter import" in block)
        sdk = MagicMock(spec_set=["create"])
        sandbox = sdk.create.return_value.__enter__.return_value
        namespace = {"__name__": "chapter"}
        with patch.dict("sys.modules", {"e2b_code_interpreter": SimpleNamespace(Sandbox=sdk)}):
            exec(snippet, namespace)

        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory) / "values.csv"
            data.write_bytes(b"value\n2\n5\n3\n")
            sandbox.run_code.return_value.error = None
            sandbox.files.read.return_value = bytearray(b"\x89PNG")
            self.assertEqual(namespace["plot_values"](data), b"\x89PNG")
            sandbox.files.write.assert_called_once_with("/tmp/values.csv", data.read_bytes())
            sandbox.files.read.assert_called_once_with("/tmp/chart.png", format="bytes")
            sandbox.run_code.return_value.error = SimpleNamespace(name="ValueError", value="bad CSV")
            with self.assertRaisesRegex(RuntimeError, "ValueError: bad CSV"):
                namespace["plot_values"](data)
            self.assertEqual(sandbox.files.read.call_count, 1)
            self.assertEqual(sdk.create.return_value.__exit__.call_count, 2)

    def write_markdown(self, directory: str, text: str) -> Path:
        path = Path(directory) / "example.md"
        path.write_text(text, encoding="utf-8")
        return path

    def test_valid_python_fence_passes_ast_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            self.write_markdown(directory, "```python\nprint('ok')\n```\n")
            self.assertEqual(check_python(self, Path(directory)), [])

    def test_syntax_error_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            self.write_markdown(directory, "```python\nfrom <framework> import Client\n```\n")
            issues = check_python(self, Path(directory))
            self.assertTrue(any("angle-bracket placeholder" in issue for issue in issues), issues)
            self.assertTrue(any("invalid Python syntax" in issue for issue in issues), issues)

    def test_angle_bracket_configuration_placeholder_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            self.write_markdown(directory, '```python\nmodel = "<MODEL>"\n```\n')
            issues = check_python(self, Path(directory))
            self.assertTrue(any("angle-bracket placeholder" in issue for issue in issues), issues)

    def test_balanced_xml_tags_inside_a_string_are_not_placeholders(self):
        with tempfile.TemporaryDirectory() as directory:
            self.write_markdown(
                directory,
                '```python\nprompt = "<thinking>plan</thinking><answer>ok</answer>"\n```\n',
            )
            self.assertEqual(check_python(self, Path(directory)), [])

    def test_explicit_non_runnable_pseudocode_is_the_only_exception(self):
        with tempfile.TemporaryDirectory() as directory:
            self.write_markdown(
                directory,
                "以下为伪代码，不可直接运行。\n\n"
                "```python non-runnable\nfrom <framework> import Client\n```\n",
            )
            self.assertEqual(check_python(self, Path(directory)), [])

            self.write_markdown(
                directory,
                "```python non-runnable\nfrom <framework> import Client\n```\n",
            )
            issues = check_python(self, Path(directory))
            self.assertTrue(any("must be introduced as pseudocode" in issue for issue in issues), issues)

    def test_every_repository_python_fence_is_parseable_or_explicit_pseudocode(self):
        self.assertEqual(check_python(self, ROOT), [])

    def test_main_checker_enforces_python_fences(self):
        source = (ROOT / "check_project_rules.py").read_text(encoding="utf-8")
        self.assertIn("issues.extend(check_python_fences())", source)


if __name__ == "__main__":
    unittest.main()
