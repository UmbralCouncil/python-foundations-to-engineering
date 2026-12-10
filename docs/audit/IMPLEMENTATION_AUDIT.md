# Complete implementation audit

## Verdict and method

**Current product state: a genuine M01 teaching pilot, not the complete course.** The authoritative design has five stages, 20 modules, 60 lessons, 120 objectives, 19 module assessments, 11 planned practical projects and a three-milestone capstone. The public installable bundle has two taught lessons, six formative text checks, one narrow executable greeting check, one intentionally broken script, static hints and examples, and a manual M01 assessment brief. The remaining 58 lessons and 116 objectives are documented in the blueprint only. No course-wide competency record or complete independent completion path exists.

**Two independent completion findings:** Content is incomplete because only M01 has authored teaching, and even that pilot has not completed second-reviewer and learner validation. Platform support is incomplete because existing lesson launch/view/terminal functions cannot collect, verify and preserve objective-level evidence, project work and formal gates. Both axes require their own release evidence. Passing one axis cannot credit the other.

I read the eight blueprint documents (`COURSE_OVERVIEW`, `CURRICULUM_MAP`, `LEARNING_OBJECTIVES`, `ASSESSMENT_FRAMEWORK`, `AI_TUTOR_SPECIFICATION`, `ACCESSIBILITY_SPECIFICATION`, `TECHNICAL_STANDARDS`, `CURRICULUM_GAPS`); the public course `README`, `VALIDATION`, `assessment`, two lessons, solution, manifest, flake, exercise files, six keys, practice checker and tests; the Course SDK README and both guides; the current Electron preview frontend/backend; and the UmbraOS registry/pin. The blueprint's 2026-12-04 Slint-specific findings are historical. Current runtime conclusions below are based on the Electron preview source at `384bb12`, with Classic Studio retained. The course checkout and Studio's main checkout were not modified to perform this audit.

Local checks: `python3 -m unittest discover -s tests -v` passed all four pilot tests. A parser cross-checked 60 unique lesson IDs in `CURRICULUM_MAP.md` against 60 rows in `LEARNING_OBJECTIVES.md` and emitted 120 unique objective rows in the companion matrix. I did not rerun `nix flake check`, boot a guest, perform an ARM64 test, operate a screen reader, or observe learners. `VALIDATION.md` records earlier build/boot checks; those are historical evidence, not fresh verification.

## Source inventory and authority

| Source | Actual role | Present state |
| --- | --- | --- |
| Eight UmbraStudio curriculum documents | Authoritative scope, sequence, objectives, rubrics, AI, accessibility and technical standards | Complete *design*; no M02–M20 lesson content |
| Public course `manifest.json` | Studio schema-v1 launch/task metadata | Two M01 lessons and six tasks; `requires: []`; version `0.1.1` |
| `lessons/py-m01-l01.md` | Algorithm and state instruction | Substantive explanation, worked trace, guided/independent work, checks and hints |
| `lessons/py-m01-l02.md` | Workspace and first Python execution instruction | Substantive explanation, commands, guided/independent code, diagnosis and hints |
| `exercises/plan.txt`, `exercises/broken.py` | Reusable planning template and intentional syntax defect | Present; the former is not a submitted/graded artifact |
| `tools/practice_check.py` | Guest-side formative script checker | Executes a narrowly constrained greeting script with timeout; tested against good and faulty variants; not a general grader or independent assessment |
| Six `graders/*.key` files | Studio task answers | Present, readable in the bundle; compare short strings only |
| `solutions/m01.md` | Practice examples and remediation | Present; not a full objective-by-objective executable answer bank or secure summative key |
| `assessment.md` | M01 independent task and 4-dimension manual rubric | Present; reviewer intake, record, retake and delivery workflow unimplemented |
| `flake.nix`, `flake.lock` | Self-contained course-owned guest and immutable materials | x86_64/aarch64 outputs; CPython 3.14, non-root student, zsh/Starship, 2 GiB disk per lesson, no interfaces/shares; current file lacks M08+ tool/dependency closure |
| `README.md`, `VALIDATION.md`, `tests/test_pilot.py` | Operator guidance and historical validation | Explicit pilot limits; four local tests pass |
| UmbraOS `course-registry.json` | Published install entry | Pins public course commit `1a29137`, still labeled M01 Pilot |

