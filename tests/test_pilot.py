import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("practice", ROOT / "tools/practice_check.py")
practice = importlib.util.module_from_spec(spec)
spec.loader.exec_module(practice)


class PilotTests(unittest.TestCase):
    def check_source(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "greeting.py"
            path.write_text(text, encoding="utf-8")
            return practice.check(path)

    def test_equivalent_greetings(self):
        for text in ('print("Hello, Umbra!")\n', "print ( 'Hello, Umbra!' )\n"):
            self.assertEqual(self.check_source(text), (True, "practice-verified"))

    def test_plausible_wrong_programs_fail(self):
        for text in ('print("Hello")', 'print("Hello, Umbra!")\nprint("extra")', '',
                     'print("Hello, Umbra!"', 'import os\nprint("Hello, Umbra!")',
                     'while True: pass', 'print(open("secret").read())'):
            self.assertFalse(self.check_source(text)[0], text)

    def test_intentionally_broken_exercise(self):
        with self.assertRaises(SyntaxError):
            compile((ROOT / "exercises/broken.py").read_text(), "broken.py", "exec")

    def test_course_materials_and_answer_alignment(self):
        manifest = json.loads((ROOT / "manifest.json").read_text())
        self.assertEqual(manifest['requires'], [])
        self.assertEqual([l['id'] for l in manifest['lessons']],
                         ['py-m01-l01', 'py-m01-l02', 'py-m02-l01', 'py-m02-l02', 'py-m02-l03',
                          'py-m03-l01', 'py-m03-l02', 'py-m03-l03'])
        self.assertEqual(sum(len(l['tasks']) for l in manifest['lessons']), 24)
        self.assertLess((ROOT / 'manifest.json').stat().st_size, 2 * 1024 * 1024)
        for lesson in manifest['lessons']:
            self.assertTrue((ROOT / 'lessons' / (lesson['id'] + '.md')).is_file())
            for task in lesson['tasks']:
                key = ROOT / task['grader']
                self.assertTrue(key.read_text().strip())
                self.assertIn('Formative', task['rubric'])
        for name in ('assessment.md', 'solutions/m01.md'):
            self.assertTrue((ROOT / name).is_file())
