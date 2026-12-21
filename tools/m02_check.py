"""Formative checks for M02's saved Python artifacts.

The learner runs this inside the isolated course guest. It verifies observable
script behavior (rebinding/type output, a cm->m conversion relationship, a card
format built by slicing/conversion/uppercasing, and repair of the supplied
logic defect), not pseudocode quality, reasoning, authorship, or module
mastery. No AI, network service, or host access is required.
"""

from __future__ import annotations

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

try:  # The integrated course guest is Linux; portable external study can omit this.
    import resource
except ImportError:  # pragma: no cover
    resource = None


MAX_SOURCE_BYTES = 16_384
MAX_OUTPUT_BYTES = 16_384
TIMEOUT_SECONDS = 3

MEASUREMENT_TYPES = ["int", "float", "str", "bool", "NoneType"]
MEASUREMENT_LINE = re.compile(r"^.+:\s*(.+?)\s*\((\w+)\)$")
CONVERTER_FIRST = re.compile(r"^(\d+) cm$")
CONVERTER_SECOND = re.compile(r"^(-?\d+(?:\.\d+)?) m$")
CARD_FIRST = re.compile(r"^Card:\s*(.+)$")
CARD_SECOND = re.compile(r"^(\d+) minutes$")
CARD_THIRD = re.compile(r"^HELLO,\s*(.+)$")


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
        with tempfile.TemporaryDirectory(prefix="umbra-m02-") as directory:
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


def _measurements_ok(lines: list[str]) -> bool:
    if len(lines) != len(MEASUREMENT_TYPES):
        return False
    seen = []
    for line in lines:
        match = MEASUREMENT_LINE.match(line)
        if not match:
            return False
        value, type_name = match.groups()
        seen.append(type_name)
        if type_name == "NoneType" and value != "None":
            return False
        if type_name == "bool" and value not in ("True", "False"):
            return False
        if type_name == "int" and not re.fullmatch(r"-?\d+", value):
            return False
        if type_name == "float":
            try:
                float(value)
            except ValueError:
                return False
            if re.fullmatch(r"-?\d+", value):
                return False  # must look like a float value, not an int literal
        if type_name == "str" and value == "":
            return False
    return seen == MEASUREMENT_TYPES


def _converter_values(lines: list[str]) -> tuple[int, float] | None:
    """Return (centimetres, metres) for a two-line converter output, else None."""
    if len(lines) != 2:
        return None
    first = CONVERTER_FIRST.match(lines[0])
    second = CONVERTER_SECOND.match(lines[1])
    if not first or not second:
        return None
    centimetres = int(first.group(1))
    if centimetres <= 0:
        return None
    return centimetres, float(second.group(1))


def _converter_ok(lines: list[str]) -> bool:
    values = _converter_values(lines)
    if values is None:
        return False
    centimetres, metres = values
    return abs(metres - round(centimetres / 100, 2)) < 1e-9


def _card_ok(lines: list[str]) -> bool:
    if len(lines) != 3:
        return False
    first = CARD_FIRST.match(lines[0])
    second = CARD_SECOND.match(lines[1])
    third = CARD_THIRD.match(lines[2])
    if not first or not second or not third:
        return False
    name = first.group(1)
    greeting = third.group(1)
    return bool(name.strip()) and int(second.group(1)) > 0 and greeting == name.upper()


def check_code(directory: Path) -> list[tuple[str, bool, str]]:
    """Return public behavioral checks; never claim independent mastery."""
    directory = directory.expanduser().resolve()
    m_ok, m_msg, m_lines = _run_script(directory / "measurements.py")
    c_ok, c_msg, c_lines = _run_script(directory / "converter.py")
    r_ok, r_msg, r_lines = _run_script(directory / "converter-revised.py")
    card_ok, card_msg, card_lines = _run_script(directory / "card.py")
    broken_ok, broken_msg, broken_lines = _run_script(directory / "broken.py")

    converter_values = _converter_values(c_lines) if c_ok else None
    revised_values = _converter_values(r_lines) if r_ok else None
    broken_values = _converter_values(broken_lines) if broken_ok else None

    checks = [
        ("measurements.py runs", m_ok, m_msg),
        ("measurements.py prints int, float, str, bool, NoneType in order",
         m_ok and _measurements_ok(m_lines),
         "Expected five 'label: value (type)' lines, types int/float/str/bool/NoneType in that order."),
        ("converter.py runs", c_ok, c_msg),
        ("converter.py converts whole cm to metres rounded to 2 places",
         c_ok and _converter_ok(c_lines),
         "Expected '<positive whole cm> cm' then '<cm/100 rounded to 2dp> m'."),
        ("converter-revised.py runs with a changed input",
         r_ok and converter_values is not None and revised_values is not None
         and revised_values[0] != converter_values[0] and _converter_ok(r_lines),
         "Keep the format and cm->m relationship; change the centimetre input."),
        ("card.py runs", card_ok, card_msg),
        ("card.py prints Card, minutes, and uppercased greeting lines",
         card_ok and _card_ok(card_lines),
         "Expected 'Card: <name>', '<positive minutes> minutes', 'HELLO, <NAME>'."),
        ("repaired broken.py runs", broken_ok, broken_msg),
        ("repaired broken.py reports 250 cm as 2.5 m (true division)",
         broken_ok and broken_values == (250, 2.5),
         "Expected the repaired exercise to print 250 cm and 2.5 m."),
    ]
    return checks


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 /opt/course/tools/m02_check.py ~/work/m02-assessment")
        return 2
    checks = check_code(Path(sys.argv[1]))
    for name, passed, feedback in checks:
        print(f"{'PASS' if passed else 'CHECK'}  {name}")
        if not passed:
            print(f"       {feedback}")
    print("\nThis checks saved code only. The predictions, diagnosis, and explanations still need rubric review.")
    return 0 if all(passed for _, passed, _ in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
