# Reference diagnosis

The supplied `/opt/course/exercises/broken.py` has a missing closing
parenthesis in its print call on line 2. Python reports `SyntaxError` while
parsing the saved file. The filename and line identify where to inspect; exact
error wording may vary by Python patch version. I copied the file to my
writable assessment directory, added `)`, saved it and reran it. It printed
`Message ready`.

That run shows the repaired script executed once and produced the expected
line. It does not prove that every possible requirement has been met or that a
different program would behave correctly. The original syntax error is distinct
from a runtime exception or a program that runs but produces the wrong result.
