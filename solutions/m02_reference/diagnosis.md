# Reference diagnosis — m02_broken.py

Predicted correct output (hand computation: 250 / 100 = 2.5), written before
editing: `250 cm` then `2.5 m`.

Observed output of the supplied file: `250 cm` then `2 m`. The program ran to
completion, so this is a **logic defect**, not a syntax error (it parsed) and
not a runtime error (nothing raised). File: `broken.py`, line 3:
`metres = centimetres // 100`. Cause: floor division `//` discards the
remainder, turning 2.5 into 2; the requirement needs true division `/`.

Repair: change `//` to `/`, save, rerun. Observed after repair: `250 cm`,
`2.5 m`, matching the prediction.

A successful run proves only that Python could execute the statements; it
cannot prove the answer satisfies the requirement. The requirement must be
checked against an independently computed expectation, as here.
