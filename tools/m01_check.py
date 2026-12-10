"""Formative checks for M01's saved Python artifacts.

The learner runs this inside the isolated course guest. It verifies observable
script behavior, not pseudocode quality, reasoning, authorship, or module
mastery. No AI, network service, or host access is required.
"""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile

try:  # The integrated course guest is Linux; portable external study can omit this.
    import resource
except ImportError:  # pragma: no cover - exercised on Windows outside Studio
    resource = None


MAX_SOURCE_BYTES = 16_384
MAX_OUTPUT_BYTES = 16_384
TIMEOUT_SECONDS = 3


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
        with tempfile.TemporaryDirectory(prefix="umbra-m01-") as directory:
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


def check_code(directory: Path) -> list[tuple[str, bool, str]]:
    """Return public behavioral checks; never claim independent mastery."""
    directory = directory.expanduser().resolve()
    first_ok, first_message, first_lines = _run_script(directory / "delivery.py")
    revised_ok, revised_message, revised_lines = _run_script(directory / "delivery-revised.py")
    repaired_ok, repaired_message, repaired_lines = _run_script(directory / "broken.py")
    checks = [
        ("delivery.py runs", first_ok, first_message),
        ("delivery.py prints two distinct nonempty lines", first_ok and len(first_lines) == 2
         and all(line.strip() for line in first_lines) and first_lines[0] != first_lines[1],
         "Expected two distinct nonempty printed lines."),
        ("revised script runs", revised_ok, revised_message),
        ("revised script changes only the second printed line", first_ok and revised_ok
         and len(first_lines) == 2 and len(revised_lines) == 2
         and first_lines[0] == revised_lines[0] and first_lines[1] != revised_lines[1],
         "Keep the first line and change the second line."),
        ("repaired broken.py runs", repaired_ok and repaired_lines == ["Message ready"],
         repaired_message if not repaired_ok else "Expected the repaired exercise to print Message ready."),
    ]
    return checks


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 /opt/course/tools/m01_check.py ~/work/m01-assessment")
        return 2
    checks = check_code(Path(sys.argv[1]))
    for name, passed, feedback in checks:
        print(f"{'PASS' if passed else 'CHECK'}  {name}")
        if not passed:
            print(f"       {feedback}")
    print("\nThis checks saved code only. The plan, predictions, diagnosis, and explanation still need rubric review.")
    return 0 if all(passed for _, passed, _ in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
