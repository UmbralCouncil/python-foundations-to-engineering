"""Behavioral checks for M01's offline code feedback and evidence contract."""

import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("m01_check", ROOT / "tools/m01_check.py")
m01 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m01)


class M01AssessmentTests(unittest.TestCase):
    def portfolio(self, directory: Path, *, first="Ari", second="Leave at the desk",
                  revised="Leave at the counter", repaired='print("Message ready")\n'):
        (directory / "delivery.py").write_text(
            f"print({first!r})\nprint({second!r})\n", encoding="utf-8")
        (directory / "delivery-revised.py").write_text(
            f"print({first!r})\nprint({revised!r})\n", encoding="utf-8")
        (directory / "broken.py").write_text(repaired, encoding="utf-8")

    def test_independent_text_variants_pass(self):
        for first, second, revised in [
            ("Ari", "Leave at the desk", "Leave at the counter"),
            ("Sam", "Ring the bell", "Leave a note"),
        ]:
            with tempfile.TemporaryDirectory() as temp:
                self.portfolio(Path(temp), first=first, second=second, revised=revised)
                results = m01.check_code(Path(temp))
                self.assertEqual(len(results), 5)
                self.assertTrue(all(passed for _, passed, _ in results), results)

    def test_unchanged_second_line_does_not_pass_transfer(self):
        with tempfile.TemporaryDirectory() as temp:
            self.portfolio(Path(temp), revised="Leave at the desk")
            results = m01.check_code(Path(temp))
            self.assertFalse(dict((name, passed) for name, passed, _ in results)[
                "revised script changes only the second printed line"])

    def test_extra_line_and_unrepaired_syntax_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory, repaired='print("Message ready"\n')
            (directory / "delivery.py").write_text(
                'print("Ari")\nprint("Desk")\nprint("extra")\n', encoding="utf-8")
            results = dict((name, passed) for name, passed, _ in m01.check_code(directory))
            self.assertFalse(results["delivery.py prints two distinct nonempty lines"])
            self.assertFalse(results["repaired broken.py runs"])

    def test_nonterminating_script_is_bounded(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "delivery.py").write_text("while True:\n    pass\n", encoding="utf-8")
            results = dict((name, passed) for name, passed, _ in m01.check_code(directory))
            self.assertFalse(results["delivery.py runs"])

    def test_symlinked_submission_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "delivery.py").unlink()
            (directory / "delivery.py").symlink_to(directory / "delivery-revised.py")
            results = dict((name, passed) for name, passed, _ in m01.check_code(directory))
            self.assertFalse(results["delivery.py runs"])

    def test_review_contract_names_all_objectives(self):
        assessment = (ROOT / "assessment.md").read_text(encoding="utf-8")
        review = (ROOT / "review/m01-review-template.md").read_text(encoding="utf-8")
        for lesson in ("py-m01-l01", "py-m01-l02"):
            for objective in ("o1", "o2"):
                key = f"{lesson}-{objective}"
                self.assertIn(key, assessment)
                self.assertIn(key, review)
        for name in ("plan.md", "prediction.md", "diagnosis.md", "environments.md",
                     "delivery.py", "delivery-revised.py", "broken.py"):
            self.assertIn(name, assessment)

    def test_shipped_reference_solution_passes_behavior_checks(self):
        reference = ROOT / "solutions/m01_reference"
        results = m01.check_code(reference)
        self.assertTrue(all(passed for _, passed, _ in results), results)
        for name in ("plan.md", "prediction.md", "diagnosis.md", "environments.md"):
            self.assertGreater((reference / name).stat().st_size, 150)

    def test_manifest_objectives_match_authoritative_wording(self):
        import json
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        expected = {
            "py-m01-l01": [
                "Write unambiguous pseudocode with a termination condition.",
                "Trace a sequence and identify its changing state.",
            ],
            "py-m01-l02": [
                "Run a saved script from the correct directory.",
                "Identify the location and category of a reported syntax error.",
            ],
        }
        self.assertEqual({lesson["id"]: lesson["objectives"] for lesson in manifest["lessons"]
                          if lesson["id"].startswith("py-m01")}, expected)


if __name__ == "__main__":
    unittest.main()
