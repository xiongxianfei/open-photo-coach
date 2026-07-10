# Add Foundation-Extension Lessons Plan

## Status

- Status: active
- Plan lifecycle state: active
- Terminal disposition: not-applicable

## Purpose / big picture

This plan sequences the accepted V1.1 Foundation Extension initiative into reviewable batches.

It keeps validation, high-certainty visual lessons, timing/motion/editing caveat-heavy lessons, color/design work, and lifecycle closeout separate so lesson quality, generated assets, annotations, accessibility text, and device-behavior boundaries can be reviewed without one oversized implementation batch.

## Source artifacts

- Proposal: `docs/proposals/2026-07-09-add-foundation-extension-lessons.md`
- Proposal review: `docs/changes/add-foundation-extension-lessons/reviews/proposal-review-r2.md`
- Spec: `specs/add-foundation-extension-lessons.md`
- Spec review: `docs/changes/add-foundation-extension-lessons/reviews/spec-review-r1.md`
- Architecture: `docs/changes/add-foundation-extension-lessons/architecture-assessment.md` (`architecture-not-required`)
- Test spec: `specs/add-foundation-extension-lessons.test.md`

## Context and orientation

The repository is documentation-only.

The first ten phone foundations lessons are complete.

The implementation will add V1.1 Foundation Extensions after those lessons using existing repository surfaces:

- `learn/` for learner-facing Markdown pages;
- `learn/README.md` for the canonical learner curriculum map;
- `content/lessons/<lesson-id>/` for lesson source files and prompt files;
- `assets/generated/<lesson-id>/` for selected generated educational examples;
- `assets/overlays/<lesson-id>/` for deterministic annotated PNGs where useful;
- `assets/manifests/assets.yaml` for asset and overlay metadata;
- `scripts/` for validation.

Generated examples should be created manually with stored prompts.

Teaching marks should be added after generation as deterministic annotated PNGs only where they clarify the visual decision.

No app runtime, backend, upload flow, AI critique, real-phone sample library, professional-camera module, use-case guide, or image-generation automation is in scope.

## Non-goals

- Build a website, app, static renderer, backend, dashboard, account system, or upload flow.
- Add AI critique, face analysis, public submissions, private photo storage, or learner-photo review.
- Create a real-phone sample library.
- Teach exact device behavior with generated images.
- Add professional-camera, manual exposure, RAW, flash, studio-lighting, lens-buying, or camera-system lessons.
- Add genre-specific use-case guides.
- Create operational translations.
- Change licensing, governance, contribution policy, or release policy.

## Requirements covered

| Requirement | Milestone |
|---|---|
| R1-R6, R9-R12, R22-R30 | M1 |
| R1-R15, R22-R30 | M2 |
| R1-R12, R16-R18, R20-R30 | M3 |
| R1-R12, R19, R22-R30 | M4 |
| R1-R30 | M5 |

## Current Handoff Summary

- Current milestone: M5. Lifecycle Closeout
- Current milestone state: verify-closed
- Last reviewed milestone: M4. Color, Contrast, Texture, Pattern, and Curriculum Consistency
- Review status: final holistic code-review R1 recorded `clean-with-notes`; no review-resolution required.
- Remaining in-scope implementation milestones: none
- Remaining completion gates after implementation milestones: PR handoff
- Next stage: pr
- Final closeout readiness: not-ready
- Reason final closeout is or is not ready: verify is complete and branch-ready is recorded; PR handoff has not run yet.

## Milestones

### M1. Extension Contract and Navigation Validation

- Milestone state: closed
- Goal: Add or update validation and navigation structure so the repository can distinguish V1.1 extension shells from completed lessons and expose the Core Foundations versus Foundation Extensions curriculum split.
- Requirements: R1-R6, R9-R12, R22-R30
- Files/components likely touched:
  - `learn/README.md`
  - `scripts/check_v1_lessons.py` or a new extension completion validator
  - `scripts/validate_all.py`
  - `scripts/check_asset_manifest.py`
  - `scripts/check_alt_text.py`
  - `tests/fixtures/` if fixture coverage is needed
  - `content/curriculum.yaml` if curriculum metadata needs the V1.1 layer
- Tests to add/update:
  - Positive and negative checks for extension lesson required sections.
  - Negative checks for missing learner pages, shell copy, missing expected generated assets, missing metadata, missing alt text, missing text equivalents, and forbidden surfaces.
  - Navigation checks that `learn/README.md` splits Core Foundations from Foundation Extensions.
