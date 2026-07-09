# Complete V1 Learner Lessons Plan

## Status

- Status: done
- Plan lifecycle state: done
- Terminal disposition: pr-opened

## Purpose / big picture

This plan sequences the accepted V1 lesson-completion initiative into reviewable batches.
It keeps validation, composition lessons, light lessons, background/lens-choice work, and final lifecycle closeout separate so generated assets, annotations, accessibility text, and lesson quality can be reviewed without one oversized implementation batch.

## Source artifacts

- Proposal: `docs/proposals/2026-07-09-complete-v1-learner-lessons.md`
- Proposal review: `docs/changes/complete-v1-learner-lessons/reviews/proposal-review-r1.md`
- Spec: `specs/complete-v1-learner-lessons.md`
- Spec review: `docs/changes/complete-v1-learner-lessons/reviews/spec-review-r1.md`
- Architecture: `docs/changes/complete-v1-learner-lessons/architecture-assessment.md` (`architecture-not-required`)
- Test spec: `specs/complete-v1-learner-lessons.test.md`

## Context and orientation

The repository is documentation-only.
The first three learner lessons are complete and available under `learn/`.
Lessons 004-010 exist as content-model shells under `content/lessons/`, but they are not complete learner-facing lessons yet.

The implementation will use existing repository surfaces:

- `learn/` for learner-facing Markdown pages;
- `content/lessons/<lesson-id>/` for lesson source files and prompt files;
- `assets/generated/<lesson-id>/` for selected generated base images;
- `assets/overlays/<lesson-id>/` for deterministic annotated PNGs;
- `assets/manifests/assets.yaml` for asset and overlay metadata;
- `scripts/` for validation.

Generated base images should be created manually with stored prompts.
Teaching marks should be added after generation as deterministic annotated PNGs.
No app runtime, backend, upload flow, AI critique, real-photo sample library, professional-camera module, or image-generation automation is in scope.

## Non-goals

- Build a mobile app, website, static site, backend, upload flow, or custom renderer.
- Add user photo upload, AI critique, face analysis, public sharing, or personalized review.
- Store real phone sample photos.
- Add professional-camera modules or production workflow content.
- Teach exact camera physics with generated images.
- Add operational translations.
- Change licensing or governance.
- Automate image generation in CI or require external image-generation credentials.

## Requirements covered

| Requirement | Milestone |
|---|---|
| R1, R2, R3, R30, R31, R32, R33 | M1 |
| R4, R5, R6, R7, R8, R17, R18, R19, R20, R21, R22, R23, R28, R29 | M1 |
| R9, R10, R11, R12, R24, R25, R26, R27 | M2 |
| R13, R14, R16, R24, R25, R26, R27 | M3 |
| R15, R16, R24, R25, R26, R27, R34 | M4 |
| R1-R35 | M5 |

## Current Handoff Summary

- Current milestone: M5. Lifecycle Closeout
- Current milestone state: closed
- Last reviewed milestone: M5
- Review status: final holistic code-review r1 clean-with-notes
- Remaining in-scope implementation milestones: none
- Remaining completion gates after implementation milestones: none
- Next stage: none
- Final closeout readiness: complete
- Reason final closeout is or is not ready: PR handoff opened https://github.com/xiongxianfei/open-photo-coach/pull/2; hosted CI is pending or not observed at handoff.

## Milestones

### M1. Completion Contract and Validation Foundation

- Milestone state: closed
- Goal: Add or update validation so the repository can distinguish V1 lesson shells from completed learner lessons.
- Requirements: R1-R8, R17-R23, R28-R33
- Files/components likely touched:
  - `scripts/check_seed_lessons.py` or a new V1 completion validator
  - `scripts/validate_all.py`
  - `scripts/check_asset_manifest.py`
  - `scripts/check_alt_text.py`
  - `tests/fixtures/` if fixture coverage is needed
  - `assets/manifests/assets.yaml`
- Tests to add/update:
  - Valid completed lesson fixture or real V1 completion checks.
  - Negative checks for shell copy, missing learner page, missing generated pair, missing annotated PNG, missing prompt reference, missing overlay text equivalent, broken links, oversized assets, and forbidden surfaces.
