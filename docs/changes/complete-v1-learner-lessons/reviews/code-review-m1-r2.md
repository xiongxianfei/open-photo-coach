# Code Review M1 R2: Complete V1 Learner Lessons

## Result

- Skill: code-review
- Status: completed
- Artifacts changed: `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r2.md`, `docs/changes/complete-v1-learner-lessons/review-log.md`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`, `docs/changes/complete-v1-learner-lessons/change.yaml`, `docs/plan.md`
- Open blockers: none
- Next stage: review-resolution
- Review status: changes-requested
- Material findings: CR-M1-002
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r2.md`
- Review log: `docs/changes/complete-v1-learner-lessons/review-log.md`
- Review resolution: required
- Reviewed milestone: M1
- Milestone closeout: resolution-needed
- Remaining implementation milestones: M1, M2, M3, M4
- Required review-resolution: yes
- Finding IDs: CR-M1-002
- Verify readiness: not-claimed

## Review Inputs

- Diff/review surface: commit range `d44b876..88d2ae7`
- Tracked governing branch state: local `main` at `88d2ae7`
- Prior finding: CR-M1-001 in `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r1.md`
- Governing artifacts: `specs/complete-v1-learner-lessons.md`, `specs/complete-v1-learner-lessons.test.md`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`
- Validation evidence inspected: `python scripts/check_v1_lessons.py`, `python scripts/validate_all.py`

## Diff Summary

The rerun diff adds `tests/fixtures/complete-v1-lessons/invalid-broken-link/expected.json`.
The fixture is based on the valid fixture, mutates the weak-example image link to `../assets/generated/004-leading-lines/missing-before.png`, and requires `V1_BROKEN_LINK`.
The diff also updates plan and change metadata to route M1 back to code review.

## Prior Finding Reconciliation

| Finding | Status | Evidence |
|---|---|---|
| CR-M1-001 | resolved | `tests/fixtures/complete-v1-lessons/invalid-broken-link/expected.json` requires `V1_BROKEN_LINK`, and `python scripts/check_v1_lessons.py` passes with the fixture suite. |

## Findings

## Finding CR-M1-002

- Finding ID: CR-M1-002
- Severity: major
- Location: `docs/changes/complete-v1-learner-lessons/change.yaml:10`, `docs/changes/complete-v1-learner-lessons/change.yaml:19`, `docs/changes/complete-v1-learner-lessons/change.yaml:52`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md:67`
- Evidence: The active plan says M1 is `review-requested` and next stage is `code-review`, but `change.yaml` still says `current_stage: review-resolution` and `implementation.M1.status: resolution-needed`. The same change record also has `review.status: review-requested`, so the canonical lifecycle metadata is internally contradictory.
- Required outcome: Synchronize the change metadata and active plan so they agree on the same M1 state and next stage after CR-M1-001 resolution.
- Safe resolution path: Update `docs/changes/complete-v1-learner-lessons/change.yaml` so `current_stage`, `implementation.M1.status`, `implementation.M1.review`, and `explain_change.next_stage` match the active plan's rerun-code-review state, or update the active plan to match a true resolution-needed state if another finding is being recorded. Rerun `python scripts/validate_all.py` after the state-sync edit.
- needs-decision rationale: none

## Checklist Coverage

| Check | Result | Evidence |
|---|---|---|
| Spec alignment | pass | The broken-link fixture directly supports M1 validation requirements R30-R31 without expanding product scope. |
| Test coverage | pass | CR-M1-001 is resolved by a dedicated `invalid-broken-link` fixture requiring `V1_BROKEN_LINK`. |
| Edge cases | pass | The named broken-link edge case now has direct proof from the fixture and targeted validator. |
| Error handling | pass | The existing `V1_BROKEN_LINK` path reports the missing repository-relative path. |
| Architecture boundaries | pass | The fix remains local fixture and lifecycle metadata work. |
| Compatibility | concern | Lifecycle state is inconsistent between `docs/plans/...` and `change.yaml`, blocking clean milestone closeout. |
| Security/privacy | pass | No upload, secret, real-photo, backend, or external-service surface was added. |
| Derived artifact currency | concern | The plan and change metadata disagree about the current M1 state. |
| Unrelated changes | pass | The functional diff is limited to the broken-link fixture and lifecycle state updates. |
| Validation evidence | pass | `python scripts/check_v1_lessons.py` and `python scripts/validate_all.py` passed during review. |

## No-Finding Rationale

Not applicable.
The review found CR-M1-002.

## Residual Risks

None beyond the recorded lifecycle state-sync finding.

## Milestone Handoff

M1 remains open with state `resolution-needed`.
The next stage is `review-resolution` for CR-M1-002.
Do not proceed to M2 until the lifecycle state is synchronized and M1 passes rerun code-review.
