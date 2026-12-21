# Pilot validation record — 0.1.0

Author checks, 2026-12-04:

- Four Python unit tests pass locally and in the pinned Python 3.14 Nix check.
  They cover equivalent valid greetings, plausible wrong programs, the
  intentionally broken syntax exercise and course/material/answer alignment.
- The actual Studio core schema validator accepts the two-lesson manifest.
- The x86_64 course bundle and its runnable course-owned guest build successfully.
- The ARM64 guest derivation evaluates with its own native architecture; its
  runtime has not been boot-tested. Do not advertise ARM runtime certification.
- Guest serial-console testing uses the real packaged QEMU runner with KVM,
  checking student UID 1000, Python 3.14.10, course text, the real greeting
  checker, read-only materials and loopback-only networking.
- Saved work survives a guest restart after sync. The lesson explicitly teaches
  this flush before exit to protect work during an unexpected guest or host exit.

The pilot pins a coherent NixOS 26.11 and microvm-nix input set. The SDK's older
26.05 guest failed early boot on the development host; the default microvm
machine also encountered initrd process failures here. The pilot selects the
SDK-supported Q35 machine for x86_64; ARM retains its platform default. No
Studio schema/application changes or external networking were introduced.

Engineering checks are not a learner study or completed native accessibility
review. A facilitator still needs to observe a beginner and keyboard/screen-
reader workflows before production-ready instructional claims. Studio task
flags are formative only. The module's academic pass requires human review.

## 0.1.1 guest shell update — 2026-12-05

- The x86_64 course bundle builds locally with zsh as the student's login
  shell and Starship enabled through the guest's system configuration.
- A fresh QEMU/KVM guest boot in a temporary state directory reaches the
  Starship prompt without the zsh first-run setup menu. The guest reports
  `/run/current-system/sw/bin/zsh` as `$SHELL` and resolves `starship` from
  `/run/current-system/sw/bin/starship`.
- The prompt emits its Nerd Font directory symbol and success arrow over the
  serial console. Studio's terminal font renders those symbols on the host.
- The four Python unit tests still pass. This change does not alter exercises,
  graders, the VM network policy, or the persistent student-home design.
- ARM64 still requires its own runtime boot test.

## 0.1.2-dev M01 assessment work — 2026-12-10

- The M01 independent task now names a single directory and seven artifacts in
  the second lesson's disk, avoiding an unstated cross-lesson file dependency.
  Its review table maps all four M01 objective IDs to observable evidence.
- The offline `tools/m01_check.py` verifies saved script behavior with a
  timeout and output limit. It reports code results as formative evidence; it
  never awards a module pass for pseudocode, reasoning or independence.
- Twelve Python unit tests pass, including valid alternative texts, plausible
  faulty cases, timeout behavior, symlink rejection, objective alignment and
  execution of the shipped reference scripts.
- `nix flake check --offline --no-write-lock-file` passes on x86_64. The
  ARM64 output evaluated; the check did not execute ARM64 guest tests.
- `nix build .#umbra-course --offline --no-write-lock-file` succeeds. The built
  materials contain the assessment, review template, reference files and new
  checker.
- A fresh x86_64 QEMU/KVM guest booted from that bundle. It logged in as UID
  1000, reported Python 3.14.10, found the review template under `/opt/course`
  and passed all five reference-code checks inside the guest.

This is an engineering validation, not content or platform production signoff.
Independent academic review, a learner pilot, keyboard/Orca assessment flow,
an approved submission/evidence workflow and ARM64 runtime testing remain.
The public UmbraOS course registry still pins 0.1.1; this development build is
not presented as the complete module or course.

## 0.1.2-dev M02 authoring — 2026-12-21

- Module M02 is authored following the M01 pattern: three lessons
  (`py-m02-l01` values/names/types, `py-m02-l02` expressions/numeric
  reasoning, `py-m02-l03` text/interaction), six objectives, nine formative
  Studio tasks with grader keys, a logic-defect exercise
  (`exercises/m02_broken.py`, `//` instead of `/`), worked solutions and a
  complete reference portfolio (`solutions/m02.md`,
  `solutions/m02_reference/`).
- `assessment-m02.md` defines eight independent artifacts mapped to all six
  objectives; `review/m02-review-template.md` records the human review.
  `tools/m02_check.py` verifies saved-code behavior only (five typed
  measurement lines, the cm→m relationship with a changed revised input, the
  card slice/conversion/upper-case contract, and repair of the logic defect),
  with timeout/output limits and symlink rejection.
- Twenty-one Python unit tests pass locally (M01's twelve plus nine M02
  tests covering independent variants, the floor-division defect, wrong
  types, unchanged revised input, non-termination, symlink rejection,
  review-contract/objective alignment, and the shipped reference portfolio;
  two further store-contract tests were added after the store-flow audit
  below, for twenty-three in total).
  Lesson snippet claims (precedence, floor division, float discrepancy,
  slices, conversions) were re-derived and checked against the interpreter.
- `nix flake check --offline --no-write-lock-file` passes on x86_64 (the
  check derivation runs the full Python suite in the pinned Python 3.14).
  `nix build .#umbra-course` and `.#materials` succeed offline; the built
  bundle carries a five-lesson manifest and fifteen grader keys, and the
  built materials contain all three M02 lessons, `assessment-m02.md`, and
  both checkers. The materials derivation now copies `assessment-m02.md`
  explicitly; new files must be git-tracked (`git add -N` suffices) for the
  flake to see them.