- Implementation steps:
  - Define completed-lesson coverage for lessons 004-010.
  - Add validation for the complete V1 learning loop.
  - Add validation for generated asset pair and annotated PNG presence.
  - Keep existing validation for lessons 001-003 passing.
  - Add fixture or direct negative proof for key completion failures.
- Validation commands:
  - `python scripts/validate_all.py`
  - Any new targeted validator command introduced by this milestone.
- Expected observable result: the repository can fail incomplete lessons 004-010 before lesson content is generated.
- Risks:
  - Validation may overfit to exact copy instead of required lesson structure.
  - Recovery: validate stable headings, metadata, links, and manifest references rather than full prose.

### M2. Composition Structure Lessons

- Milestone state: closed
- Goal: Complete lessons 004-007 with generated examples, annotated PNGs, phone actions, drills, rubrics, common mistakes, prompts, and metadata.
- Requirements: R1-R12, R17-R29, R31-R33, R35
- Lessons:
  - `004-leading-lines`
  - `005-foreground-depth`
  - `006-framing-within-a-frame`
  - `007-negative-space`
- Files/components likely touched:
  - `learn/004-leading-lines.md`
  - `learn/005-foreground-depth.md`
  - `learn/006-framing-within-a-frame.md`
  - `learn/007-negative-space.md`
  - `content/lessons/004-leading-lines/`
  - `content/lessons/005-foreground-depth/`
  - `content/lessons/006-framing-within-a-frame/`
  - `content/lessons/007-negative-space/`
  - `assets/generated/004-leading-lines/`
  - `assets/generated/005-foreground-depth/`
  - `assets/generated/006-framing-within-a-frame/`
  - `assets/generated/007-negative-space/`
  - `assets/overlays/004-leading-lines/`
  - `assets/overlays/005-foreground-depth/`
  - `assets/overlays/006-framing-within-a-frame/`
  - `assets/overlays/007-negative-space/`
  - `assets/manifests/assets.yaml`
- Tests to add/update:
  - V1 completion validator coverage for lessons 004-007.
  - Asset manifest and alt-text validation for new assets and overlays.
- Implementation steps:
  - Draft prompts for weak and improved base examples.
  - Generate and select high-quality educational images.
  - Add deterministic annotated PNGs with sparse semantic marks.
  - Complete learner-facing pages and content-model files.
  - Update asset manifest and prompt references.
  - Record review statuses and text equivalents.
- Validation commands:
  - `python scripts/validate_all.py`
  - New targeted V1 completion validator command.
- Validation evidence:
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_lessons.py` passed.
  - `python scripts/check_asset_manifest.py` passed.
  - `python scripts/check_alt_text.py` passed.
  - `python scripts/optimize_images.py --check` passed.
  - `python scripts/validate_all.py` passed.
- Review findings:
  - CR-M2-001: `assets/overlays/004-leading-lines/leading-lines-annotated.png` uses a horizontal blue line instead of guide marks following the converging leading-line structure described by the lesson and metadata.
- Review resolutions:
  - CR-M2-001 resolved pending rereview by redrawing `assets/overlays/004-leading-lines/leading-lines-annotated.png` with sparse diagonal guide marks following the visible railing and walkway structure toward the subject.
- Review closeout:
  - Code-review M2 R2 recorded `clean-with-notes`; CR-M2-001 is resolved and M2 is closed.
- Expected observable result: learners can complete the four composition structure lessons using examples, annotations, and private practice.
- Risks:
  - Generated images may look attractive but not teach one clear instructional variable.
  - Recovery: regenerate images or simplify lesson examples before review.

### M3. Light Judgment Lessons

- Milestone state: closed
- Goal: Complete lessons 008-009 with generated examples and caveated visual-judgment guidance.
- Requirements: R1-R8, R13, R14, R16-R29, R31-R33, R35
- Lessons:
  - `008-light-direction`
  - `009-golden-hour-harsh-light`
- Files/components likely touched:
  - `learn/008-light-direction.md`
  - `learn/009-golden-hour-harsh-light.md`
  - `content/lessons/008-light-direction/`
  - `content/lessons/009-golden-hour-harsh-light/`
  - `assets/generated/008-light-direction/`
  - `assets/generated/009-golden-hour-harsh-light/`
  - `assets/overlays/008-light-direction/`
  - `assets/overlays/009-golden-hour-harsh-light/`
  - `assets/manifests/assets.yaml`
- Tests to add/update:
  - Completion coverage for lessons 008-009.
  - Caveat detection or manual-review checklist coverage for generated light/device-behavior boundaries.
- Implementation steps:
  - Generate examples that show broad visual light effects without claiming exact phone behavior.
  - Add annotations for light direction, shadow, highlight, or subject separation.
  - Add caveats where generated examples touch device-dependent behavior.
  - Complete lesson pages, content files, prompts, rubrics, and metadata.
- Validation commands:
  - `python scripts/validate_all.py`
  - New targeted V1 completion validator command.
- Validation evidence:
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_lessons.py` passed.
  - `python scripts/check_asset_manifest.py` passed.
  - `python scripts/check_alt_text.py` passed.
  - `python scripts/optimize_images.py --check` passed.
  - `python scripts/validate_all.py` passed.
