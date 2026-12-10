# M01 assessment — independent evidence

Identity: py-m01-a. Budget: approximately two hours, untimed and adjustable.
This is a reviewed assignment, not an executable Studio grader. Studio's six
practice flags are not an academic pass or a certificate. Do not submit tokens
as substitutes for the artifacts below.

Use lesson notes, Python's included help and accessibility support. Do not use
someone else's or an AI-generated solution for the assessed plan or script.
Concept explanations using different examples are allowed. If task-specific
step-by-step help is needed, finish as practice and attempt a changed brief.
No AI subscription, network access or external account is required.

Do this assessment in the second lesson's VM. Create `~/work/m01-assessment`
and keep every submitted file there. The two lessons have separate disks, so
the plan you made during the first lesson is practice; write a new independent
plan here. You can work in several sittings. Save your files and run `sync`
before leaving. A passing Studio task flag does not change the assessment
result.

1. Write `plan.md`: an algorithm for a small task of your choice. Identify its inputs,
   assumptions, state, output and stopping condition. Show two contrasting
   traces, including an appropriate boundary case. Explain one ambiguity you
   removed. Use plain text or Markdown; an equivalent accessible paper plan can
   be reviewed in the guest and described in `plan.md`.
2. Independently create delivery.py with two useful printed lines. Include a
   fictional recipient name on the first line and a short delivery instruction
   on the second. Copy it to `delivery-revised.py`, then change the second line
   to meet a new instruction you choose; keep the first line. In `prediction.md`,
   write the predicted output of each saved version before running it, then
   record the observed output and explain any difference. Provide saved source,
   not only a screenshot.
3. Copy `/opt/course/exercises/broken.py` to this directory. In `diagnosis.md`,
   identify the file, line,
   category and cause, make the repair and show a rerun. Explain why successful
   execution alone does not prove that a program meets a requirement.
4. In `environments.md`, explain the difference between terminal, shell, editor
   and interpreter.
   Demonstrate selecting the right environment for a shell command and a Python
   statement. A written annotated session can replace a live oral demonstration.

Your directory should contain `plan.md`, `delivery.py`, `delivery-revised.py`,
`prediction.md`, `broken.py`, `diagnosis.md`, and `environments.md`. The file
names make it possible to check and review the work; the content is your own.
The code checker accepts different fictional names and instructions. After
saving the scripts, run:

    python3 /opt/course/tools/m01_check.py ~/work/m01-assessment

The checker runs the saved scripts as your unprivileged guest user, with a
short timeout and output limit. It checks observable code behavior only. A
passing result is not an academic pass: a reviewer still checks your plan,
predictions, diagnosis, explanation, independence and changed requirement.
The checker never reads your plan or written explanations. Its feedback can
be used without AI. If a file fails, correct it and rerun; there is no grade
penalty for practice attempts.

Before handing work to a reviewer, use the public objective checklist:

| Objective | Evidence to show | What the reviewer checks |
| --- | --- | --- |
| py-m01-l01-o1 | `plan.md` numbered procedure | Inputs and assumptions are explicit; a reader can follow the steps and reach a stop |
| py-m01-l01-o2 | Two traces in `plan.md` | State after each instruction matches the procedure for contrasting inputs |
| py-m01-l02-o1 | Both saved delivery scripts and `prediction.md` | Both can be rerun from the shell; the first line stays stable while the second changes |
| py-m01-l02-o2 | Original error observation, `diagnosis.md`, repaired `broken.py`, `environments.md` | File, line/category/cause are correct; repair runs; tool boundaries are explained |

Use ~/work for files. For the paper task, retain the original for review. A pilot
facilitator must establish a private handoff route before resetting or deleting
VM state: the course currently has no automatic export/submission feature. Do
not add host shares or network egress to work around that boundary. A supervised
review in the guest is sufficient for a pilot. Do not erase work to retry a check.

## Rubric

Score each dimension from zero to four: 0 absent; 1 major defects; 2 partially
correct with important gaps; 3 meets the stated requirement; 4 also handles the
relevant changed/boundary case and explains why. No extra features are required.

- Correctness: 40% — precise terminating algorithm, correct traces and script.
- Reasoning/transfer: 25% — causal explanation and independently handled change.
- Verification/failures: 20% — comparison with predictions and useful diagnosis.
- Clarity: 15% — readable instructions, source and explanations.

Calculate sum(score / 4 * weight). Require at least 80%, correctness and
reasoning each at least 3, and evidence for all four lesson objectives. A
reviewer checks each objective individually; an average cannot hide missing
execution or independent reasoning. Publish feedback tied to an observed
example and objective. Retakes use a new brief and have no attempt penalty.

Reviewer-only process guidance (public criteria, not secret examination data):
ask for an unfamiliar small change to the learner's own example; do not demand
memorized syntax. Verify they can locate and rerun the saved file. Record
artifact versions, scores, reviewer, assistance and reassessment linkage outside
Studio's task flags. Keep personal details out of the record. A live-network
call, GUI-only evidence, timed typing and a perfect first attempt are unnecessary.

Use `/opt/course/review/m01-review-template.md` for the objective record and anchored
feedback. If a learner has seen the reviewed solution or received task-specific
solution-level help, use a changed brief: for example, an event notice with a
fictional attendee and a revised meeting instruction. Require the same two
printed lines, prediction, rerun, diagnosis, plan, and tool explanation. Review
against the same objectives and rubric; do not penalize access support or the
earlier practice attempt.

## Pilot release gate

Before advertising this as an accessible taught module, observe at least one
absolute beginner using the real Studio UI, test keyboard and screen-reader
paths, and record actual workload and comprehension gaps. The authors' automated
checks and a VM boot are engineering evidence, not a learner or accessibility
pilot. The remaining course and rich assessment infrastructure are future work.
