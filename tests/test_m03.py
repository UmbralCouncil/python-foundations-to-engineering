"""Behavioral checks for M03's offline code feedback and evidence contract."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("m03_check", ROOT / "tools/m03_check.py")
m03 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m03)


def classifier_source(name, age):
    return (
        f"name = {name!r}\n"
        f"age = {age}\n"
        'if age < 13:\n    category = "child"\n'
        'elif age < 18:\n    category = "teen"\n'
        'else:\n    category = "adult"\n'
        'access = "granted" if (name and age >= 18) else "denied"\n'
        'guest = name or "guest"\n'
        'print(f"name: {name}")\nprint(f"age: {age}")\nprint(f"category: {category}")\n'
        'print(f"access: {access}")\nprint(f"guest: {guest}")\n'
    )


def sum_for_source(n):
    return (
        f"n = {n}\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + i\n"
        'print(f"total: {total}")\nprint(f"count: {n}")\n'
    )


def sum_while_source(n):
    return (
        f"n = {n}\ntotal = 0\ni = 1\nwhile i <= n:\n    total = total + i\n    i = i + 1\n"
        'print(f"total: {total}")\nprint(f"count: {n}")\n'
    )


def analyzer_source(text, needle):
    return (
        f"text = {text!r}\nneedle = {needle!r}\nmatches = 0\n"
        "for ch in text:\n    if ch == needle:\n        matches = matches + 1\n"
        'print(f"text: {text}")\nprint(f"needle: {needle}")\nprint(f"matches: {matches}")\n'
        "print(f\"found: {'yes' if matches > 0 else 'no'}\")\n"
    )


class M03AssessmentTests(unittest.TestCase):
    def portfolio(self, directory: Path, *, repaired=None):
        (directory / "classifier.py").write_text(classifier_source("Jo", 30), encoding="utf-8")
        (directory / "classifier-revised.py").write_text(classifier_source("", 9), encoding="utf-8")
        (directory / "count_total.py").write_text(sum_for_source(7), encoding="utf-8")
        (directory / "count_total-revised.py").write_text(sum_while_source(0), encoding="utf-8")
        (directory / "analyzer.py").write_text(analyzer_source("banana", "a"), encoding="utf-8")
        (directory / "analyzer-revised.py").write_text(analyzer_source("sunday", "s"), encoding="utf-8")
        default_repaired = (
            "total = 0\nfor i in range(1, 11):\n    total = total + i\n"
            'print(f"total: {total}")\n')
        (directory / "broken.py").write_text(
            repaired if repaired is not None else default_repaired, encoding="utf-8")

    def results(self, directory):
        return dict((name, passed) for name, passed, _ in m03.check_code(directory))

    def test_independent_variants_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            self.portfolio(Path(temp))
            results = m03.check_code(Path(temp))
            self.assertTrue(all(passed for _, passed, _ in results), results)

    def test_boundary_category_error_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            # age 18 misclassified as teen (<= instead of <)
            (directory / "classifier-revised.py").write_text(
                classifier_source("Sam", 18).replace("age < 18", "age <= 18"), encoding="utf-8")
            self.assertFalse(self.results(directory)[
                "classifier-revised.py runs in a different category"])

    def test_same_category_revision_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "classifier-revised.py").write_text(
                classifier_source("Ada", 44), encoding="utf-8")  # adult, same as original 30
            self.assertFalse(self.results(directory)[
                "classifier-revised.py runs in a different category"])

    def test_off_by_one_sum_and_unrepaired_broken_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory, repaired=(ROOT / "exercises/m03_broken.py").read_text())
            (directory / "count_total.py").write_text(
                sum_for_source(7).replace("range(1, n + 1)", "range(1, n)"), encoding="utf-8")
            results = self.results(directory)
            self.assertFalse(results["count_total.py total equals the sum 1..count with count >= 3"])
            self.assertFalse(results["repaired broken.py reports the sum 1..10 as total: 55"])

    def test_skipped_first_character_analyzer_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "analyzer-revised.py").write_text(
                analyzer_source("sunday", "s").replace("for ch in text:", "for ch in text[1:]:"),
                encoding="utf-8")
            self.assertFalse(self.results(directory)[
                "analyzer-revised.py changes the test and stays consistent"])

    def test_nonterminating_while_is_bounded(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "count_total-revised.py").write_text(
                "total = 0\ni = 1\nwhile i <= 3:\n    total = total + i\n", encoding="utf-8")
            self.assertFalse(self.results(directory)["count_total-revised.py runs with a different count"])

    def test_review_contract_names_all_objectives(self):
        assessment = (ROOT / "assessment-m03.md").read_text(encoding="utf-8")
        review = (ROOT / "review/m03-review-template.md").read_text(encoding="utf-8")
        for lesson in ("py-m03-l01", "py-m03-l02", "py-m03-l03"):
            for objective in ("o1", "o2"):
                key = f"{lesson}-{objective}"
                self.assertIn(key, assessment)
                self.assertIn(key, review)
        for name in ("classifier.py", "classifier-revised.py", "count_total.py",
                     "count_total-revised.py", "analyzer.py", "analyzer-revised.py",
                     "broken.py", "prediction.md", "diagnosis.md", "explanations.md"):
            self.assertIn(name, assessment)

    def test_shipped_reference_solution_passes_behavior_checks(self):
        reference = ROOT / "solutions/m03_reference"
        results = m03.check_code(reference)
        self.assertTrue(all(passed for _, passed, _ in results), results)
        for name in ("prediction.md", "diagnosis.md", "explanations.md"):
            self.assertGreater((reference / name).stat().st_size, 150)

    def test_manifest_objectives_match_authoritative_wording(self):
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        expected = {
            "py-m03-l01": [
                "Translate decision rules into exclusive branches.",
                "Explain short-circuit evaluation and returned operands.",
            ],
            "py-m03-l02": [
                "Select a for or while loop with a reason.",
                "Trace loop state and repair termination errors.",
            ],
            "py-m03-l03": [
                "Develop a simple search or counting algorithm.",
                "Use a reproducible failing case to justify a correction.",
            ],
        }
        actual = {lesson["id"]: lesson["objectives"] for lesson in manifest["lessons"]
                  if lesson["id"].startswith("py-m03")}
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
