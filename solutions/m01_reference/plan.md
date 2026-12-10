# Reference plan: packing up to two named items

Goal: report which supplied items were packed.

Input: an ordered list containing zero, one or two distinct item names.
Assumptions: each named item is available; the bag begins empty; names are
unambiguous. The reader does not need to guess a missing item or a third item.
State: the ordered list of names already packed.

1. Read the input list and start with an empty packed list.
2. If the input has a first item, put it in the bag and add its name to packed.
3. If the input has a second item, put it in the bag and add its name to packed.
4. Report packed in order and stop.

Trace A, input `[]`: packed starts `[]`; step 2 does nothing; step 3 does
nothing; step 4 reports `[]` and stops. This is the empty boundary case.

Trace B, input `[book, pencil]`: packed starts `[]`; after step 2 it is
`[book]`; after step 3 it is `[book, pencil]`; step 4 reports that list and
stops. Reporting does not change the state.

Ambiguity repaired: an earlier draft said “put everything in the bag.” The
revision limits the input to at most two named items, specifies their order and
states what to do when either position is absent. A reader can now follow the
steps without choosing an order or inventing a missing-item policy.