- Implementation steps:
  - Define the completed-extension lesson contract in validation.
  - Add navigation validation for the V1/V1.1 split.
  - Add fixture or direct negative proof for key extension-completion failures.
  - Preserve existing V1 lesson-completion validation.
- Validation commands:
  - `python scripts/validate_all.py`
  - Any new targeted extension validator command introduced by this milestone.
- Validation evidence:
  - `python scripts/check_foundation_extensions.py` failed before navigation and curriculum metadata updates with `EXT_NAV_SECTION`, `EXT_NAV_EXTENSION`, and `EXT_CURRICULUM_LAYER`.
  - `python scripts/check_foundation_extensions.py` passed after adding the foundation-extension validator, fixture cases, `learn/README.md` split, and `content/curriculum.yaml` V1.1 layer.
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_lessons.py` passed.
  - `python scripts/validate_repo_health.py` passed.
  - `python -m py_compile scripts/check_foundation_extensions.py scripts/validate_all.py scripts/check_v1_lessons.py scripts/validate_lessons.py scripts/validate_repo_health.py` passed.
  - `python scripts/validate_all.py` passed with the foundation-extension validator included.
- Implementation notes:
  - Added `scripts/check_foundation_extensions.py` with fixture-backed positive and negative checks for extension lesson structure, navigation split, generated educational asset metadata, prompt references, overlay text equivalents, forbidden surfaces, and link safety.
  - Updated `learn/README.md` to split Core Foundations from Foundation Extensions while listing planned extension lesson titles without links to files that do not exist yet.
  - Added `v1_1_foundation_extensions` metadata to `content/curriculum.yaml`.
  - Wired the new validator into `scripts/validate_all.py`.
  - Root `README.md` was already modified before this milestone and remains unaffected by this implementation.
- Review closeout:
  - Code-review M1 R1 recorded `clean-with-notes`; no material findings and no review-resolution required.
  - M1 is closed and the active handoff moves to M2.
- Expected observable result: incomplete lessons 011-017 and incorrect curriculum navigation fail before content batches rely on them.
- Risks:
  - Validation could overfit to exact copy instead of required structure.
  - Recovery: validate stable headings, metadata, links, manifest references, and scope surfaces rather than full prose.

### M2. Viewpoint, Story, and Hierarchy Lessons

- Milestone state: closed
- Goal: Complete lessons 011-013 with generated educational examples, phone actions, drills, rubrics, diagnostics, reshoot guidance, related links, rule-breaking guidance, prompts, and metadata.
- Requirements: R1-R15, R22-R30
- Lessons:
  - `011-perspective-camera-position`
  - `012-shot-sizes-storytelling`
  - `013-subject-selection-visual-hierarchy`
- Files/components likely touched:
  - `learn/011-perspective-camera-position.md`
  - `learn/012-shot-sizes-storytelling.md`
  - `learn/013-subject-selection-visual-hierarchy.md`
  - `content/lessons/011-perspective-camera-position/`
  - `content/lessons/012-shot-sizes-storytelling/`
  - `content/lessons/013-subject-selection-visual-hierarchy/`
  - `assets/generated/011-perspective-camera-position/`
  - `assets/generated/012-shot-sizes-storytelling/`
  - `assets/generated/013-subject-selection-visual-hierarchy/`
  - `assets/overlays/011-perspective-camera-position/`
  - `assets/overlays/012-shot-sizes-storytelling/`
  - `assets/overlays/013-subject-selection-visual-hierarchy/`
  - `assets/manifests/assets.yaml`
- Tests to add/update:
  - Extension completion validator coverage for lessons 011-013.
  - Asset manifest and alt-text validation for new generated assets and overlays.
- Implementation steps:
  - Draft prompts for expected generated examples.
  - Generate and select high-quality educational images or sequences.
  - Add deterministic annotated PNGs where needed to clarify perspective, shot size, or hierarchy.
  - Complete learner-facing pages and content-model files.
  - Update prompt files, manifest entries, alt text, text equivalents, and review status.
- Validation commands:
  - `python scripts/validate_all.py`
  - New targeted extension validator command.
- Validation evidence:
  - `python scripts/check_foundation_extensions.py` passed after lessons 011-013 were added with required learner sections, generated example pairs, prompt references, overlay metadata, README links, and scope-boundary checks.
  - `python scripts/validate_lessons.py` passed after adding content-model files and technique metadata for lessons 011-013.
  - `python scripts/check_asset_manifest.py` passed after adding six generated example records and three annotated overlay records.
  - `python scripts/check_alt_text.py` passed after adding educational alt text and overlay text equivalents.
  - `python scripts/optimize_images.py --check` passed for the new generated PNG assets and overlays.
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_repo_health.py` passed after linking completed lessons 011-013 from `learn/README.md`.
  - `python scripts/validate_all.py` passed after the M2 updates.
