# Reference predictions (written before running)

## measurements.py — rebinding trace

| Step | Assignment | count | label |
| --- | --- | --- | --- |
| 1 | `count = 2` | `2` (int) | — |
| 2 | `count = 3` | `3` (int) | — |
| 3 | `label = count` | `3` (int) | `3` (int) |
| 4 | `label = "three"` | `3` (int) | `"three"` (str) |

Rebinding `label` does not move `count`; a later assignment to `label` changes
its value and its type only. Predicted output:

    count: 3 (int)
    weight: 2.5 (float)
    destination: desk (str)
    fragile: True (bool)
    note: None (NoneType)

Observed: identical, no differences.

## converter.py and converter-revised.py

Predicted `250 cm` / `2.5 m` (250/100 = 2.5, already at 2dp) and
`180 cm` / `1.8 m` (180/100 = 1.8). Observed: identical for both.

## card.py — slice trace

`raw_name = "Mina Patel"`: indices M=0, i=1, n=2, a=3, space=4. The slice
`[0:4]` takes indices 0..3 and excludes index 4, giving `"Mina"`. Predicted:

    Card: Mina
    45 minutes
    HELLO, MINA

`int("45")` is `45` (int). Observed: identical. The original `raw_name` still
refers to `"Mina Patel"` after slicing and uppercasing produced new strings.
