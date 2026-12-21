"""Mirror of UmbraStudio's course-store structural contract.

Studio installs a course only if the entry is in its approved catalog, then
builds `<flake>#umbra-course`, reads manifest.json (<=2 MiB), and runs
umbra-core's validate_manifest/summarize; registration additionally requires
bin/microvm-run and a GC-root-safe id, and grading canonicalizes each grader
path inside the bundle and compares trimmed, case-insensitively. These tests
pin the parts of that contract this repository controls. (The Rust validator
itself is exercised against the built bundle in VALIDATION.md's record.)
"""

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))


def valid_id(value):
    return bool(value) and len(value) <= 64 and all(
        c.isascii() and (c.isalnum() or c in "-_") for c in value)


class StoreContractTests(unittest.TestCase):
    def test_manifest_within_store_bounds(self):
        self.assertLess((ROOT / "manifest.json").stat().st_size, 2 * 1024 * 1024)
        self.assertEqual(MANIFEST["schema"], 1)
        self.assertTrue(valid_id(MANIFEST["id"]))
        # GC-root and registry id discipline: lowercase/digit/hyphen only.
        self.assertRegex(MANIFEST["id"], r"^[a-z0-9-]+$")
        self.assertTrue(MANIFEST["version"].strip())
        self.assertLessEqual(len(MANIFEST["version"]), 64)
        self.assertTrue(MANIFEST["title"].strip())
        self.assertLessEqual(len(MANIFEST["title"]), 200)
        self.assertLessEqual(len(MANIFEST.get("description", "")), 4 * 1024)
        self.assertEqual(MANIFEST["requires"], [])
        self.assertTrue(1 <= len(MANIFEST["lessons"]) <= 256)

    def test_lessons_and_tasks_satisfy_validator(self):
        lesson_ids = set()
        for lesson in MANIFEST["lessons"]:
            self.assertTrue(valid_id(lesson["id"]))
            self.assertNotIn(lesson["id"], lesson_ids)
            lesson_ids.add(lesson["id"])
            self.assertTrue(lesson["title"].strip())
            self.assertLessEqual(len(lesson.get("overview", "")), 4 * 1024)
            self.assertLessEqual(len(lesson.get("objectives", [])), 12)
            for objective in lesson.get("objectives", []):
                self.assertTrue(objective.strip() and len(objective) <= 16 * 1024)
            vm = lesson["vm"]
            self.assertEqual(vm["base"], "debian-lab")  # Studio allowlist
            self.assertTrue(0 < vm["mem_mb"] <= 2048)   # MAX_MEM_MB clamp bound
            self.assertTrue(0 < vm["vcpus"] <= 4)       # MAX_VCPUS clamp bound
            self.assertEqual(vm["targets"], [])
            self.assertEqual(vm["network"], "none")
            self.assertTrue(1 <= len(lesson["tasks"]) <= 1024)
            task_ids = set()
            for task in lesson["tasks"]:
                self.assertTrue(valid_id(task["id"]))
                self.assertNotIn(task["id"], task_ids)
                task_ids.add(task["id"])
                self.assertTrue(task["prompt"].strip() and len(task["prompt"]) <= 16 * 1024)
                self.assertLessEqual(len(task.get("concept", "")), 16 * 1024)
                self.assertLessEqual(len(task.get("steps", [])), 12)
                self.assertLessEqual(len(task.get("commands", [])), 12)
                self.assertTrue(all(s.strip() for s in task.get("steps", [])))
                self.assertTrue(all(c.strip() for c in task.get("commands", [])))
                self.assertTrue(task["rubric"].strip() and len(task["rubric"]) <= 16 * 1024)
                self.assertTrue(1 <= task["attempts"] <= 100)
                grader = task["grader"]
                # Studio grader-path discipline: safe relative path, no
                # traversal/backslash/colon/absolute, all Normal components.
                self.assertRegex(grader, r"^graders/[A-Za-z0-9._-]+$")
                self.assertNotIn("..", Path(grader).parts)
                self.assertTrue((ROOT / grader).is_file(), grader)
                self.assertTrue((ROOT / grader).read_text().strip(), grader)


if __name__ == "__main__":
    unittest.main()
