# Module authoring and validation standard

M01 is the reference pattern for subsequent modules. This standard makes its
required parts and release evidence explicit. It does **not** declare M01
production complete; the readiness record below tracks outstanding platform,
accessibility and learner validation. Keep the authoritative 60 lesson IDs and
120 objective IDs from the UmbraStudio curriculum blueprint.

## Two separate signoffs

**Content signoff** is granted per objective only when a learner can learn the
concept from authored material, see a correct explained demonstration, attempt
guided and independent work, diagnose a plausible error, obtain static help,
and compare work with a verified solution or scoring anchor. Every objective
must be sampled by a meaningful module gate. Reviewers check explanation
accuracy, first-use terminology, accessibility of code/text and assessment
alignment. A title, objective sentence or task token is not content signoff.

**Platform signoff** is granted per objective only when the shipped course can
deliver that material, execute the exercise, preserve work, provide useful
feedback, collect objective evidence, support retakes and recovery, and show
progress accurately without AI. A lesson viewer or a MicroVM launch alone is
not platform signoff. Both signoffs are required before a module can be marked
complete or used to unlock the next module academically.

## Required module package

For each module `MNN`, author and review:

1. A module overview with prerequisite retrieval, objectives, workload and
   practical outcome.
2. One substantive lesson file for each canonical lesson ID. Each file has
   objectives, first-use terminology, concise and expanded explanations,
   predicted and observed demonstrations with runnable code where applicable,
   guided practice, an independent changed task, analysis/debugging, knowledge
   checks, misconceptions, static hints, completion criteria and related work.
3. Exercise inputs, fixtures and reference solutions. Every coding exercise
   has at least one verified solution, a plausible wrong variant and cases that
   distinguish them. Noncoding exercises have reviewed example evidence and
   scoring anchors.
4. An independent module assessment, mapped to every objective ID, with public
   criteria, a changed variant for reassessment, critical checks, scoring
   anchors and a reviewer record. It includes retained prerequisite evidence
   when the blueprint requires it.
5. A local no-AI feedback route. Automated code checks explain their limits;
   they never award reasoning or independence credit merely from a token.
6. Tests that execute demonstrations, reference code, relevant boundary and
   failure cases, plus a bundle validation that confirms all materials actually
   reach the guest. Record the exact Python/tool versions used.
7. Separate content and platform acceptance records, including accessibility
   and disconnected operation. No production claim precedes those records.

## M01 reference mapping

| Objective | Teaching | Exercise and expected evidence | Assessment and checker |
| --- | --- | --- | --- |
| py-m01-l01-o1 | `lessons/py-m01-l01.md` precision and termination | Independent numbered plan with explicit inputs/assumptions/stop | `assessment.md` `plan.md`; human rubric; static worked plan in `solutions/m01_reference` |
| py-m01-l01-o2 | Same lesson's state table and contrasting inputs | Two state traces and ambiguity repair | `assessment.md` `plan.md`; human rubric; reviewed reference traces |
| py-m01-l02-o1 | `lessons/py-m01-l02.md` shell, editor, REPL and script walkthrough | Saved `delivery.py`, changed `delivery-revised.py`, prediction/observation | `tools/m01_check.py` checks code behavior; reviewer checks independence/explanation |
| py-m01-l02-o2 | Same lesson's supplied syntax error and repair walkthrough | `broken.py`, `diagnosis.md`, `environments.md` | Code checker verifies repaired behavior; reviewer checks file/line/category/cause and tool distinctions |

M01 ships three distinct kinds of evidence: six Studio text flags for formative
practice, a guest-side behavior check for saved code, and a published objective
rubric for independent review. They are recorded separately. The reviewer
template is in `review/m01-review-template.md`; the complete worked example is
in `solutions/m01_reference/`, intended for practice review after an attempt.

## M02 reference mapping

M02 (values/names/types, expressions, text) follows the same pattern with
three lessons and six objectives; its assessment is in the third lesson's VM.

| Objective | Teaching | Exercise and expected evidence | Assessment and checker |
| --- | --- | --- | --- |
| py-m02-l01-o1 | `lessons/py-m02-l01.md` rebinding and name/label model | REPL predict-then-inspect; `measurements.py` with a rebinding trace | `assessment-m02.md` trace + human rubric |
| py-m02-l01-o2 | Same lesson's type-choice table | Five typed measurements with justifications | Checker verifies the five type lines; reviewer checks fit-to-meaning |
| py-m02-l02-o1 | `lessons/py-m02-l02.md` precedence, `/` vs `//`, rounding policy | Own converter + revised input; repaired `m02_broken.py` | `tools/m02_check.py` verifies the cm→m relationship |
| py-m02-l02-o2 | Same lesson's binary-float section | Observed `0.1 + 0.2` discrepancy explained | Human rubric on `explanations.md` |
| py-m02-l03-o1 | `lessons/py-m02-l03.md` slices, immutability, f-strings | Information-card script with slice trace | Checker verifies card format; reviewer checks the untouched original in source |
| py-m02-l03-o2 | Same lesson's conversion/`ValueError` section | Card minutes via `int(...)`; invalid-input prediction | Checker verifies converted output; reviewer checks failure explanation |

