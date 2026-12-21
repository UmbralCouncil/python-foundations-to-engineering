# Reference diagnosis — m03_broken.py

Requirement: sum 1..10 inclusive = 55, predicted before editing.
Observed from the supplied file: `total: 45`. It ran to completion, so this
is a **logic defect**: not syntax (it parsed), not runtime (nothing raised).

File `broken.py`, line 3: `for i in range(1, 10):`. Cause: `range` excludes
its stop value, so the loop sums 1..9 (= 45) and never adds 10. Smallest
revealing reasoning: the faulty endpoint differs from the requirement for
every n ≥ 1 (it always omits the final term n); n = 1 already distinguishes:
faulty `range(1, 1)` sums to 0, correct sum is 1.

Repair: change the endpoint to `range(1, 11)` (equivalently `range(1, n + 1)`
for a general n), rerun: `total: 55`, matching the prediction. Regression
check: the repaired loop still gives the previously-agreeing trivial case
right (n = 0 → 0) and the repair is in the iteration, not in the printout,
so other inputs stay correct.

## Distinguishing test for a plausible analyzer defect

Faulty variant: counting loop over `text[1:]` (skips the first character).

| Input | Correct | Faulty | Verdict |
| --- | --- | --- | --- |
| text `"mississippi"`, needle `"s"` | 4 | 4 | agrees — defect hidden |
| text `"sunday"`, needle `"s"` | 1 | 0 | distinguishes |

The smallest distinguishing input is any text whose first character is the
needle with no other occurrence needed, e.g. `"s"` alone: correct 1, faulty
0. Repair in the real analyzer: iterate every character (`for ch in text:`).
Evidence: fails-before (`"sunday"` → 0 vs expected 1), passes-after (→ 1),
plus the agreeing regression case (`"mississippi"` → 4 before and after).
Printed-output fudging (+1) would fail the regression case and was rejected.

## Error taxonomy for defects met in M03

- Missing parenthesis (M01): syntax — nothing ran.
- `int("soon")` (M02): runtime `ValueError` — valid program, unusable value.
- `range(1, 10)` endpoint (here): logic — ran, wrong total.
- Skipping `text[0]`: logic — ran, wrong count on distinguishing inputs.
