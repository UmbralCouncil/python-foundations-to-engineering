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