M02's worked reference is in `solutions/m02_reference/` (practice after an
attempt only), its review template in `review/m02-review-template.md`, and its
defect fixture in `exercises/m02_broken.py` (a logic defect that runs but
answers wrongly, complementing M01's syntax fixture).

## M03 reference mapping

M03 (decisions, loops, search/counting and debugging) follows the same
pattern with three lessons and six objectives; its assessment is in the
third lesson's VM (e.g. `py-m03-a`).

| Objective | Teaching | Exercise and expected evidence | Assessment and checker |
| --- | --- | --- | --- |
| py-m03-l01-o1 | `lessons/py-m03-l01.md` exclusive chains and decision tables | Boundary table (12/13/17/18); classifier + boundary-crossing revision | `assessment-m03.md` / `tools/m03_check.py` verifies category/access/guest consistency; reviewer checks the chain |
| py-m03-l01-o2 | Same lesson's `and`/`or` operand semantics | REPL predict-then-evaluate set (empty/non-empty operands) | Human rubric on `explanations.md`; checker verifies the `guest` line's returned operand |
| py-m03-l02-o1 | `lessons/py-m03-l02.md` `for` vs `while` control | Same sum written both ways with stated reasons | Checker verifies totals; reviewer checks loop-choice justification in source |
| py-m03-l02-o2 | Same lesson's state traces, empty range, termination progress | While trace; repaired endpoint exercise (`exercises/m03_broken.py`) | Checker verifies sums and repair; reviewer checks the termination argument |
| py-m03-l03-o1 | `lessons/py-m03-l03.md` counting algorithm over text | Explicit-loop analyzer + absent-needle revision | Checker recomputes counts from printed text/needle; reviewer checks every-character iteration |
| py-m03-l03-o2 | Same lesson's distinguishing-test method and error taxonomy | Index-1 defect hunt; repair justified by fails-before/passes-after + regression case | Human rubric on `diagnosis.md` |

M03's worked reference is in `solutions/m03_reference/`, its review template
in `review/m03-review-template.md`, and its defect fixture in
`exercises/m03_broken.py` (an off-by-one logic defect: `range(1, 10)` sums
to 45 where 1..10 requires 55).

## Validation sequence for each module

1. Check the canonical ID/objective inventory and prerequisites against the
   blueprint. Reject an objective with no taught explanation or assessment.
2. Run the module's reference and faulty variants under the pinned Python guest
   environment. Verify failure messages identify the actual problem and that
   alternate valid implementations are accepted.
3. Run the complete Nix flake check and build the course bundle; inspect the
   built materials, not just source files. Boot a fresh guest on each supported
   architecture before claiming runtime support.
4. Complete the module with network disconnected and no AI model installed.
   Check study, practice, independent evidence, feedback, remediation, resume,
   reset and export/review routes.
5. Have an independent content reviewer score sample correct and faulty work.
   Have keyboard-only and screen-reader learners exercise the required path;
   record access problems, workload and comprehension evidence.
6. Sign the content and platform columns separately. A failed mandatory check
   keeps the module in development; author the next module only after the
   required validation for this one is complete.

## M01 readiness record (2026-12-10)

| Axis | Verified here | Still required before production signoff |
| --- | --- | --- |
| Content | Two substantive lessons; objective-aligned assessment brief; written/reference examples; code checker positive/faulty tests | Independent academic review of prose, examples and rubrics; beginner comprehension pilot; calibrated scoring on real work |
| Platform | Course SDK build and fresh x86_64 guest run; local offline script checks as UID 1000; text-only static help | Objective evidence/submission and retake record in Studio or an approved private workflow; full keyboard/Orca path; ARM64 runtime test |
| M02 content (2026-12-21) | Three substantive lessons (py-m02-l01..l03); objective-aligned `assessment-m02.md`; `tools/m02_check.py` positive/faulty/timeout/symlink tests; reference portfolio passing behavior checks | Independent academic review; beginner comprehension pilot; calibrated scoring — same outstanding gates as M01 |
| M02 platform (2026-12-21) | Manifest now carries five lessons/fifteen formative tasks; materials derivation includes `assessment-m02.md`; python test suite covers M02 contract | Fresh-guest bundle/boot revalidation for the M02 materials and ARM64 runtime test still required before production signoff |
| M03 content (2026-12-21) | Three substantive lessons (py-m03-l01..l03); objective-aligned `assessment-m03.md`; `tools/m03_check.py` positive/faulty/timeout tests; reference portfolio passing behavior checks | Independent academic review; beginner comprehension pilot; calibrated scoring — same outstanding gates as M01/M02 |
| M03 platform (2026-12-21) | Manifest carries eight lessons/twenty-four formative tasks; materials derivation includes `assessment-m03.md`; Studio validator + store-flow verified for the M02 bundle (see VALIDATION.md), M03 bundle re-verified at publish time | ARM64 runtime test, learner/accessibility pilots, and per-module guest revalidation at each publish remain outstanding |

The M01 package may serve as an *engineering template* now. It becomes the
production reference module only after both readiness columns are signed.