- Implementation notes:
  - Lessons 008 and 009 now include explicit generated-image caveats that generated examples teach broad visual judgment, not exact camera physics or real phone camera behavior.
  - Annotated PNGs use deterministic post-generation marks for side light and low warm light.
- Review closeout:
  - Code-review M3 R1 recorded `clean-with-notes`; M3 is closed.
- Expected observable result: learners can make practical light-direction and time-of-day choices without being misled about phone camera physics.
- Risks:
  - Light examples may imply HDR, exposure stacking, flare, or sensor behavior.
  - Recovery: revise copy with caveats, regenerate examples, or narrow the lesson to visible composition/light judgment.

### M4. Background/Lens Choice and Consistency Pass

- Milestone state: closed
- Goal: Complete lesson 010 and align lessons 001-010 for consistent learner-facing structure.
- Requirements: R1-R8, R15-R29, R31-R35
- Lessons:
  - `010-background-cleanup-lens-choice`
  - consistency pass for `001-clean-lens-focus-exposure` through `009-golden-hour-harsh-light`
- Files/components likely touched:
  - `learn/010-background-cleanup-lens-choice.md`
  - `content/lessons/010-background-cleanup-lens-choice/`
  - `assets/generated/010-background-cleanup-lens-choice/`
  - `assets/overlays/010-background-cleanup-lens-choice/`
  - `assets/manifests/assets.yaml`
  - existing learner pages and content files only for narrow consistency edits
- Tests to add/update:
  - Completion coverage for lesson 010.
  - Regression coverage that lessons 001-003 remain complete.
  - Link and manifest checks across all ten learner pages.
- Implementation steps:
  - Generate weak and improved examples for background cleanup and phone lens choice.
  - Add annotations for subject separation, background distractions, and lens-choice tradeoff.
  - Add device-behavior caveats where lens behavior could be misunderstood.
  - Complete lesson 010 learner and content files.
  - Align all ten lessons for heading structure, terminology, and annotation conventions.
- Validation commands:
  - `python scripts/validate_all.py`
  - New targeted V1 completion validator command.