- Implementation notes:
  - Completed learner-facing pages and content-model files for lessons 011-013.
  - Added prompt files, deterministic generated educational PNG diagrams, sparse annotated overlays, overlay sidecar JSON, and asset manifest entries.
  - Added technique metadata for the three new lesson techniques so existing lesson validation recognizes the content-model files.
  - Updated `learn/README.md` to link lessons 011-013 now that the learner pages exist while leaving lessons 014-017 unlinked until later milestones.
  - Root `README.md` was already modified before this milestone and remains unaffected by this implementation.
- Review closeout:
  - Code-review M2 R1 recorded `clean-with-notes`; no material findings and no review-resolution required.
  - M2 is closed and the active handoff moves to M3.
- Expected observable result: learners can practice viewpoint, shot-size storytelling, and hierarchy decisions without upload or app runtime.
- Risks:
  - Generated examples may drift into attractive scenes without a single clear teaching variable.
  - Recovery: regenerate images, simplify examples, or add sparse annotations and stronger Markdown explanations.

### M3. Timing, Motion, and Editing Lessons

- Milestone state: closed
- Goal: Complete lessons 014-016 with selective or caveated visual examples and strong practice guidance while avoiding exact phone-processing claims.
- Requirements: R1-R12, R16-R18, R20-R30
- Lessons:
  - `014-timing-gesture-moment`
  - `015-motion-freeze-blur-burst-pan`
  - `016-editing-basics-phone-photos`
- Files/components likely touched:
  - `learn/014-timing-gesture-moment.md`
  - `learn/015-motion-freeze-blur-burst-pan.md`
  - `learn/016-editing-basics-phone-photos.md`
  - `content/lessons/014-timing-gesture-moment/`
  - `content/lessons/015-motion-freeze-blur-burst-pan/`
  - `content/lessons/016-editing-basics-phone-photos/`
  - optional `assets/generated/014-timing-gesture-moment/`
  - optional `assets/generated/015-motion-freeze-blur-burst-pan/`
  - optional `assets/generated/016-editing-basics-phone-photos/`
  - optional `assets/overlays/014-timing-gesture-moment/`
  - optional `assets/overlays/015-motion-freeze-blur-burst-pan/`
  - optional `assets/overlays/016-editing-basics-phone-photos/`
  - `assets/manifests/assets.yaml` if optional assets are used
- Tests to add/update:
  - Completion coverage for lessons 014-016.
  - Caveat detection or manual-review checklist coverage for generated timing, motion, and editing boundaries.
  - Scope-boundary checks that editing does not become a preset, retouching, beauty-filter, or app-specific tutorial.
- Implementation steps:
  - Draft practice-first lesson structures for timing, motion, and editing.
  - Use generated examples only where they clarify concepts and include caveats.
  - Add device-behavior caveats for motion and editing.
  - Complete lesson pages, content files, prompts if needed, rubrics, diagnostics, and metadata.
- Validation commands:
  - `python scripts/validate_all.py`
  - New targeted extension validator command.
