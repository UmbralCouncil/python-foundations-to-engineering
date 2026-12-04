"""Local formative check, never an authoritative academic grade.

Run only on your own learning script, inside the course guest. This launches
code with the learner's permissions; it is not a sandbox or secure grader.
"""
import ast
from pathlib import Path
import subprocess
import sys
import tempfile


def check(path):
    path = Path(path).resolve()
    try:
        text = path.read_text(encoding="utf-8")
        if len(text.encode("utf-8")) > 4096:
            return False, "Use a short script (at most 4096 bytes) for this exercise."
        tree = ast.parse(text)
    except (OSError, UnicodeError, SyntaxError) as error:
        return False, f"Cannot read or parse the saved script: {error}"
    # This narrow beginner exercise only needs literal print calls. Check the
    # complete tree before execution, rather than executing arbitrary imports.
    for statement in tree.body:
        if not (isinstance(statement, ast.Expr)
                and isinstance(statement.value, ast.Call)
                and isinstance(statement.value.func, ast.Name)
                and statement.value.func.id == "print"
                and not statement.value.keywords
                and len(statement.value.args) == 1
                and isinstance(statement.value.args[0], ast.Constant)
                and isinstance(statement.value.args[0].value, str)):
            return False, "For this practice task, use print calls with one quoted string each."
    try:
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, "-I", str(path)], cwd=directory,
                capture_output=True, text=True, encoding="utf-8", timeout=2,
                check=False,
            )
    except (OSError, subprocess.TimeoutExpired) as error:
        return False, f"The script could not finish: {error}"
    if result.returncode != 0:
        return False, "The script reported an error. Run it directly and read the message."
    if result.stdout != "Hello, Umbra!\n":
        return False, "Expected exactly one line: Hello, Umbra! Check spelling, punctuation and extra lines."
    return True, "practice-verified"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 /opt/course/tools/practice_check.py ~/work/hello.py")
        raise SystemExit(2)
    passed, feedback = check(sys.argv[1])
    print(feedback)
    raise SystemExit(0 if passed else 1)