The six key files are not executable graders. The course's `practice_check.py` is invoked manually from the guest and returns a formative token; Studio then checks that token against a key. That split matters: the Studio flag does not itself inspect the saved program. A learner can submit the token without the program, so neither code authorship nor transfer is established by the flag.

## Objective-level status

The [matrix](COVERAGE_MATRIX.md) preserves every objective and the blueprint's corresponding lesson-level demonstration, practical brief, knowledge check and module/capstone gate. It does not claim that a planned brief is an implemented task. Current status is:

| Scope | Taught lesson text | Practice artifact | Verifiable coding solution | Independent assessment | Studio mastery record |
| --- | ---: | ---: | ---: | ---: | ---: |
| M01 (2 lessons, 4 objectives) | 2 | 2 lessons; six text checks; one narrow code checker | Greeting checker only; independent `delivery.py` and pseudocode need review | One written manual assessment brief | 0 objective records |
| M02–M19 (55 lessons, 110 objectives) | 0 | 0 | 0 | 18 gates described, 0 authored exams | 0 |
| M20 (3 milestone lessons, 6 objectives) | 0 | 0 | 0 | C1–C3 described, no submission/review implementation | 0 |

M01's teaching is substantive, but its academic completion is **partial**. Its trace and algorithm explanations are reviewable manually; there is no approved private handoff or retained rubric result. The greeting checker has a reproducible positive and negative test set, but it does not test `delivery.py` or the learner's reasoning. `assessment.md` asks for an unfamiliar change and a diagnosis, which is appropriately aligned to M01, yet a facilitator must inspect it in the guest or via a separately agreed private route. The M01 six short-answer prompts are formative checks, not substitutes for those four objective performances.

Every later module assessment in `ASSESSMENT_FRAMEWORK.md` is a vehicle description. It has no actual brief, fixture, scoring form, alternative acceptable solutions, known faulty variants, or review record. The capstone similarly has scope and rubric but no approved intake, review or recovery process. P1–P11 are design briefs, not implemented projects. Thus no learner can independently finish the complete 283-hour program from the current bundle, with or without AI.

## Current platform and SDK behavior

Evidence pointers for independent review: `umbra-course-sdk/docs/manifest-reference.md` defines schema-v1 and bundle limits; `UmbraStudio/crates/umbra-core/src/types.rs` defines strict manifest and client projections; the Electron preview's `crates/umbra-gui/src/electron_backend.rs` implements progress, exact-answer submission, course launch and Tutor commands; `crates/umbra-gui/src/terminal.rs` creates lesson-specific VM state and launches the runner; `desktop/src/main.ts` renders Task/Guide/Tutor panels; `desktop/electron/main.ts` and `preload.ts` define the renderer boundary; `UmbraOS/course-registry.json` pins the public pilot. These source paths refer to sibling repositories in the UmbraProject workspace, not files packaged inside this course.