- Validation evidence:
  - `python scripts/check_foundation_extensions.py` passed after lessons 014-016 were added with required learner sections, text-based concrete visual examples, device-behavior caveats, README links, and scope-boundary checks.
  - `python scripts/validate_lessons.py` passed after adding content-model files and technique metadata for lessons 014-016.
  - `python scripts/validate_repo_health.py` passed after linking completed lessons 014-016 from `learn/README.md`.
  - `python scripts/check_asset_manifest.py` passed; M3 intentionally added no generated assets.
  - `python scripts/check_alt_text.py` passed; M3 intentionally added no generated assets or overlays.
  - `python scripts/optimize_images.py --check` passed; M3 intentionally added no generated assets.
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_all.py` passed after the M3 updates.
- Implementation notes:
  - Completed learner-facing pages and content-model files for lessons 014-016.
  - Used concrete text-based weak/improved visual examples and practice-driven comparison instead of generated images for timing, motion, and editing.
  - Added explicit caveats that motion and editing guidance is conceptual and that real phones vary in processing and behavior.
  - Added annotations metadata with empty overlay lists and rationale for not using annotated PNGs in M3.
  - Added technique metadata for the three new lesson techniques so existing lesson validation recognizes the content-model files.
  - Updated `learn/README.md` to link lessons 014-016 now that the learner pages exist while leaving lesson 017 unlinked until M4.
  - Root `README.md` was already modified before this milestone and remains unaffected by this implementation.
- Review closeout:
  - Code-review M3 R1 recorded `clean-with-notes`; no material findings and no review-resolution required.
  - M3 is closed and the active handoff moves to M4.
- Expected observable result: learners can practice timing, motion, and restrained editing without being misled about exact phone behavior.
- Risks:
  - Motion and editing examples can overpromise phone behavior or drift into app-specific editing advice.
  - Recovery: replace generated examples with practice-driven comparisons, strengthen caveats, or defer exact behavior to a real-phone sample proposal.

### M4. Color, Contrast, Texture, Pattern, and Curriculum Consistency

- Milestone state: closed
- Goal: Complete lesson 017 and align the extension layer with the existing learner path.
- Requirements: R1-R12, R19, R22-R30
- Lessons:
  - `017-color-contrast-texture-pattern`
  - consistency pass for `learn/README.md` and links from lessons 011-017 to relevant core lessons
- Files/components likely touched:
  - `learn/017-color-contrast-texture-pattern.md`
  - `content/lessons/017-color-contrast-texture-pattern/`
  - `assets/generated/017-color-contrast-texture-pattern/`
  - `assets/overlays/017-color-contrast-texture-pattern/`
  - `assets/manifests/assets.yaml`
  - `learn/README.md`
  - existing learner pages only for narrow cross-link consistency edits
- Tests to add/update:
  - Completion coverage for lesson 017.
  - Link and manifest checks across lessons 011-017.
  - Regression coverage that lessons 001-010 remain complete and navigable.
- Implementation steps:
  - Generate controlled examples for color contrast, tonal contrast, texture, and pattern.
  - Add annotated PNGs where needed to clarify visual design decisions.
  - Complete lesson 017 learner and content files.
  - Align links and navigation across the foundation-extension layer.
- Validation commands:
  - `python scripts/validate_all.py`
  - New targeted extension validator command.
- Validation evidence:
  - `python scripts/check_foundation_extensions.py` passed after lesson 017 was added with required learner sections, generated example pair, prompt references, overlay metadata, README link, related links, and scope-boundary checks.
  - `python scripts/validate_lessons.py` passed after adding content-model files and technique metadata for lesson 017.
  - `python scripts/check_asset_manifest.py` passed after adding two generated example records and one annotated overlay record for lesson 017.
  - `python scripts/check_alt_text.py` passed after adding educational alt text and overlay text equivalents for lesson 017.
  - `python scripts/optimize_images.py --check` passed for the new lesson 017 generated PNG assets and overlay.
  - `python scripts/check_v1_lessons.py` passed.
  - `python scripts/validate_repo_health.py` passed after linking completed lesson 017 from `learn/README.md`.
  - `python scripts/validate_all.py` passed after the M4 updates.
- Implementation notes:
  - Completed learner-facing page and content-model files for lesson 017.
  - Added prompt files, deterministic generated educational PNG diagrams, sparse annotated overlay, and asset manifest entries.
  - Added technique metadata for the new visual-design technique so existing lesson validation recognizes the content-model files.
  - Updated `learn/README.md` to link lesson 017 now that the learner page exists, completing the V1.1 extension navigation path.
  - Root `README.md` was already modified before this milestone and remains unaffected by this implementation.
- Review closeout:
  - Code-review M4 R1 recorded `clean-with-notes`; no material findings and no review-resolution required.
  - M4 is closed and the active handoff moves to final holistic code-review.
- Expected observable result: the V1.1 extension path is complete and navigable from lesson 011 through lesson 017.
- Risks:
  - Consistency edits could regress completed V1 Core lessons.
  - Recovery: keep edits narrowly scoped and rely on V1 completion and seed lesson validation.

### M5. Lifecycle Closeout

- Lifecycle gate state: verify-closed
- Goal: Complete final holistic review, explain-change, verify, and PR handoff after implementation milestones are closed.
- Requirements: R1-R30
- Files/components likely touched:
  - `docs/changes/add-foundation-extension-lessons/explain-change.md`
  - `docs/changes/add-foundation-extension-lessons/verify-report.md`
  - `docs/changes/add-foundation-extension-lessons/change.yaml`
  - `docs/plans/2026-07-09-add-foundation-extension-lessons.md`
  - `docs/plan.md`
- Tests to add/update:
  - No new implementation tests expected unless final review finds a gap.
- Implementation steps:
  - Run final holistic code-review after all implementation milestones close.
  - Record explain-change.
  - Run final verify.
  - Prepare PR handoff.
- Validation commands:
  - `python scripts/validate_all.py`
- Review closeout:
  - Final holistic code-review R1 recorded `clean-with-notes`; no material findings and no review-resolution required.
- Explain-change:
  - `docs/changes/add-foundation-extension-lessons/explain-change.md` records the problem-to-diff rationale, requirement/test mapping, validation evidence, alternatives, scope control, risks, and verify handoff.
- Verify:
  - `docs/changes/add-foundation-extension-lessons/verify-report.md` records requirement traceability, validation evidence, lifecycle drift checks, CI status, residual risks, and branch-ready handoff.
  - The active handoff moves to PR.
- Expected observable result: the change has durable rationale, verification evidence, and PR-ready handoff after downstream gates own those claims.
- Risks:
  - Lifecycle artifacts drift from implementation reality.
  - Recovery: update plan, change metadata, explanation, and verify evidence before PR handoff.

## Validation plan

| Command | Purpose | First required |
|---|---|---|
| `python scripts/validate_all.py` | Broad local repository validation. | M1 code-review and every later milestone review. |
| Targeted extension validator, if introduced | Proves V1.1 completion and navigation checks. | M1 code-review. |
| `python scripts/validate_lessons.py` | Preserves lesson schema and curriculum checks. | M1 code-review. |
| `python scripts/check_asset_manifest.py` | Proves generated and annotated asset metadata. | M2 code-review when extension assets begin. |
| `python scripts/check_alt_text.py` | Proves educational alt text and text equivalents. | M2 code-review when extension assets begin. |
| `python scripts/optimize_images.py --check` | Proves generated and annotated image files stay within size limits. | M2 code-review when extension assets begin. |

## Risks and recovery

| Risk | Recovery |
|---|---|
| Validation overfits lesson prose. | Validate stable headings, required metadata, links, and manifest references rather than full copy. |
| Generated examples are decorative rather than instructional. | Regenerate, simplify the scene, add a text comparison, or add sparse annotations. |
| Motion or editing examples imply exact phone behavior. | Strengthen caveats, remove the generated example, or defer the behavior to a real-phone sample proposal. |
| Editing lesson drifts into presets or app tutorial. | Reframe around `Clarify, Don't Rescue` and remove app-specific or automation-heavy guidance. |
| Asset count grows too quickly. | Store selected final assets only and avoid unused variants. |
| Navigation changes confuse V1 Core versus V1.1 Extensions. | Keep root README project-oriented and make `learn/README.md` the canonical learner map. |

