# Reference predictions (written before running)

## Classifier decision table

| age | `age < 13` | `age < 18` (elif) | branch | category |
| ---: | --- | --- | --- | --- |
| 12 | True | not tested | first | child |
| 13 | False | True | elif | teen |
| 17 | False | True | elif | teen |
| 18 | False | False | else | adult |

`classifier.py` (name `""`, age 17) predicted: name empty, age 17,
category teen, access denied (`name and ...` short-circuits on `""`),
guest `guest` (`"" or "guest"` returns the right operand).
`classifier-revised.py` (name `"Sam"`, age 18) predicted: category adult,
access granted, guest `Sam`. Observed: identical for both.

## count_total-revised.py while trace (n = 1)

| Iteration | i before | total after += i | i after increment | `i <= 1` next? |
| --- | ---: | ---: | ---: | --- |
| 1 | 1 | 1 | 2 | no — exits |

Termination progress: `i` strictly increases by 1 every iteration, so after
at most n iterations `i` exceeds n and the condition becomes false. For
`count_total.py` (n = 10) predicted total 55 (10*11/2); observed identical.

## Analyzer traces

`"mississippi"` / `"s"`: matches after each character
m0 i0 s1 s2 i2 s3 s4 i4 p4 p4 i4 → matches 4, found yes.
`"desk"` / `"z"`: matches stay 0 through d/e/s/k → matches 0, found no
(absent-needle boundary; a correct terminating result, not an error).
Observed: identical for both scripts.
