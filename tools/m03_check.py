"""Formative checks for M03's saved Python artifacts.

Verifies observable behavior only: classifier category/access/guest lines are
internally consistent with the stated rules (and the revised script crosses a
category boundary), summation totals match their counts (for-loop script and
while-loop revision), analyzer match counts recompute from the printed
text/needle (including an absent-needle boundary), and the supplied off-by-one
exercise is repaired. It cannot verify loop choice justification, traces, or
authorship; those need human review. No AI or network is required.
"""

from __future__ import annotations

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

try:
    import resource
except ImportError:  # pragma: no cover
    resource = None


MAX_SOURCE_BYTES = 16_384
MAX_OUTPUT_BYTES = 16_384
TIMEOUT_SECONDS = 3

CLASSIFIER_LINE = re.compile(r"^name:\s*(.*)$")
AGE_LINE = re.compile(r"^age:\s*(-?\d+)$")
CATEGORY_LINE = re.compile(r"^category:\s*(child|teen|adult)$")
ACCESS_LINE = re.compile(r"^access:\s*(granted|denied)$")
GUEST_LINE = re.compile(r"^guest:\s*(.*)$")
TOTAL_LINE = re.compile(r"^total:\s*(-?\d+)$")
COUNT_LINE = re.compile(r"^count:\s*(-?\d+)$")
TEXT_LINE = re.compile(r"^text:\s*(.*)$")
NEEDLE_LINE = re.compile(r"^needle:\s*(.{1})$")
MATCHES_LINE = re.compile(r"^matches:\s*(-?\d+)$")
FOUND_LINE = re.compile(r"^found:\s*(yes|no)$")


def _limit_child() -> None:
    if resource is None:
        return
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
    resource.setrlimit(resource.RLIMIT_FSIZE, (MAX_OUTPUT_BYTES, MAX_OUTPUT_BYTES))


def _run_script(path: Path) -> tuple[bool, str, list[str]]:
    if path.is_symlink() or not path.is_file():
        return False, "Save a regular .py file in the assessment directory.", []
    try:
        if path.stat().st_size > MAX_SOURCE_BYTES:
            return False, "Keep the source file under 16 KiB for this beginner task.", []
        with tempfile.TemporaryDirectory(prefix="umbra-m03-") as directory:
            stdout_path = Path(directory) / "stdout.txt"
            stderr_path = Path(directory) / "stderr.txt"
            with stdout_path.open("wb") as stdout, stderr_path.open("wb") as stderr:
                result = subprocess.run(
                    [sys.executable, "-I", str(path.resolve())],
                    cwd=directory,
                    stdin=subprocess.DEVNULL,
                    stdout=stdout,
                    stderr=stderr,
                    timeout=TIMEOUT_SECONDS,
                    check=False,
                    env={"PATH": os.defpath, "PYTHONIOENCODING": "utf-8"},
                    preexec_fn=_limit_child if resource is not None else None,
                )
            if stdout_path.stat().st_size >= MAX_OUTPUT_BYTES or stderr_path.stat().st_size >= MAX_OUTPUT_BYTES:
                return False, "Output exceeded the 16 KiB exercise limit.", []
            if result.returncode != 0:
                error = stderr_path.read_text(encoding="utf-8", errors="replace")
                return False, f"Script exited with status {result.returncode}: {error[-700:].strip()}", []
            output = stdout_path.read_text(encoding="utf-8")
    except subprocess.TimeoutExpired:
        return False, "Script did not finish within three seconds.", []
    except (OSError, UnicodeError, ValueError) as error:
        return False, f"Could not inspect or run the script: {error}", []
    lines = output.splitlines()
    if output != "\n".join(lines) + "\n":
        return False, "Print complete lines and finish each with a newline.", []
    return True, "Script ran successfully.", lines


def _classifier_consistent(lines: list[str]) -> str | None:
    """Return the category if the five classifier lines obey the stated rules."""
    if len(lines) != 5:
        return None
    name_m, age_m, cat_m, acc_m, guest_m = (
        CLASSIFIER_LINE.match(lines[0]), AGE_LINE.match(lines[1]),
        CATEGORY_LINE.match(lines[2]), ACCESS_LINE.match(lines[3]),
        GUEST_LINE.match(lines[4]))
    if not all((name_m, age_m, cat_m, acc_m, guest_m)):
        return None
    name = name_m.group(1)
    age = int(age_m.group(1))
    category = cat_m.group(1)
    expected_category = "child" if age < 13 else "teen" if age < 18 else "adult"
    expected_access = "granted" if (name and age >= 18) else "denied"
    expected_guest = name or "guest"
    if category != expected_category:
        return None
    if acc_m.group(1) != expected_access:
        return None
    if guest_m.group(1) != expected_guest:
        return None
    return category


