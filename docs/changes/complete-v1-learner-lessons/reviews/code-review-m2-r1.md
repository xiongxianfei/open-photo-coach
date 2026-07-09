# Code Review M2 R1: Complete V1 Learner Lessons

## Result

- Skill: code-review
- Status: completed
- Artifacts changed: `docs/changes/complete-v1-learner-lessons/reviews/code-review-m2-r1.md`, `docs/changes/complete-v1-learner-lessons/review-log.md`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`, `docs/changes/complete-v1-learner-lessons/change.yaml`, `docs/plan.md`
- Open blockers: none
- Next stage: review-resolution
- Review status: changes-requested
- Material findings: CR-M2-001
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/complete-v1-learner-lessons/reviews/code-review-m2-r1.md`
- Review log: `docs/changes/complete-v1-learner-lessons/review-log.md`
- Review resolution: required
- Reviewed milestone: M2
- Milestone closeout: resolution-needed
- Remaining implementation milestones: M2, M3, M4
- Required review-resolution: yes
- Finding IDs: CR-M2-001
- Verify readiness: not-claimed

## Review Inputs

- Diff/review surface: commit `223a01b M2: complete composition structure lessons`
- Tracked governing branch state: local `main` at `223a01b`
- Governing artifacts: `specs/complete-v1-learner-lessons.md`, `specs/complete-v1-learner-lessons.test.md`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`
- Architecture assessment: `docs/changes/complete-v1-learner-lessons/architecture-assessment.md`
- Validation evidence inspected: `python scripts/check_v1_lessons.py`, `python scripts/validate_lessons.py`, `python scripts/check_asset_manifest.py`, `python scripts/check_alt_text.py`, `python scripts/optimize_images.py --check`, `python scripts/validate_all.py`
- Manual evidence inspected: generated base-image contact sheet at `/tmp/review-m2-base.png`, annotated PNG contact sheet at `/tmp/review-m2-overlays.png`, and direct visual inspection of `assets/overlays/004-leading-lines/leading-lines-annotated.png`

## Diff Summary

M2 adds completed learner-facing pages for lessons 004-007, generated weak/improved base images, deterministic annotated PNGs, prompt records, completed content-model source files, asset-manifest metadata, and lifecycle handoff updates.
The work stays within the documentation-only content and asset surfaces identified by the plan.

## Findings

## Finding CR-M2-001

- Finding ID: CR-M2-001
- Severity: major
- Location: `assets/overlays/004-leading-lines/leading-lines-annotated.png`; `learn/004-leading-lines.md:29`; `assets/manifests/assets.yaml:270`; `content/lessons/004-leading-lines/annotations.yaml:10`
- Evidence: The lesson tells the learner to look for “blue reference lines following the walkway structure,” the overlay metadata says the annotated image “highlights the walkway and railing structure,” and the annotation source says it should “show the walkway structure that guides attention toward it.” Direct visual inspection of `assets/overlays/004-leading-lines/leading-lines-annotated.png` shows a single horizontal blue line across the subject area rather than lines following the converging walkway or railing geometry. This makes the annotated explanation inaccurate for the leading-lines concept required by R9 and the semantic annotation expectations in R21-R22.
- Required outcome: Replace or regenerate the 004 annotated PNG so the visible blue guide marks follow the actual converging walkway, railing, or path structure toward the subject, and keep the lesson text, manifest text equivalent, and annotations metadata truthful.
- Safe resolution path: Redraw `assets/overlays/004-leading-lines/leading-lines-annotated.png` with sparse diagonal guide lines or equivalent structure marks that trace the visible leading lines toward the subject; update metadata only if the teaching explanation changes; rerun `python scripts/check_v1_lessons.py`, `python scripts/check_asset_manifest.py`, `python scripts/check_alt_text.py`, `python scripts/optimize_images.py --check`, and `python scripts/validate_all.py`; visually inspect the revised overlay at normal review size.
- needs-decision rationale: none

## Checklist Coverage

| Check | Result | Evidence |
|---|---|---|
| Spec alignment | concern | Lesson pages and metadata cover M2 requirements R1-R12, R17-R29, R31-R33, and R35 structurally, but the lesson 004 annotated PNG does not visually match R9 and R21-R22. |
| Test coverage | pass | Reviewer-rerun commands `check_v1_lessons.py`, `validate_lessons.py`, `check_asset_manifest.py`, `check_alt_text.py`, `optimize_images.py --check`, and `validate_all.py` all passed; the remaining issue is visual/manual quality, which the test spec assigns to MQA1/MQA2. |
| Edge cases | concern | EC7 is partly covered by labels/text equivalents, but CR-M2-001 shows a semantic annotation accuracy failure that automation does not catch. |
| Error handling | pass | No runtime or error-handling code changed; validators still report completion and metadata failures locally. |
| Architecture boundaries | pass | Diff remains within learner Markdown, lesson source, generated assets, overlays, manifest metadata, and lifecycle docs. |
| Compatibility | pass | Existing lessons 001-003 are not modified; M2 content uses existing paths and manifest shape. |
| Security/privacy | pass | No upload, backend, critique, real-phone sample, professional-camera module, secrets, or external credentials are introduced. |
| Derived artifact currency | concern | Prompt records, manifest metadata, and lesson text are present, but one derived annotated PNG is semantically out of sync with its own text equivalent and teaching point. |
| Unrelated changes | pass | The reviewed diff is scoped to M2 composition lessons and lifecycle handoff artifacts. |
| Validation evidence | pass | The named validation commands pass and are relevant for structural completeness, link integrity, prompt traceability, metadata, alt text, and image size. |

## No-Finding Rationale

Not applicable.
The review found CR-M2-001.

## Residual Risks

The other generated examples and overlays passed direct visual inspection at review-contact-sheet scale, but generated-image quality remains partly manual.
Later M3/M4 reviews should continue inspecting annotated PNGs visually because current validators cannot prove that guide marks follow the intended photographic structure.

## Milestone Handoff

M2 remains open with state `resolution-needed`.
The next stage is `review-resolution` for CR-M2-001.
Do not proceed to M3 until the finding is resolved and M2 returns to code-review.
