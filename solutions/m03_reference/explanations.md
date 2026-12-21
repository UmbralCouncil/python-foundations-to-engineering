# Reference explanations

## (a) Exclusivity of the classifier chain

Written plainly, "under 18" and "13 or older" overlap: a 15-year-old
satisfies both. The `if`/`elif`/`else` chain makes the rules exclusive by
ordering: test `age < 13` first; only if false, test `age < 18`; only if
both false, the `else` runs. Exactly one branch executes for every age, and
the decision table shows the boundaries: 12 → child (first branch),
13 → teen (second, because 13 is not < 13), 17 → teen, 18 → adult (else,
because 18 is not < 18). Independent `if`s would let several branches fire.

## (b) Short-circuit and returned operands

- `name and age >= 18` with `name = ""`: `""` is falsy, so `and` returns
  the left operand `""` immediately and does not evaluate the comparison.
  The condition is falsy, so access is `denied` — denied regardless of age
  for an empty name, which is the specified rule.
- `name or "guest"` with `name = ""`: falsy left operand, so `or` evaluates
  and returns the right operand `"guest"`. With `name = "Sam"`: truthy left
  operand is returned at once; `"guest"` is never evaluated.
- Neither operator returns a boolean in general: they return operands.
  Where a stored flag must be `True`/`False`, convert explicitly with
  `bool(...)`; the ternary in `access` already yields the strings
  `"granted"`/`"denied"` deliberately.

## (c) Loop choice and termination

`count_total.py` uses `for` because the sequence 1..n is known before the
loop starts — `range` controls repetition, and the endpoint `n + 1` (stop
is exclusive) states the inclusive requirement honestly.
`count_total-revised.py` uses `while` to practise governing repetition by a
changing counter: `i` starts at 1 and `i = i + 1` executes every iteration,
strictly increasing toward the exit condition `i <= n` becoming false.
That increment is the termination proof; without it the same loop would
never finish for n ≥ 1.

## (d) Error taxonomy (summary)

Syntax errors prevent any execution (M01's parenthesis). Runtime errors
abort execution on a value/operation the program cannot perform (M02's
`ValueError`). Logic errors run cleanly and answer wrongly (M02's `//`,
this module's range endpoint and skipped first character). The category
dictates the search: punctuation, values, or algorithm state — and logic
defects are only provable with a distinguishing/failing case.
