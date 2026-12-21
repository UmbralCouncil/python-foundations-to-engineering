# M03 assessment — independent evidence

Identity: py-m03-a. Budget: approximately three hours, untimed and adjustable.
Prerequisite: the reviewed M02 assessment (or equivalent practice plus a
facilitator's judgement that py-m02-l03-o1/o2 are in place). This is a reviewed
assignment, not an executable Studio grader. Studio's practice flags are not an
academic pass.

Do this assessment in the third lesson's VM (`py-m03-l03`). Create
`~/work/m03-assessment` and keep every file there; save and run `sync` before
leaving. Use lesson notes and Python's included help; do not submit someone
else's or an AI-generated solution. If you needed task-specific step-by-step
help, finish as practice and attempt a changed brief with a reviewer.

Required artifacts (exact names):

1. `classifier.py` — your chosen `name` (text, may be empty) and `age` (int).
   Exclusive `if`/`elif`/`else`: under 13 → `child`; 13–17 → `teen`; 18+ →
   `adult`. Print exactly five lines: `name: <name>`, `age: <age>`,
   `category: <child|teen|adult>`, `access: <granted|denied>` (granted only
   when name is non-empty **and** age ≥ 18), `guest: <name or "guest">`
   computed with `or` so the returned operand is visible in your source.
   `classifier-revised.py` — same contract, different age in a *different*
   category (cross a boundary on purpose).
2. `count_total.py` — a `for` loop (state in a comment why `for` fits)
   summing 1..n for your chosen `n >= 3`. Print exactly `total: <sum>` then
   `count: <n>`. `count_total-revised.py` — same contract with a `while`
   loop (state why `while` fits here; the increment that guarantees
   termination must be visible) and a different `n`; choose a boundary
   `n` (0, 1, or 2) if you can defend it as a fair test.
3. `analyzer.py` — your own text and single-character needle, counted with an
   explicit loop stepping through every character (not `str.count`; a
   reviewer reads the source). Print exactly `text: <text>`,
   `needle: <character>`, `matches: <count>`, `found: <yes|no>`.
   `analyzer-revised.py` — different text/needle with a consistent contract;
   an absent needle (`matches: 0`, `found: no`) is a strong boundary choice.
4. `broken.py` — copy `/opt/course/exercises/m03_broken.py` here and repair
   it. In `diagnosis.md`: predict the correct total before editing, record
   the observed wrong output, give the smallest revealing input reasoning
   (which `n` values distinguish `range(1, n)` from the requirement), name
   the line/category/cause, and explain why "it ran" did not mean "correct".
   Also include one *distinguishing test* for a plausible defect in your own
   analyzer (e.g. silently skipping the first character): name the smallest
   input where faulty and correct versions disagree, with expected vs
   faulty output.
5. `prediction.md` — written *before* running each script: the decision
   table for the classifier (including ages 12/13 and 17/18 rows, and your
   two chosen ages), a per-iteration state trace for the `while` summation
   (counter, total, termination progress), and a per-character trace for the
   analyzer (character, matches after). Record observed output and explain
   any difference.
6. `explanations.md` — (a) why the classifier chain is exclusive and which
   written rules overlapped before ordering; (b) short-circuit: for each of
   `and`/`or` in your classifier, say what is returned and what is skipped
   for your chosen inputs, including the empty-name case; (c) loop choice:
   why `for` for the first sum, why `while` for the revision, and the exact
   progress that guarantees termination; (d) the error taxonomy applied to
   every defect you met in M03 (syntax vs runtime vs logic, with evidence).

After saving, run:

    python3 /opt/course/tools/m03_check.py ~/work/m03-assessment

The checker recomputes categories, sums, and match counts from printed
lines; it cannot see your loop choice, traces, or reasoning. A passing result
is not an academic pass: a reviewer still checks the decision table, traces,
termination argument, distinguishing test, and independence (including an
unfamiliar rule/boundary change on request).

| Objective | Evidence | What the reviewer checks |
| --- | --- | --- |
| py-m03-l01-o1 | Both classifiers + decision table in `prediction.md` | Exclusive chain; boundaries 12/13/17/18 assigned as specified; revised age crosses a category |
| py-m03-l01-o2 | `explanations.md` (b) + source use of `and`/`or` | Returned operands named correctly; empty-name short-circuit explained; no bool-only misunderstanding |
| py-m03-l02-o1 | `count_total.py` (for) + revised (while) + `explanations.md` (c) | Loop choice justified by who controls repetition; totals correct for both |
| py-m03-l02-o2 | While-loop trace in `prediction.md` + `diagnosis.md` | Termination progress explicit; off-by-one repaired at the endpoint, not the printout |
| py-m03-l03-o1 | Both analyzers (explicit loop in source) | Every character examined; counts and found/no correct incl. boundary case |
| py-m03-l03-o2 | `diagnosis.md` distinguishing test + `explanations.md` (d) | Smallest revealing input named with expected vs faulty outputs; taxonomy evidence-based |

## Rubric

Score each dimension 0–4 as in M01/M02: 0 absent; 1 major defects; 2 partially
correct with important gaps; 3 meets the requirement; 4 also handles the
relevant changed/boundary case and explains why.

- Correctness: 40% — categories, sums, counts, repaired defect.
- Reasoning/transfer: 25% — exclusivity, short-circuit/returned operands,
  loop choice and termination, distinguishing-test reasoning.
- Verification/failures: 20% — predict-before-run discipline, traces,
  useful diagnosis.
- Clarity: 15% — readable source and explanations.

Require at least 80%, correctness and reasoning each at least 3, and evidence
for all six objectives. Retakes use a changed brief (different thresholds,
counting target, or defect) against the same objectives and rubric, with no
attempt penalty. Record the review with `/opt/course/review/m03-review-template.md`.
A facilitator must establish a private handoff route before resetting VM
state; supervised review inside the guest is sufficient for a pilot.

## Pilot release gate

As with M01/M02, observe at least one absolute beginner on this module in the
real Studio UI and test keyboard/screen-reader paths before claiming
production readiness. Automated checks are engineering evidence, not a
learner pilot.