## Dependencies

- Accepted proposal and approved proposal-review.
- Approved spec and clean spec-review.
- Architecture-not-required assessment.
- Clean plan-review.
- Active test spec and approved test-spec-review before implementation.
- Generated image work remains manual and review-gated.

## Progress

| Date | Progress |
|---|---|
| 2026-07-09 | Plan created from accepted proposal and approved spec. |
| 2026-07-09 | M1 implemented and moved to review-requested after targeted and aggregate validation passed. |
| 2026-07-09 | M1 code-review recorded `clean-with-notes`; M1 closed and M2 implementation is next. |
| 2026-07-09 | M2 implemented lessons 011-013 with generated educational diagrams, annotations, prompt files, manifest metadata, and validation evidence; M2 moved to review-requested. |
| 2026-07-09 | M2 code-review recorded `clean-with-notes`; M2 closed and M3 implementation is next. |
| 2026-07-09 | M3 implemented lessons 014-016 with text-based visual examples, practice drills, device-behavior caveats, metadata, and validation evidence; M3 moved to review-requested. |
| 2026-07-09 | M3 code-review recorded `clean-with-notes`; M3 closed and M4 implementation is next. |
| 2026-07-09 | M4 implemented lesson 017 with generated educational diagrams, one annotated overlay, prompt files, manifest metadata, and validation evidence; M4 moved to review-requested. |
| 2026-07-09 | M4 code-review recorded `clean-with-notes`; all implementation milestones are closed and final holistic code-review is next. |
| 2026-07-09 | Final holistic code-review recorded `clean-with-notes`; explain-change is next. |
| 2026-07-09 | Explain-change completed durable rationale for the full reviewed diff; verify is next. |
| 2026-07-09 | Verify recorded branch-ready local evidence; PR handoff is next. |

