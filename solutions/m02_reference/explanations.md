# Reference explanations

## (a) Assignment is not equality

`count = 2` then `count = 3` leaves `count` referring to `3`; nothing is
contradicted, because each line is an instruction executed in order, not a
statement of permanent fact. In `measurements.py`,
`label = count` binds `label` to the same value `3`, and the later
`label = "three"` rebinds only `label` — to text. `count` still refers to
`3` (int). Equality (`==`) asks whether two values are equal now; assignment
decides what a name refers to next.

## Type choices

`count` is a whole number of parcels (int, exact, no fraction to lose);
`weight` is a measurement that needs fractions (float); `destination` is text
(str); `fragile` is a yes/no fact (bool); `note` is deliberately "no value
yet" (None). Using text for the count would make `count + 1` fail with
TypeError; using int for the weight would truncate 2.5; using 0 or `""` for
the note would pretend a real zero/empty note exists.

## (b) Floating-point discrepancy

`0.1 + 0.2` prints `0.30000000000000004` and `0.1 + 0.2 == 0.3` is `False`.
Floats are stored as binary fractions; `0.1`, `0.2` and `0.3` have no exact
binary form, so each is stored as the nearest binary value and the sum lands
one representable step away from stored `0.3`. My converter states a policy —
`round(cm / 100, 2)` — which makes the printed answer checkable, while
inheriting binary behaviour at exact decimal ties (e.g. `round(2.675, 2)`
is `2.67`). For exact decimal requirements, compare with a tolerance or use a
decimal type in a later module.

## (c) Invalid conversion

`int("soon")` raises `ValueError` at runtime: the syntax is valid, but the
text cannot honour `int`'s promise of an integer result. A program must
decide in advance what invalid text means (reject with a message, use a
default, or ask again); this assessment's contract assumes valid input and
requires identifying the failure. Exceptions/handling are M06.

## (d) The original string is unchanged

Slicing (`raw_name[0:4]`) and `.upper()` each return new strings. `name`
refers to `"Mina"`, the greeting is built from another new string, and
`raw_name` still refers to `"Mina Patel"` — strings are immutable, and no
statement rebinds `raw_name`.