| Component | Confirmed behavior | Educational limitation |
| --- | --- | --- |
| Course SDK and schema v1 | Strict manifest with ordered lessons/tasks; immutable bundle with answer files and `bin/microvm-run`; course-level `requires`; 256-lesson/2 MiB manifest limits | No stage/module objects, objective IDs, exercise modes, per-lesson prerequisites, rich content index, hint levels, rubric scores or submissions |
| Studio Electron preview | Rust backend launches course-owned MicroVM via PTY; xterm.js renderer displays console; Task/Guide/Tutor tabs; course/AI/professional lab stores wired; renderer uses constrained preload bridge | Guide renders only manifest overview/objectives; full lesson remains Markdown in guest via `less`; no first-class reading, exercise artifact or objective evidence UI |
| Progress | `course-progress.json` stores `attempts_used` and `completed` by course/lesson/task; the next lesson requires all current task flags | Completion means answer-string match, not objective mastery. Start resumes first incomplete; review navigation and 60-lesson map are insufficiently evidenced. Electron submit increments attempts but does not enforce the manifest's attempt cap in the inspected callback |
| Grading | Backend reads a local key and uses trimmed, case-insensitive equality; private `grader` and `rubric` are omitted from client projections | Cannot grade general Python, multiple valid implementations, explanation, partial credit, project or capstone; keys are readable in local Nix store |
| Guest storage | Course-owned runner; persistent student home disk per lesson; no host shares or external NIC | Multi-lesson projects cannot simply continue from a prior disk. No supported export/import, portfolio handoff, artifact submission, backup or recovery route was found |
| Tutor | Electron has optional local GGUF tutor; prompt includes active task, learner question and up to 16 KiB terminal excerpt; no grader key sent | No objective/prerequisite metadata, authored hint ladder, assessment mode or solution-release state. A model answer cannot certify mastery. Cloud lesson parity was not verified in this preview |
| Accessibility | Electron uses xterm.js screen-reader mode, ARIA labels/status, tab keyboard handling and terminal font controls; blueprint specifies equivalent content/access | No complete keyboard/Orca audit, accessible code editor/submission path, screen-reader evidence for guest `less`/`nano`, or tested 200%/narrow-window path. A documented intent is not conformance |
| Offline | Guest has no external NIC; installed text, keys and checker are local; static hints exist in M01 | Full-course dependencies, packages, references, assessment feedback and first-install readiness are not supplied. No-AI completion is a design requirement, not yet achievable for 60 lessons |
| Platforms | Course flake declares native x86_64 and aarch64 Linux guests; pilot validation records x86_64 boot and only ARM evaluation | Linux/KVM is integrated route. Windows/macOS can use portable Python externally, but Studio assessment equivalence has not been established |

The Electron preview documents are partly stale: `desktop/README.md` and `desktop/MIGRATION_CHECKLIST.md` still say stores and AI remain Classic, while the current source wires course, AI and professional-lab stores and a local Tutor tab. Conversely, Classic remains for licensing/advanced controls. The blueprint's historical claim that a blanket Core prerequisite remains in Studio was already resolved in 0.2.4; the Electron backend checks manifest-declared `requires`. The M01 lesson's warning that Studio abruptly stops guests should be revalidated against the current terminal code, which sends `poweroff` and waits briefly before terminating the runner. These are documentation drift findings, not edits to existing content.

## Release blockers and evidence standard

Use two separately signed release checklists. The **content checklist** covers all 60 substantial lessons, all 120 objective mappings, verified demonstrations and coding solutions, 19 authored module gates, 11 projects, C1–C3, peer review and beginner comprehension. The **platform checklist** covers delivery/navigation, accessible reader and terminal, guest execution, artifact continuity/export, bounded evaluators, objective and rubric records, retakes, recovery, offline/no-AI operation and supported architectures. A course release passes only when every mandatory item on both checklists has evidence.

**P0 for a complete course:** author 58 real lessons and their exercises; create executable/reference outcomes for every coding task; build 18 missing module assessments and capstone milestones; support objective evidence, independent review/retakes and project artifact continuity; validate an end-to-end accessible no-AI route. A text-answer flag cannot be relabeled as mastery to bypass these blockers.

**P1 before affected modules:** add the offline dependency/tool closure, fixtures, controlled local HTTP/SQL/concurrency labs, project submission and recovery, per-architecture runtime checks, and a lesson reader/navigation plan suitable for 60 lessons. Validate CPython 3.14 patch/tool versions and any portability claim against runnable examples, not only feature documentation.

**Product readiness evidence:** a second reviewer checks lesson prose/terminology and every summative instrument; reference solutions and plausible wrong variants run in the pinned guest; offline/no-model completion works; keyboard-only and screen-reader participants complete required flows; beginner pilots calibrate workload and rubrics; clean install, resume, reset, retake and capstone delivery are rehearsed. Until then the published label should remain a pilot.