def _sum_values(lines: list[str]) -> tuple[int, int] | None:
    if len(lines) != 2:
        return None
    total_m, count_m = TOTAL_LINE.match(lines[0]), COUNT_LINE.match(lines[1])
    if not total_m or not count_m:
        return None
    total, count = int(total_m.group(1)), int(count_m.group(1))
    if count < 0 or total != count * (count + 1) // 2:
        return None
    return total, count


def _analyzer_values(lines: list[str]) -> tuple[str, str, int] | None:
    if len(lines) != 4:
        return None
    text_m, needle_m, matches_m, found_m = (
        TEXT_LINE.match(lines[0]), NEEDLE_LINE.match(lines[1]),
        MATCHES_LINE.match(lines[2]), FOUND_LINE.match(lines[3]))
    if not all((text_m, needle_m, matches_m, found_m)):
        return None
    text, needle = text_m.group(1), needle_m.group(1)
    if not text:
        return None
    matches = int(matches_m.group(1))
    if matches != text.count(needle):
        return None
    if found_m.group(1) != ("yes" if matches > 0 else "no"):
        return None
    return text, needle, matches


def check_code(directory: Path) -> list[tuple[str, bool, str]]:
    """Return public behavioral checks; never claim independent mastery."""
    directory = directory.expanduser().resolve()
    cl_ok, cl_msg, cl_lines = _run_script(directory / "classifier.py")
    cr_ok, cr_msg, cr_lines = _run_script(directory / "classifier-revised.py")
    ct_ok, ct_msg, ct_lines = _run_script(directory / "count_total.py")
    ctr_ok, ctr_msg, ctr_lines = _run_script(directory / "count_total-revised.py")
    an_ok, an_msg, an_lines = _run_script(directory / "analyzer.py")
    anr_ok, anr_msg, anr_lines = _run_script(directory / "analyzer-revised.py")
    br_ok, br_msg, br_lines = _run_script(directory / "broken.py")

    cl_category = _classifier_consistent(cl_lines) if cl_ok else None
    cr_category = _classifier_consistent(cr_lines) if cr_ok else None
    ct_values = _sum_values(ct_lines) if ct_ok else None
    ctr_values = _sum_values(ctr_lines) if ctr_ok else None
    an_values = _analyzer_values(an_lines) if an_ok else None
    anr_values = _analyzer_values(anr_lines) if anr_ok else None

    checks = [
        ("classifier.py runs", cl_ok, cl_msg),
        ("classifier.py lines obey the exclusive category/access/guest rules",
         cl_category is not None,
         "Expected name/age/category/access/guest lines; <13 child, 13-17 teen, 18+ adult; "
         "granted only with a non-empty name and age>=18; guest is name or 'guest'."),
        ("classifier-revised.py runs in a different category",
         cr_ok and cr_category is not None and cl_category is not None
         and cr_category != cl_category,
         "Keep the format/rules; choose an age across a category boundary."),
        ("count_total.py runs", ct_ok, ct_msg),
        ("count_total.py total equals the sum 1..count with count >= 3",
         ct_ok and ct_values is not None and ct_values[1] >= 3,
         "Expected 'total: <sum 1..n>' then 'count: <n>' with n >= 3."),
        ("count_total-revised.py runs with a different count",
         ctr_ok and ctr_values is not None and ct_values is not None
         and ctr_values[1] != ct_values[1],
         "Keep the format and sum relationship; change n (a boundary n is welcome)."),
        ("analyzer.py runs", an_ok, an_msg),
        ("analyzer.py matches recompute from its printed text and needle",
         an_ok and an_values is not None,
         "Expected text/needle/matches/found lines; matches must equal the case-sensitive count."),
        ("analyzer-revised.py changes the test and stays consistent",
         anr_ok and anr_values is not None and an_values is not None
         and anr_values[:2] != an_values[:2],
         "Change text and/or needle (an absent needle is a strong boundary case)."),
        ("repaired broken.py runs", br_ok, br_msg),
        ("repaired broken.py reports the sum 1..10 as total: 55",
         br_ok and br_lines == ["total: 55"],
         "Expected the repaired exercise to print exactly 'total: 55'."),
    ]
    return checks


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 /opt/course/tools/m03_check.py ~/work/m03-assessment")
        return 2
    checks = check_code(Path(sys.argv[1]))
    for name, passed, feedback in checks:
        print(f"{'PASS' if passed else 'CHECK'}  {name}")
        if not passed:
            print(f"       {feedback}")
    print("\nThis checks saved code only. Loop-choice reasons, traces, decision tables, and diagnoses still need rubric review.")
    return 0 if all(passed for _, passed, _ in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