## Decision log

| Date | Decision | Reason | Alternatives rejected |
|---|---|---|---|
| 2026-07-09 | Sequence validation/navigation before lesson content. | Downstream lesson batches need completion checks before relying on them. | Writing all seven lessons before validators is rejected. |
| 2026-07-09 | Batch lessons 011-013, 014-016, and 017 separately. | The first batch has expected generated examples, the second has high caveat risk, and the final lesson closes the design/navigation layer. | One large content milestone is rejected as too hard to review. |
| 2026-07-09 | Keep lifecycle closeout separate from implementation milestones. | Explain-change, verify, and PR readiness are downstream gates, not implementation scope. | Treating implementation completion as Done is rejected. |
| 2026-07-09 | List planned extension lessons in `learn/README.md` without Markdown links during M1. | Repository health validates Markdown links, and lesson files 011-017 are not created until later milestones. | Linking to future missing files is rejected. |
| 2026-07-09 | Use deterministic generated educational diagrams for M2 assets. | The diagrams keep a single teaching variable visible, avoid real-phone-capture claims, and avoid adding a new image-generation dependency. | Treating the images as real phone samples or device-behavior evidence is rejected. |
| 2026-07-09 | Use text-based visual examples for M3 instead of generated assets. | Timing, motion, and editing are device- and practice-sensitive; text comparisons plus drills avoid misleading phone-processing claims. | Generated examples that imply exact timing, motion blur, or editing behavior are rejected for this milestone. |
| 2026-07-09 | Use deterministic generated educational diagrams for lesson 017. | Color, tonal contrast, texture, and pattern benefit from controlled side-by-side visual comparison and sparse annotation. | Treating the diagrams as real phone samples or decorative gallery assets is rejected. |

## Surprises and discoveries

The learner README cannot link to lessons 011-017 until those files exist.

M1 records those lessons as visible planned extension titles instead.

Lessons 011-013 can now be linked because their learner pages exist.

PIL is not installed in the local environment, so M2 generated the PNG teaching diagrams with the Python standard library instead of adding an image dependency.

Lessons 014-016 can now be linked because their learner pages exist.

M3 intentionally adds no generated assets; the asset validators are still run to prove existing generated and annotated assets remain valid.

Lesson 017 can now be linked because its learner page exists.

The V1.1 extension path is now complete in `learn/README.md` from lessons 011 through 017.

## Validation notes

M1 validation passed:

```sh
python scripts/check_foundation_extensions.py
python scripts/check_v1_lessons.py
python scripts/validate_lessons.py
python scripts/validate_repo_health.py
python -m py_compile scripts/check_foundation_extensions.py scripts/validate_all.py scripts/check_v1_lessons.py scripts/validate_lessons.py scripts/validate_repo_health.py
python scripts/validate_all.py
```

M2 validation passed:

```sh
python scripts/check_foundation_extensions.py
python scripts/validate_lessons.py
python scripts/check_asset_manifest.py
python scripts/check_alt_text.py
python scripts/optimize_images.py --check
python scripts/check_v1_lessons.py
python scripts/validate_repo_health.py
python scripts/validate_all.py
```

M3 validation passed:

```sh
python scripts/check_foundation_extensions.py
python scripts/validate_lessons.py
python scripts/validate_repo_health.py
python scripts/check_asset_manifest.py
python scripts/check_alt_text.py
python scripts/optimize_images.py --check
python scripts/check_v1_lessons.py
python scripts/validate_all.py
```

M4 validation passed:

```sh
python scripts/check_foundation_extensions.py
python scripts/validate_lessons.py
python scripts/check_asset_manifest.py
python scripts/check_alt_text.py
python scripts/optimize_images.py --check
python scripts/check_v1_lessons.py
python scripts/validate_repo_health.py
python scripts/validate_all.py
```

## Outcome and retrospective

Not started.

## Readiness

M4 is closed, final holistic code-review is closed, explain-change is complete, and verify is complete.

The plan is ready for PR handoff.

The plan is not done until PR handoff is recorded.
