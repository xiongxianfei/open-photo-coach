# Change Rationale: Complete V1 Learner Lessons

## Summary

This change is implementing the accepted V1 lesson-completion initiative in milestones.
M1 adds the validation foundation that distinguishes schema-valid lesson shells from completed V1 learner lessons before lessons 004-010 are expanded with generated assets and annotated explanations.

This artifact currently records M1 only.
Later milestones will extend it with lesson content, images, overlays, prompts, metadata, and review evidence.

## M1 Problem

Lessons 004-010 currently exist as draft content-model shells.
The project needed validation that can prove when those lessons become learner-ready, and that can reject the common failure modes before image and lesson production begins.

M1 intentionally does not complete lessons 004-010.
It creates the contract and fixture proof that later milestones must satisfy.

## M1 Decision Trail

| Decision source | Decision | Implementation impact |
| --- | --- | --- |
| Spec R30-R31 | Validation must distinguish shells from completed V1 learner lessons and reject missing completion surfaces. | Added `scripts/check_v1_lessons.py` with staged real-repo checks and fixture-backed negative proof. |
| Test spec CMD1 | `python scripts/check_v1_lessons.py` is the planned M1 validator. | Implemented the command and wired it into `scripts/validate_all.py`. |
| Plan M1 | Validation foundation comes before composition, light, and background/lens lesson batches. | Real draft lessons may remain pending, but completed candidates must satisfy the full contract. |
| Scope boundaries | No app, backend, upload, real-photo sample library, professional-camera module, or image-generation automation. | The validator scans forbidden surfaces and uses local fixtures only. |

## M1 Diff Rationale

| Area / files | Change | Reason | Evidence |
| --- | --- | --- | --- |
| `scripts/check_v1_lessons.py` | Added V1 completion-contract validation. | Prove learner pages, content-model alignment, generated weak/improved pairs, prompt fields, annotated PNGs, overlay text equivalents, review gates, caveats, links, size limits, and forbidden surfaces. | `python scripts/check_v1_lessons.py` |
| `tests/fixtures/complete-v1-lessons/*` | Added a valid mini lesson plus mutation-based negative fixture declarations. | Provide direct negative proof for shell copy, missing learner page, missing content file, missing generated pair, missing annotated PNG, missing prompt, missing prompt fields, missing overlay text, missing review gates, uncaveated device behavior, forbidden surfaces, and oversized assets. | `python scripts/check_v1_lessons.py` |
| `scripts/validate_all.py` | Added the V1 completion validator to the aggregate command. | Keep `python scripts/validate_all.py` as the broad local reviewer command required by the spec. | `python scripts/validate_all.py` |
| `docs/plans/2026-07-09-complete-v1-learner-lessons.md` and `docs/plan.md` | Updated lifecycle state for M1 implementation and code-review handoff. | Keep the active plan authoritative for current milestone state. | Plan state and validation notes. |
| `docs/changes/complete-v1-learner-lessons/change.yaml` | Added change-local metadata for the active implementation. | Preserve workflow state, validation evidence, and pending review status. | This artifact. |

## M1 Validation Evidence

The following commands passed after M1 implementation:

```sh
python scripts/check_v1_lessons.py
python scripts/validate_lessons.py
python scripts/check_asset_manifest.py
python scripts/check_alt_text.py
python scripts/optimize_images.py --check
python scripts/validate_repo_health.py
python scripts/validate_all.py
```

The first attempted M1 command failed before implementation because `scripts/check_v1_lessons.py` did not exist yet.
That provided the expected proof that the planned validator was missing before the milestone implemented it.

## Scope Control

M1 preserves these boundaries:

- no learner content expansion for lessons 004-010 yet;
- no generated image production;
- no annotated PNG production for lessons 004-010;
- no app, site renderer, backend, upload flow, critique workflow, real-photo sample library, professional-camera module, or image-generation automation;
- no claim that current lessons 004-010 are complete.

## Current Handoff

M1 is ready for `code-review`.
This artifact does not claim code-review approval, final verification, branch readiness, PR readiness, or final closeout.
