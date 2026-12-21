# M02 assessment — independent evidence

Identity: py-m02-a. Budget: approximately two hours, untimed and adjustable.
Prerequisite: the reviewed M01 assessment (or equivalent M01 practice plus a
facilitator's judgement that py-m01-l02-o1/o2 are in place). This is a reviewed
assignment, not an executable Studio grader. Studio's practice flags are not an
academic pass.

Do this assessment in the third lesson's VM (`py-m02-l03`). Create
`~/work/m02-assessment` and keep every file there; save and run `sync` before
leaving. Use lesson notes and Python's included help; do not submit someone
else's or an AI-generated solution. If you needed task-specific step-by-step
help, finish as practice and attempt a changed brief with a reviewer.

Required artifacts (exact names):

1. `measurements.py` — five named values you choose, including at least one
   rebinding (ideally one that changes a name's value and one that changes its
   type). Print exactly five lines in this order, each `label: value (type)`
   using `type(v).__name__`: int, float, str, bool, NoneType. Choose values
   whose types fit their meaning and justify each choice in `explanations.md`.
2. `converter.py` — a whole number of centimetres greater than zero, converted
   to metres with true division and rounded to two decimal places (state this
   policy). Print exactly two lines: `<cm> cm` and `<metres> m`.
   `converter-revised.py` — the same script with a different centimetre input;
   format and policy unchanged.
3. `card.py` — from a fictional two-word name held in a string and a duration
   written as text (e.g. `"90"`): slice the first name, convert the minutes
   with `int(...)`, and print exactly `Card: <first name>`,
   `<minutes> minutes`, `HELLO, <FIRST NAME UPPERCASED>`. The original string
   variable must be unchanged by your transforms (rebinding a new name is how
   you prove it in your source).
4. `broken.py` — copy `/opt/course/exercises/m02_broken.py` here, repair the
   defect, and keep the two-line output format. In `diagnosis.md`: predict the
   correct output before editing, record the observed wrong output, identify
   file/line/category (`syntax` / `runtime` / `logic`) and cause, and explain
   why "it ran" did not mean "it was correct".
5. `prediction.md` — for each script, the predicted output written *before*
   running it, then the observed output and any difference explained. Include
   one rebinding trace through `measurements.py` (name -> value and type after
   every assignment) and the slice indices behind `card.py`'s first name.
6. `explanations.md` — (a) why assignment is not equality, with your own
   rebinding example; (b) a floating-point discrepancy you observed (e.g.
   `0.1 + 0.2`) explained via binary storage, plus how your rounding policy
   relates to it; (c) why `int("soon")` must fail, what error category that is,
   and what the program should decide in advance about invalid text;
   (d) why the card's original string is unchanged after slicing/uppercasing.

After saving, run:

    python3 /opt/course/tools/m02_check.py ~/work/m02-assessment

The checker verifies observable behavior and the cm->m relationship only. A
passing result is not an academic pass: a reviewer still checks predictions,
type justifications, diagnosis, explanations, and independence (including an
unfamiliar change to your own converter or card on request).

| Objective | Evidence | What the reviewer checks |
| --- | --- | --- |
| py-m02-l01-o1 | `measurements.py` source + rebinding trace in `prediction.md` | Name->value/type after each assignment correct, incl. a type change and `None` |
| py-m02-l01-o2 | Five typed lines + justifications in `explanations.md` | Each type fits the stated meaning; `None` used deliberately |
| py-m02-l02-o1 | Both converters + predictions | Precedence/`/` vs `//` correct; rounding policy stated and applied; revised input handled |
| py-m02-l02-o2 | `explanations.md` (b) + `diagnosis.md` | Float discrepancy explained by binary storage; logic defect distinguished from syntax/runtime |
| py-m02-l03-o1 | `card.py` source + slice trace | Slice boundaries correct; original string demonstrably unchanged; format exact |
| py-m02-l03-o2 | `card.py` + `explanations.md` (c) | Text minute value converted with `int(...)`; invalid conversion predicted and categorised |

## Rubric

Score each dimension 0–4 as in M01: 0 absent; 1 major defects; 2 partially
correct with important gaps; 3 meets the requirement; 4 also handles the
relevant changed/boundary case and explains why.

- Correctness: 40% — predictions, converter relationship, repaired defect.
- Reasoning/transfer: 25% — rebinding, float, conversion and immutability
  explanations; independently handled change.
- Verification/failures: 20% — predict-before-run discipline, useful diagnosis.
- Clarity: 15% — readable source and explanations.

Require at least 80%, correctness and reasoning each at least 3, and evidence
for all six objectives. Retakes use a changed brief (different units or
values, different name/duration, a different wrong-operator defect) against
the same objectives and rubric, with no attempt penalty. Record the review
with `/opt/course/review/m02-review-template.md`. A facilitator must establish
a private handoff route before resetting VM state; a supervised review inside
the guest is sufficient for a pilot.

## Pilot release gate

As with M01, observe at least one absolute beginner on this module in the real
Studio UI and test keyboard/screen-reader paths before claiming production
readiness. Automated checks are engineering evidence, not a learner pilot.