- Not done here: ARM64 runtime testing, independent academic review of the
  new prose/rubrics, and any learner or accessibility pilot. M02 has the
  same outstanding production gates as M01; the registry still pins 0.1.1
  and this remains a pilot. (A fresh five-lesson guest boot is recorded in
  the store-flow audit below.)

## Store-flow compatibility audit — 2026-12-21

Verified against UmbraStudio's current Electron course-store flow
(`crates/umbra-gui/src/studio_services.rs`, `electron_backend.rs`;
`crates/umbra-core/src/manifest.rs`):

- The store installs only approved-catalog entries, builds
  `<entry.flake>#umbra-course` (appended when the reference has no `#`),
  re-validates the built `manifest.json` (schema 1, ≤2 MiB, structural
  limits) with umbra-core's `validate_manifest`/`summarize`, requires the
  manifest id to match the catalog id, and registers the course only if
  `bin/microvm-run` exists and the id is GC-root-safe. Launch re-validates,
  treats sequential task completion as the lesson gate, and grading reads
  each task's key from inside the bundle by trimmed case-insensitive
  comparison. There is no custom-flake installation field in the current
  Electron UI (the README claim to that effect was stale and has been
  corrected).
- The built bundle (built with Studio's exact nix invocation,
  `.#umbra-course`, `--no-link --print-out-paths`) passes Studio's own
  `validate_manifest` and `summarize`: 5 lessons, 15 tasks, 18,352-byte
  manifest, `debian-lab` available, `bin/microvm-run` present, and all 15
  grader keys present and non-empty inside the bundle. The temporary Rust
  integration test used for this was removed afterwards; UmbraStudio's tree
  is unchanged. A grading simulation over all 15 keys (trimmed,
  case-insensitive) passes. `tests/test_store_contract.py` now pins this
  contract in-repo (23 Python tests pass in total).
- Launch path verified on x86_64/KVM: a fresh guest boots from the new
  bundle to the student autologin and Starship prompt, creates its
  per-lesson `student-home.img`, and inside the guest `/opt/course`
  contains all five lessons, both checkers, and `assessment-m02.md`;
  `m02_check.py` passes all nine checks against the shipped reference
  portfolio in-guest.
- Publishing completed after the audit above: this repository was committed
  and pushed as `f43bd40` ("Add M02 module and verify Studio store flow"), and
  the UmbraOS registry entry was updated to that commit (version `0.1.2-dev`,
  M01–M02 title/description) and pushed. Verified from the published refs
  exactly as Studio fetches them: `nix build github:UmbralCouncil/UmbraOS#course-registry
  --refresh` yields the new entry, and building its flake reference produces
  the identical store path as the local build (5 lessons, 15 tasks,
  `bin/microvm-run` present). This follow-up docs-only commit does not change
  the bundle, so the pin remains accurate. For local end-to-end store testing
  against unpublished work, set `UMBRA_COURSE_REGISTRY_FLAKE` to a flake whose
  `registry.json` entry for this course id carries a `flake` reference to
  this checkout.

## 0.1.2-dev M03 authoring — 2026-12-21

- Module M03 follows the M01/M02 pattern: three lessons (`py-m03-l01`
  boolean reasoning and decisions, `py-m03-l02` looping with purpose,
  `py-m03-l03` algorithms and debugging habits), six objectives, nine
  formative tasks with grader keys, an off-by-one exercise fixture
  (`exercises/m03_broken.py`: `range(1, 10)` sums to 45 where 1..10
  requires 55), worked solutions and a complete reference portfolio
  (`solutions/m03.md`, `solutions/m03_reference/`).
- `assessment-m03.md` defines ten independent artifacts mapped to all six
  objectives (exclusive-branch classifiers with a boundary-crossing
  revision, for/while summation pair, explicit-loop analyzers including an
  absent-needle boundary, the repaired endpoint exercise, decision table,
  loop trace, per-character trace, and a distinguishing test for the
  index-1 counting defect). `tools/m03_check.py` recomputes categories,
  sums, and match counts from printed lines only (11 checks); loop-choice
  justification, traces, and taxonomy remain human-reviewed via
  `review/m03-review-template.md`.
- Thirty-two Python unit tests pass locally (23 prior plus nine M03 tests:
  independent variants, boundary misclassification via `<=`, same-category
  revision, off-by-one sum, unrepaired fixture, skipped-first-character
  analyzer, non-terminating while bounded by timeout, review contract,
  manifest objectives, reference portfolio). Lesson claims (returned
  operands, range endpoints, counts) were re-derived against the
  interpreter.
- `nix flake check --offline --no-write-lock-file` passes on x86_64. The
  bundle built with Studio's nix invocation carries an 8-lesson /
  24-task manifest; Studio's own `validate_manifest`/`summarize` accept it
  (temporary Rust test, removed afterwards; UmbraStudio tree unchanged).
  Built materials contain all eight lessons, `assessment-m03.md`, and all
  three checkers. A fresh x86_64 guest boots from the new bundle, and
  inside the guest `m03_check.py` passes all 11 checks on the reference
  portfolio. ARM64 runtime testing, independent academic review, and
  learner/accessibility pilots remain outstanding, as for M01/M02.

- Publishing completed for M03 after the section above: committed and
  pushed as `fdda7dc`, UmbraOS registry updated to that commit and pushed;
  building the published registry entry's flake reference reproduces the
  identical store path as the local build (8 lessons, 24 tasks). This
  docs-only follow-up does not change the bundle, so the pin stays accurate.
