# Python: Foundations to Engineering — M01–M03 pilot

This public Course SDK bundle is the first eight lessons (M01–M03) of the
planned sixty-lesson course, not the complete program. The published registry
pins M01–M02 as a pilot (0.1.2-dev at f43bd40); M03 in this worktree is
unpublished until the registry pin is updated to include it. It has no prerequisite
course and requires no AI. It covers computational thinking, first Python
execution, values/types, expressions, text, decisions, loops and debugging,
with separately reviewed module
assessments. It adds no Studio
application code and is distributed independently from Studio's built-in Core.

## Build and install

On Linux with Nix flakes:

```sh
nix flake check
nix build .#umbra-course
```

In Studio, use the Course Store to refresh the approved registry and install
the Python pilot, then start it from Courses. Studio's store installs only
catalog entries, matched by course id, and re-validates the built bundle's
manifest before registering it; the UmbraOS registry currently pins 0.1.2-dev
(commit f43bd40). For local development testing against the real store flow,
point Studio at a local registry with `UMBRA_COURSE_REGISTRY_FLAKE` set to a
flake reference whose `registry.json` entry for
`python-foundations-to-engineering` has a `flake` reference to this checkout
(Studio appends `#umbra-course` when the reference has no `#`). See
VALIDATION.md for the verified install/launch checks. The first lesson's opening task points to its full
text inside /opt/course/lessons. Run commands inside the guest. You do not
need to install host Python.

Both x86_64-linux and aarch64-linux export their own architecture-correct guest
runner. The VM uses 2 GiB RAM, two virtual CPUs and a 2 GiB persistent student
home disk per lesson. Save files and run sync before leaving a lab; reset
discards its disk. KVM is required for normal Studio lab use. It runs an
unprivileged student account, without sudo, host shares or external interfaces.
The guest logs in to zsh with a Starship prompt; Studio's terminal supplies a
Nerd Font for the prompt symbols. Existing student home disks are preserved.
Immutable materials include text lessons, exercises, static hints and reviewed
solutions. The materials output can also be read outside the guest.

## Assessment limits

Studio schema-v1 compares short text answers; the six task flags are formative
practice only. The guest's narrow greeting checker checks real saved code, but
is not a secure grader. Academic completion requires the artifacts and human
review in assessment.md. The development build also includes an offline M01
code checker for saved assessment scripts, a worked reference set and an
objective review template. That checker verifies behavior only; it cannot
score the learner's plan, reasoning or independence. The platform has no automatic project submission or
rubric record. No credential or independently verified mastery is claimed by
finishing the Studio task list. Progress ranks/attempt limits are platform
behavior, not the pilot's academic grading policy. One hundred attempts is the
schema maximum; a facilitator must support further practice if it is reached.

Learner and native accessibility pilots are still required before declaring
this production-ready instruction. This release is a usable engineering pilot.
See VALIDATION.md for exactly which runtime and build checks were performed.
The [module authoring standard](docs/MODULE_AUTHORING_STANDARD.md) records the
content and platform signoffs required before M01 can become the production
reference for later modules.

## Development

Run python3 -m unittest discover -s tests -v. Tests exercise accepted and faulty
student scripts, lesson/answer alignment and intentional syntax failure. They
do not mistake a valid manifest for evidence that learning has occurred.

Source is provided under the MIT license. No password, account token, private
configuration or host filesystem data belongs in this repository.
