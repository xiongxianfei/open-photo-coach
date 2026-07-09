# Code Review M1 R1: Complete V1 Learner Lessons

## Result

- Skill: code-review
- Status: completed
- Artifacts changed: `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r1.md`, `docs/changes/complete-v1-learner-lessons/review-log.md`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`, `docs/changes/complete-v1-learner-lessons/change.yaml`, `docs/plan.md`
- Open blockers: none
- Next stage: review-resolution
- Review status: changes-requested
- Material findings: CR-M1-001
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r1.md`
- Review log: `docs/changes/complete-v1-learner-lessons/review-log.md`
- Review resolution: required
- Reviewed milestone: M1
- Milestone closeout: resolution-needed
- Remaining implementation milestones: M1, M2, M3, M4
- Required review-resolution: yes
- Finding IDs: CR-M1-001
- Verify readiness: not-claimed

## Review Inputs

- Diff/review surface: commit `4a21eb5 M1: add V1 lesson completion validation`
- Tracked governing branch state: local `main` at `4a21eb5`
- Governing artifacts: `specs/complete-v1-learner-lessons.md`, `specs/complete-v1-learner-lessons.test.md`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`
- Architecture assessment: `docs/changes/complete-v1-learner-lessons/architecture-assessment.md`
- Validation evidence inspected: `python scripts/check_v1_lessons.py`, `python scripts/validate_all.py`, `python -m py_compile scripts/check_v1_lessons.py scripts/validate_all.py`

## Diff Summary

M1 adds `scripts/check_v1_lessons.py`, wires it into `scripts/validate_all.py`, adds a valid V1 completion fixture plus mutation-based invalid fixture cases, and records lifecycle artifacts for the complete V1 learner lesson initiative.
The validator stages real-repository checks so lessons 004-010 can remain draft shells until later milestones, while fixture cases prove the completion contract before content expansion begins.

## Findings

## Finding CR-M1-001

- Finding ID: CR-M1-001
- Severity: major
- Location: `tests/fixtures/complete-v1-lessons/`; `scripts/check_v1_lessons.py:146`
- Evidence: The approved plan requires M1 negative checks for broken links, and the active test spec T1 expects broken local links to fail with lesson IDs and Markdown paths. The implementation contains `V1_BROKEN_LINK` logic in `validate_markdown_links`, but `rg -n "broken|V1_BROKEN_LINK|BROKEN_LINK" tests/fixtures/complete-v1-lessons scripts/check_v1_lessons.py specs/complete-v1-learner-lessons.test.md docs/plans/2026-07-09-complete-v1-learner-lessons.md` shows no broken-link fixture under `tests/fixtures/complete-v1-lessons`; only the code path and governing artifact requirements are present.
- Required outcome: Add direct negative proof that `scripts/check_v1_lessons.py` rejects a completed V1 learner page with a broken local Markdown link, and ensure the targeted V1 validator and aggregate validation pass afterward.
- Safe resolution path: Add an `invalid-broken-link` fixture case based on the valid fixture, mutate one learner-page image or Markdown link to a missing repository-relative path, require expected code `V1_BROKEN_LINK`, then rerun `python scripts/check_v1_lessons.py` and `python scripts/validate_all.py`.
- needs-decision rationale: none

## Checklist Coverage

| Check | Result | Evidence |
|---|---|---|
| Spec alignment | concern | M1 implements the requested validator and most required fixture cases, but the broken-link negative proof required by plan/test spec is missing. |
| Test coverage | concern | Fixture coverage exists for shells, missing learner page, missing content file, missing generated pair, missing annotated PNG, missing prompt reference, missing prompt fields, overlay text equivalent, review gate, uncaveated device behavior, forbidden surface, and oversized asset; broken-link proof is absent. |
| Edge cases | concern | Named M1 edge case for broken local links lacks direct proof. |
| Error handling | pass | Validator accumulates stable error codes and reports lesson/path context for inspected failure paths. |
| Architecture boundaries | pass | Change stays in repository-local content validation and does not add runtime, persistence, upload, or external integration boundaries. |
| Compatibility | pass | Existing validators remain wired through `validate_all.py`; lessons 001-003 are still guarded by existing seed validation. |
| Security/privacy | pass | Scope checks reject upload, critique, real-photo, and professional-camera path surfaces; no secrets or credentials are introduced. |
| Derived artifact currency | pass | Plan, change metadata, test spec, and review log are present in tracked state for this milestone. |
| Unrelated changes | pass | Diff is scoped to lifecycle artifacts, M1 validator, aggregate validation wiring, and M1 fixtures. |
| Validation evidence | concern | `python scripts/check_v1_lessons.py` and `python scripts/validate_all.py` pass, but they do not prove the missing broken-link fixture obligation. |

## No-Finding Rationale

Not applicable.
The review found CR-M1-001.

## Residual Risks

The validator uses fixture mutation declarations, which are efficient but make fixture behavior less inspectable than fully materialized invalid fixture directories.
That is acceptable for M1 if every named negative case has a direct fixture declaration and expected error code.

## Milestone Handoff

M1 remains open with state `resolution-needed`.
The next stage is `review-resolution` for CR-M1-001.
Do not proceed to M2 until the finding is resolved and M1 returns to code-review.