- Validation evidence:
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_lessons.py` passed.
  - `python scripts/check_asset_manifest.py` passed.
  - `python scripts/check_alt_text.py` passed.
  - `python scripts/optimize_images.py --check` passed.
  - `python scripts/validate_all.py` passed.
- Implementation notes:
  - Lesson 010 now includes a learner-facing page, content-model source files, generated weak/improved image pair, deterministic annotated PNG comparison, prompt files, asset-manifest entries, phone action, drill, rubric, common mistakes, and device-behavior caveats.
  - The consistency pass updates `learn/README.md` and `README.md` so learners can find all ten V1 phone foundations lessons.
  - The annotated PNG uses post-generation marks: red distraction markers, yellow subject markers, and a blue tighter-frame cue for stepping closer or trying a 2x phone lens.
- Review closeout:
  - Code-review M4 R1 recorded `clean-with-notes`; M4 is closed.
- Expected observable result: the V1 learner path is complete and consistent from lesson 001 through lesson 010.
- Risks:
  - Consistency edits could regress complete starter lessons.
  - Recovery: keep edits narrowly scoped and rely on seed lesson and V1 completion validation.

### M5. Lifecycle Closeout

- Lifecycle gate state: closed
- Goal: Prepare the completed V1 lesson set for final review, rationale, verification, and PR handoff.
- Requirements: R1-R35
- Files/components likely touched:
  - `docs/changes/complete-v1-learner-lessons/explain-change.md`
  - `docs/changes/complete-v1-learner-lessons/verify-report.md`
  - `docs/changes/complete-v1-learner-lessons/change.yaml`
  - `docs/plans/2026-07-09-complete-v1-learner-lessons.md`
  - `docs/plan.md`
- Tests to add/update:
  - No new implementation tests unless final review finds gaps.
- Implementation steps:
  - Record change rationale after final code review.
  - Run final verification.
  - Update plan lifecycle state and change metadata.
  - Prepare PR handoff after verify passes.
- Review evidence:
  - Final holistic code-review R1 recorded `clean-with-notes`; no material findings remain.
- Explain-change evidence:
  - `docs/changes/complete-v1-learner-lessons/explain-change.md` updated for the full final reviewed diff.
- Verify evidence:
  - `docs/changes/complete-v1-learner-lessons/verify-report.md` recorded branch-ready local verification.
  - Hosted CI was not observed during local verification.
- PR evidence:
  - PR opened: https://github.com/xiongxianfei/open-photo-coach/pull/2
  - Branch: `complete-v1-learner-lessons`
  - Base: `main`
  - Hosted CI status at handoff: pending or not observed.
- Validation commands:
  - `python scripts/validate_all.py`
  - Any targeted validators added by M1-M4.
- Expected observable result: branch is ready for PR handoff only after implementation, review, rationale, and verify gates complete.
- Risks:
  - Closeout could mask an open implementation milestone.
  - Recovery: keep Current Handoff Summary authoritative and block final closeout until M1-M4 are closed.

## Validation plan

| Command or check | Purpose |
|---|---|
| `python scripts/validate_all.py` | Broad repository validation and existing CI-equivalent smoke check. |
| New V1 completion validator | Prove lessons 004-010 are complete and not merely schema-valid shells. |
| `python scripts/check_asset_manifest.py` | Validate generated asset metadata, prompt references, labels, source type, license notes, and size limits. |
| `python scripts/check_alt_text.py` | Validate educational alt text and overlay text equivalents. |
| `python scripts/validate_lessons.py` | Validate lesson metadata, curriculum references, device profiles, and translation-ready fields. |
| `python scripts/check_seed_lessons.py` | Guard lessons 001-003 against regression during the consistency pass. |
| Manual teaching review evidence | Confirm generated examples teach one visual decision and avoid misleading device-behavior claims. |
| Manual accessibility/provenance review evidence | Confirm annotation readability, prompt traceability, generated labels, alt text, text equivalents, and license notes. |

## Risks and recovery

- Risk: generated images do not isolate the intended instructional variable.
  - Recovery: regenerate the image pair or simplify the lesson example before annotation.
- Risk: annotation PNGs become too busy.
  - Recovery: reduce marks to one to three teaching elements and move detail to Markdown.
- Risk: light and lens lessons imply exact phone camera behavior.
  - Recovery: add caveats, narrow claims, or defer the topic to future real-phone samples.
- Risk: repository size grows too quickly.
  - Recovery: keep only selected final assets and enforce the configured per-file size limit.
- Risk: validation becomes brittle or copy-specific.
  - Recovery: validate durable structure, links, metadata, and manifest references rather than exact prose.
- Risk: starter lessons regress during consistency edits.
  - Recovery: rely on seed lesson validation and keep consistency edits narrow.

## Dependencies

- Proposal accepted and proposal-review approved.
- Spec approved and spec-review approved.
- Architecture assessment recorded as `architecture-not-required`.
- Test spec and test-spec-review are complete before implementation begins.
- Image generation remains manual; no API keys or automation are required.

## Progress

- 2026-07-09: Accepted proposal recorded.
- 2026-07-09: Proposal review approved with no material findings.
- 2026-07-09: Spec authored and approved by spec-review.
- 2026-07-09: Architecture assessment recorded as not required.
- 2026-07-09: Plan drafted and approved by plan-review r1.
- 2026-07-09: Test spec authored and approved by test-spec-review r1.
- 2026-07-09: M1 implementation started.
- 2026-07-09: M1 validator and fixture proof implemented; milestone moved to review-requested.
- 2026-07-09: M1 code-review r1 requested changes for CR-M1-001, missing direct broken-link negative proof.
- 2026-07-09: CR-M1-001 resolution added invalid broken-link fixture proof and returned M1 to review-requested.
- 2026-07-09: M1 code-review r2 confirmed CR-M1-001 resolved and requested CR-M1-002 lifecycle metadata state sync.
- 2026-07-09: CR-M1-002 resolution synchronized lifecycle metadata and returned M1 to review-requested.
- 2026-07-09: M1 code-review r3 closed M1 with no material findings.

## Decision log

| Date | Decision | Reason | Alternatives rejected |
|---|---|---|---|
| 2026-07-09 | Split implementation into validation, composition, light, background/lens, and closeout milestones. | The work spans content, assets, annotations, metadata, and validation; smaller batches reduce review risk. | One large implementation batch and seven separate plans. |
| 2026-07-09 | Put validation foundation before lesson generation. | Tests should prove shell-vs-complete behavior before content work relies on it. | Generating all lessons before strengthening validation. |
| 2026-07-09 | Record architecture-not-required. | The change extends existing content and asset surfaces without new runtime, persistence, privacy, or external integration boundaries. | Creating a full architecture artifact for unchanged boundaries. |

## Surprises and discoveries

- M1 needed staged real-repository validation: lessons 004-010 are still draft shells, so the validator proves the completion contract with fixtures now and enforces full completion against real lessons as they become learner-facing or reviewed in M2-M4.

## Validation notes

- 2026-07-09: `python scripts/validate_all.py` passed after proposal, review, spec, and architecture-assessment artifacts were added.
- 2026-07-09: `python scripts/check_v1_lessons.py` failed before implementation because the planned M1 validator did not exist.
- 2026-07-09: `python scripts/check_v1_lessons.py` passed after M1 implementation.
- 2026-07-09: `python scripts/validate_lessons.py` passed after M1 implementation.
- 2026-07-09: `python scripts/check_asset_manifest.py` passed after M1 implementation.
- 2026-07-09: `python scripts/check_alt_text.py` passed after M1 implementation.
- 2026-07-09: `python scripts/optimize_images.py --check` passed after M1 implementation.
- 2026-07-09: `python scripts/validate_repo_health.py` passed after M1 implementation.
- 2026-07-09: `python scripts/validate_all.py` passed after M1 implementation with the V1 completion validator included.
- 2026-07-09: M1 code-review r1 reran `python scripts/check_v1_lessons.py`, `python scripts/validate_all.py`, and `python -m py_compile scripts/check_v1_lessons.py scripts/validate_all.py`; the commands passed, but review found the broken-link negative proof gap CR-M1-001.
- 2026-07-09: `python scripts/check_v1_lessons.py` passed after CR-M1-001 resolution.
- 2026-07-09: `python scripts/validate_all.py` passed after CR-M1-001 resolution.
- 2026-07-09: M1 code-review r2 reran `python scripts/check_v1_lessons.py` and `python scripts/validate_all.py`; both passed.
- 2026-07-09: `python scripts/validate_all.py` passed after CR-M1-002 lifecycle state sync.
- 2026-07-09: M1 code-review r3 reran `python scripts/check_v1_lessons.py` and `python scripts/validate_all.py`; both passed.

## Outcome and retrospective

- Not yet started.

## Readiness

- See `Current Handoff Summary`.
- Ready for implementation milestone M2.
- Not ready for verify or PR until implementation milestones and downstream review gates complete.
