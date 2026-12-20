"""Offline unit tests."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from contextlib import redirect_stdout
from io import StringIO
import json
import tempfile
import unittest

import copy_lint


class CopyLintTests(unittest.TestCase):
    def test_slop_heavy_copy_and_weak_connector(self):
        result = copy_lint.lint(
            "In today’s fast-paced world, delve into this tapestry.\n\n"
            "Di era digital ini, tak bisa dipungkiri ini solusi komprehensif. Dan kemudian pergi."
        )
        self.assertFalse(result["passed"])
        self.assertIn("in today's fast-paced world", result["cliches"])
        self.assertIn("solusi komprehensif", result["cliches"])
        self.assertEqual(result["weak_connectors"], {"dan kemudian": 1})

    def test_punchy_english_and_indonesian_pass(self):
        for copy, connector in (
            ("The door stuck.\n\nI pushed twice, but it held. It opened once I lifted the latch.", "but"),
            ("Rodanya macet.\n\nAku dorong, tapi tetap seret. Makanya aku cek bantalannya.", "tapi"),
        ):
            with self.subTest(connector=connector):
                result = copy_lint.lint(copy)
                self.assertTrue(result["passed"])
                self.assertIn(connector, result["causal_connectors"])
                self.assertGreater(result["sentence_word_variance"], 0)
                self.assertEqual(result["hook_word_count"], len(copy.splitlines()[0].split()))

    def test_file_input_and_strict_text_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            path.write_text("Try the smaller spring first.", encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(copy_lint.main([str(path), "--strict", "--json"]), 0)
            self.assertEqual(json.loads(output.getvalue())["hook_word_count"], 5)
        with redirect_stdout(StringIO()):
            self.assertEqual(copy_lint.main(["--text", "And then leave.", "--strict"]), 1)
