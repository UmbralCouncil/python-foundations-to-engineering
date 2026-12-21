"""Behavioral checks for M02's offline code feedback and evidence contract."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("m02_check", ROOT / "tools/m02_check.py")
m02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m02)


def measurements_source(count=4, weight="1.25", label="shelf", flag="False"):
    return (
        f"count = {count}\n"
        f"weight = {weight}\n"
        f"label = {label!r}\n"
        f"flag = {flag}\n"
        "note = None\n"
        'print(f"count: {count} ({type(count).__name__})")\n'
        'print(f"weight: {weight} ({type(weight).__name__})")\n'
        'print(f"label: {label} ({type(label).__name__})")\n'
        'print(f"flag: {flag} ({type(flag).__name__})")\n'
        'print(f"note: {note} ({type(note).__name__})")\n'
    )


def converter_source(cm):
    return (
        f"centimetres = {cm}\n"
        "metres = round(centimetres / 100, 2)\n"
        'print(f"{centimetres} cm")\n'
        'print(f"{metres} m")\n'
    )


def card_source(full="Sam Ortiz", minutes_text="30"):
    return (
        f"raw_name = {full!r}\n"
        f"raw_minutes = {minutes_text!r}\n"
        "name = raw_name[0:3]\n"
        "minutes = int(raw_minutes)\n"
        'print(f"Card: {name}")\n'
        'print(f"{minutes} minutes")\n'
        'print(f"HELLO, {name.upper()}")\n'
    )


class M02AssessmentTests(unittest.TestCase):
    def portfolio(self, directory: Path, *, cm=300, cm_revised=145, repaired=None):
        (directory / "measurements.py").write_text(measurements_source(), encoding="utf-8")
        (directory / "converter.py").write_text(converter_source(cm), encoding="utf-8")
        (directory / "converter-revised.py").write_text(converter_source(cm_revised), encoding="utf-8")
        (directory / "card.py").write_text(card_source(), encoding="utf-8")
        (directory / "broken.py").write_text(
            repaired if repaired is not None else converter_source(250).replace(
                "round(centimetres / 100, 2)", "centimetres / 100"),
            encoding="utf-8")

    def results(self, directory):
        return dict((name, passed) for name, passed, _ in m02.check_code(directory))

    def test_independent_variants_pass(self):
        for cm, revised in [(250, 180), (300, 145)]:
            with tempfile.TemporaryDirectory() as temp:
                self.portfolio(Path(temp), cm=cm, cm_revised=revised)
                results = m02.check_code(Path(temp))
                self.assertTrue(all(passed for _, passed, _ in results), results)

    def test_floor_division_defect_does_not_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory, repaired='print("250 cm")\nprint("2 m")\n')
            self.assertFalse(self.results(directory)[
                "repaired broken.py reports 250 cm as 2.5 m (true division)"])
            # and the shipped exercise really is defective that way
            self.assertIn("//", (ROOT / "exercises/m02_broken.py").read_text())

    def test_unchanged_revised_input_does_not_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory, cm=250, cm_revised=250)
            self.assertFalse(self.results(directory)[
                "converter-revised.py runs with a changed input"])

    def test_wrong_types_and_card_transform_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "measurements.py").write_text(
                measurements_source().replace("flag = False", 'flag = "False"'), encoding="utf-8")
            (directory / "card.py").write_text(card_source().replace(
                "name.upper()", "name"), encoding="utf-8")
            results = self.results(directory)
            self.assertFalse(results[
                "measurements.py prints int, float, str, bool, NoneType in order"])
            self.assertFalse(results[
                "card.py prints Card, minutes, and uppercased greeting lines"])

    def test_nonterminating_script_is_bounded(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "converter.py").write_text("while True:\n    pass\n", encoding="utf-8")
            self.assertFalse(self.results(directory)["converter.py runs"])

    def test_symlinked_submission_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.portfolio(directory)
            (directory / "card.py").unlink()
            (directory / "card.py").symlink_to(directory / "converter.py")
            self.assertFalse(self.results(directory)["card.py runs"])

    def test_review_contract_names_all_objectives(self):
        assessment = (ROOT / "assessment-m02.md").read_text(encoding="utf-8")
        review = (ROOT / "review/m02-review-template.md").read_text(encoding="utf-8")
        for lesson in ("py-m02-l01", "py-m02-l02", "py-m02-l03"):
            for objective in ("o1", "o2"):
                key = f"{lesson}-{objective}"
                self.assertIn(key, assessment)
                self.assertIn(key, review)
        for name in ("measurements.py", "converter.py", "converter-revised.py",
                     "card.py", "broken.py", "prediction.md", "diagnosis.md",
                     "explanations.md"):
            self.assertIn(name, assessment)

    def test_shipped_reference_solution_passes_behavior_checks(self):
        reference = ROOT / "solutions/m02_reference"
        results = m02.check_code(reference)
        self.assertTrue(all(passed for _, passed, _ in results), results)
        for name in ("prediction.md", "diagnosis.md", "explanations.md"):
            self.assertGreater((reference / name).stat().st_size, 150)

    def test_manifest_objectives_match_authoritative_wording(self):
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        expected = {
            "py-m02-l01": [
                "Predict the value and type after rebinding.",
                "Choose an appropriate basic type for a stated value.",
            ],
            "py-m02-l02": [
                "Evaluate expressions with documented order of operations.",
                "Explain an observed floating-point discrepancy.",
            ],
            "py-m02-l03": [
                "Transform and format strings without changing the original.",
                "Convert valid textual input and identify invalid conversion behavior.",
            ],
        }
        actual = {lesson["id"]: lesson["objectives"] for lesson in manifest["lessons"]
                  if lesson["id"].startswith("py-m02")}
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
