# Complete V1 Learner Lessons Test Spec

## Status

active

## Related spec and plan

- Spec: `specs/complete-v1-learner-lessons.md`
- Plan: `docs/plans/2026-07-09-complete-v1-learner-lessons.md`
- Architecture/ADRs: `docs/changes/complete-v1-learner-lessons/architecture-assessment.md`; no ADRs

## Input artifact identities

| Input | Path | Status / Review state | Identity |
| --- | --- | --- | --- |
| Proposal | `docs/proposals/2026-07-09-complete-v1-learner-lessons.md` | accepted | owner approved proposal on 2026-07-09 |
| Proposal review | `docs/changes/complete-v1-learner-lessons/reviews/proposal-review-r1.md` | approved | review status approved |
| Feature spec | `specs/complete-v1-learner-lessons.md` | approved | spec-review r1 approved |
| Spec review | `docs/changes/complete-v1-learner-lessons/reviews/spec-review-r1.md` | approved | review status approved |
| Architecture assessment | `docs/changes/complete-v1-learner-lessons/architecture-assessment.md` | architecture-not-required | no runtime, persistence, upload, external-service, or new data-flow architecture required |
| Plan | `docs/plans/2026-07-09-complete-v1-learner-lessons.md` | reviewed | plan-review r1 approved |
| Plan review | `docs/changes/complete-v1-learner-lessons/reviews/plan-review-r1.md` | approved | review status approved |

## Testing strategy

Unit-style validation will prove lesson schema fields, V1 completion structure, generated-asset metadata, prompt references, alt text, overlay text equivalents, review status, and forbidden-surface checks.
Integration-style checks will run validators against the repository's real lesson, asset, overlay, and manifest files as each topic batch lands.
Smoke checks will verify the documentation-only, no-upload, no-backend, no-real-photo, no-professional-module boundary.
Manual review remains necessary for generated-image teaching clarity, single-variable comparisons, annotation readability, and device-behavior honesty because those are visual judgment checks.
Migration testing is limited to compatibility checks that lessons 001-003 remain complete and that existing bootstrap validators continue to pass.
End-to-end app testing is not applicable because this slice has no app runtime or rendered website.

## Requirement coverage map

| Requirement ID | Covered by | Level | Notes |
| --- | --- | --- | --- |
| R1 | T1, T12 | integration | Learner pages 004-010 must exist under `learn/`. |
| R2 | T1, T9 | integration | Learner pages must contain the complete V1 learning loop. |
| R3 | T2, T12 | integration | Content-model files must exist and align with learner pages. |
| R4 | T3, T10, MQA1 | integration, manual | Weak and improved base generated examples are required unless metadata records an exception. |
| R5 | T4, T10, MQA2 | integration, manual | At least one annotated PNG is required per completed lesson. |
| R6 | T4, T6, MQA2 | integration, manual | Annotation assets must be deterministic post-generation assets. |
| R7 | T5, MQA1 | unit, manual | Base generated examples must not contain in-image teaching marks or fake capture UI. |
| R8 | T5, MQA1 | manual | One primary instructional variable is a teaching-review check. |
| R9 | T7, MQA1 | manual | Lesson 004 teaching objective. |
| R10 | T7, MQA1 | manual | Lesson 005 teaching objective. |
| R11 | T7, MQA1 | manual | Lesson 006 teaching objective. |
| R12 | T7, MQA1 | manual | Lesson 007 teaching objective. |
| R13 | T7, T8, MQA1 | manual | Lesson 008 teaching objective and caveat boundary. |
| R14 | T7, T8, MQA1 | manual | Lesson 009 teaching objective and caveat boundary. |
| R15 | T7, T8, MQA1 | manual | Lesson 010 teaching objective and lens-choice caveat boundary. |
| R16 | T8, MQA1 | integration, manual | Lessons 008-010 require caveats when generated examples touch device behavior. |
| R17 | T3, T10 | unit, integration | Generated asset manifest metadata. |
| R18 | T4, T10 | unit, integration | Overlay metadata and text equivalents. |
| R19 | T3, T11 | unit | Generated examples must be labeled and must not claim real phone capture. |
| R20 | T3, T10 | integration | Prompt files must be stored beside lesson content with required fields. |
| R21 | T6, MQA2 | manual | Semantic annotation vocabulary. |
| R22 | T4, T6 | integration | Annotation meaning must not depend on color alone. |
| R23 | T6, MQA2 | manual | Dense annotations require lesson-clarity justification. |
| R24 | T9 | integration | Concrete phone action in each completed lesson. |
| R25 | T9, T11 | integration | Practice drill must require no upload, account, paid gear, runtime, or sharing. |
| R26 | T9 | integration | Self-check rubric for private before/after attempts. |
| R27 | T9 | integration | Common mistakes with practical correction guidance. |
| R28 | T10, MQA1, MQA2 | integration, manual | New assets remain not published until both review gates are recorded. |
| R29 | T10, MQA1, MQA2 | integration, manual | Instructional approval requires both review gates or same-maintainer dual review. |
| R30 | T1, T2 | integration | Validation must distinguish shells from completed V1 lessons. |
| R31 | T1, T3, T4, T10, T14 | integration | Validation rejects missing learner pages, assets, annotations, metadata, links, alt text, text equivalents, and oversized assets. |
| R32 | T11 | smoke | Forbidden first-release surfaces are rejected. |
| R33 | T12 | smoke | `python scripts/validate_all.py` remains the broad local command. |
| R34 | T13 | integration | Lessons 001-003 must not regress during consistency edits. |
| R35 | T15 | manual | Topic-batch sequencing is checked through plan and review evidence. |

## Example coverage map

| Example | Covered by | Notes |
| --- | --- | --- |
| E1 | T1, T3, T4, T7, T9 | Leading-lines completion maps to the general V1 completion contract and lesson-specific objective checks. |
| E2 | T3, T10 | Lesson 006 generated asset traceability is covered by manifest and prompt checks. |
| E3 | T4, T6 | Optional weak-image annotation is allowed when improved annotation and text equivalents are complete. |
| E4 | T8, MQA1 | Light lesson caveats are checked through metadata/text validation and teaching review. |
| E5 | T11 | No upload, critique, backend, real-photo sample, or professional-camera surface. |

## Edge case coverage

| Edge case | Covered by | Notes |
| --- | --- | --- |
| EC1 | T4 | A lesson with strong text but no annotated PNG remains incomplete. |
| EC2 | T5, MQA1 | Attractive image pairs with multiple major variables fail teaching review or are regenerated. |
| EC3 | T4, T6 | Obvious weak example may remain unannotated if the improved annotation and explanation are complete. |
| EC4 | T4, T6, MQA2 | Subtle weak failure mode requires a weak-image or comparison annotation. |
| EC5 | T3, T4, T8 | Multi-state light comparison is allowed when metadata, alt text, text equivalents, and caveats are complete. |
| EC6 | T8, T11, MQA1 | Exact device-behavior claims require caveat, deferral, or future real-phone sample proposal. |
| EC7 | T4, T6 | Color-only annotation meaning fails unless shape, label, or text equivalent carries the meaning. |
| EC8 | T10 | One maintainer may perform both review gates only if both gates are separately recorded. |
| EC9 | T13 | Starter-lesson consistency edits cannot break links, assets, rubrics, or existing completion. |

## Validation commands

| Command ID | Command | Classification | Owner | Owning milestone | First required milestone | Failure behavior | Zero-test behavior | Evidence artifact | Safe mode / side-effect boundary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CMD1 | `python scripts/check_v1_lessons.py` | planned-for-implementation | implementer | M1 | M1 code-review | Non-zero exit blocks V1 completion validation and milestone closeout. | Fails if no lessons 004-010 are discovered after M1. | terminal output and CI log | Local read-only content, link, prompt, and metadata checks. |
| CMD2 | `python scripts/validate_lessons.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks lesson-schema closeout. | Fails if no curriculum or lesson metadata is discovered. | terminal output and CI log | Local read-only content checks. |
| CMD3 | `python scripts/check_asset_manifest.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks asset-manifest closeout. | Fails if no asset manifest or fixture cases are discovered. | terminal output and CI log | Local read-only asset and metadata checks. |
| CMD4 | `python scripts/check_alt_text.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks accessibility metadata closeout. | Fails if no alt-text validation surface is discovered. | terminal output and CI log | Local read-only content and manifest checks. |
| CMD5 | `python scripts/optimize_images.py --check` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks generated-image size closeout. | Prints explicit no-image message before assets exist; fails after V1 assets exist if image checks are missing. | terminal output and CI log | Check mode only; no file writes. |
| CMD6 | `python scripts/check_seed_lessons.py` | existing/configured | implementer | M4 | M4 code-review | Non-zero exit blocks starter-lesson regression closeout. | Fails if seed lesson checks are missing. | terminal output and CI log | Local read-only seed lesson and manifest checks. |
| CMD7 | `python scripts/validate_repo_health.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks repository-boundary closeout. | Fails if repository health checks are missing. | terminal output and CI log | Local read-only repository checks. |
| CMD8 | `python scripts/validate_all.py` | existing/configured | implementer | M1 | M1 code-review and final verify | Non-zero exit blocks milestone closeout and final verification. | Fails if aggregate command does not run its configured validators. | terminal output and CI log | Local read-only aggregate validation. |

## Milestone proof map

| Milestone | Required test IDs | Manual proof IDs | Command IDs | Evidence artifacts | Required before | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | T1, T2, T3, T4, T8, T10, T11, T12, T14 | none | CMD1, CMD2, CMD3, CMD4, CMD5, CMD7, CMD8 | terminal output, validator fixtures, changed scripts | M1 code-review | Establishes shell-vs-complete validation before content batches rely on it. |
| M2 | T1, T2, T3, T4, T5, T6, T7, T9, T10, T12 | MQA1, MQA2 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD8 | terminal output, lesson files, prompts, assets, overlays, manifest entries, manual review notes | M2 code-review | Proves lessons 004-007 as the composition batch. |
| M3 | T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T12 | MQA1, MQA2 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD8 | terminal output, lesson files, prompts, assets, overlays, manifest entries, caveat review notes | M3 code-review | Proves lessons 008-009 with device-behavior caveats. |
| M4 | T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14 | MQA1, MQA2 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD6, CMD7, CMD8 | terminal output, lesson files, prompts, assets, overlays, manifest entries, seed regression evidence | M4 code-review | Proves lesson 010 and consistency across lessons 001-010. |
| M5 | T12, T15 | MQA3 | CMD8 | final validation output, explain-change record, verify report | verify and PR handoff preparation | Lifecycle closeout only; no new implementation tests unless reviews find a gap. |

## Test cases

### T1. Learner pages 004-010 exist and are complete

- Covers: R1, R2, R30, R31, E1, AC1, AC8, AC9
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Repository after each implementation batch; negative fixtures for missing page and shell copy.
- Steps: Run V1 lesson completion validation against real `learn/004-*` through `learn/010-*` pages and invalid fixtures.
- Expected result: Real completed pages pass after their milestone; missing pages, placeholder copy, missing learning-loop sections, and broken local links fail with lesson IDs and Markdown paths.
- Failure proves: Validation cannot distinguish learner-ready lessons from shells.
- Evidence artifact: terminal output and fixture files.
- Automation location: `scripts/check_v1_lessons.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T2. Content-model files align with learner pages

- Covers: R3, R30, AC2
- Level: integration
- Command IDs: CMD1, CMD2
- Fixture/setup: Real `content/lessons/004-*` through `content/lessons/010-*` directories plus invalid fixture missing one required file.
- Steps: Run lesson and V1 completion validation.
- Expected result: Each completed lesson has aligned `lesson.md`, `lesson.yaml`, `exercises.md`, `rubric.md`, and `annotations.yaml`; mismatched IDs or missing files fail with the lesson ID.
- Failure proves: Learner pages and source content can drift.
- Evidence artifact: terminal output and changed lesson files.
- Automation location: `scripts/check_v1_lessons.py`, `scripts/validate_lessons.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T3. Generated example pairs and prompt traceability

- Covers: R4, R17, R19, R20, E2, AC3, AC5
- Level: integration
- Command IDs: CMD1, CMD3
- Fixture/setup: Real asset manifest and prompt files plus invalid fixtures for missing weak/improved example, missing prompt reference, and real-capture wording.
- Steps: Run V1 completion and asset-manifest validation.
- Expected result: Each completed lesson has weak and improved generated base examples or a justified exception, generated labels, prompt references beside lesson content, provenance notes, license notes, review status, alt text, and lesson references.
- Failure proves: Generated examples are not auditable or could be mistaken for real captures.
- Evidence artifact: terminal output, manifest diff, prompt files.
- Automation location: `scripts/check_v1_lessons.py`, `scripts/check_asset_manifest.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T4. Annotated PNGs, overlay metadata, and text equivalents

- Covers: R5, R6, R18, R22, EC1, EC3, EC4, EC5, EC7, AC4, AC6, AC9
- Level: integration
- Command IDs: CMD1, CMD3, CMD4
- Fixture/setup: Real overlays and manifest entries plus invalid fixtures for missing annotated PNG, missing overlay entry, missing text equivalent, and color-only annotation description.
- Steps: Run V1 completion, asset-manifest, and alt-text validation.
- Expected result: Each completed lesson has at least one annotated PNG referenced from the learner page and metadata; overlay entries include file path, lesson references, alt text, text equivalent, and review status.
- Failure proves: The lesson may show images without an accessible explanation of what to learn from them.
- Evidence artifact: terminal output, overlay files, manifest entries.
- Automation location: `scripts/check_v1_lessons.py`, `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T5. Base generated image teaching quality

- Covers: R7, R8, EC2
- Level: manual
- Command IDs: none
- Fixture/setup: Generated weak/improved base image pairs selected for the current milestone.
- Steps: Review each base pair before annotation and compare it with the lesson objective and prompt purpose.
- Expected result: Base images have no in-image text, teaching marks, fake phone UI, fake phone frames, or watermarks; each pair changes one primary instructional variable and secondary differences do not obscure the lesson.
- Failure proves: Generated images may be attractive but pedagogically unclear or misleading.
- Evidence artifact: manual teaching review notes in lesson metadata or review records.
- Automation location: not automated; visual quality and single-variable clarity require human judgment.
- Required by milestone: M2-M4

### T6. Semantic annotation style and readability

- Covers: R6, R21, R22, R23, EC3, EC4, EC7
- Level: manual
- Command IDs: none
- Fixture/setup: Annotated PNGs and overlay metadata for the current milestone.
- Steps: Inspect annotated PNGs at normal desktop and mobile-readable sizes and compare marks with overlay metadata.
- Expected result: Annotations use the standard semantic vocabulary where appropriate, stay sparse unless justified, avoid color-only meaning, and remain readable enough to support the Markdown explanation.
- Failure proves: Annotated explanation images are present but not usable for learning.
- Evidence artifact: manual accessibility/provenance review notes in lesson metadata or review records.
- Automation location: not automated; visual readability requires human inspection.
- Required by milestone: M2-M4

### T7. Lesson-specific teaching objectives

- Covers: R9, R10, R11, R12, R13, R14, R15, E1
- Level: manual
- Command IDs: none
- Fixture/setup: Completed learner pages and lesson source files for the current topic batch.
- Steps: Review each lesson against its required teaching decision.
- Expected result: Lesson 004 teaches leading lines as phone positioning; 005 teaches foreground depth as layers; 006 teaches framing within a frame; 007 teaches deliberate negative space; 008 teaches front, side, and backlight; 009 teaches golden hour versus harsh light as adaptation; 010 teaches background cleanup and phone lens choice.
- Failure proves: A lesson may be structurally complete but miss the intended photography concept.
- Evidence artifact: manual teaching review notes.
- Automation location: not automated; concept fit is a reviewer judgment.
- Required by milestone: M2-M4

### T8. Device-behavior caveats for light and lens lessons

- Covers: R16, E4, EC5, EC6, AC7
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Lessons 008-010 plus invalid fixture that makes generated images sound like proof of HDR, sensor noise, night mode, flare, portrait blur, exposure stacking, or exact lens behavior.
- Steps: Run V1 completion validation and inspect reviewer notes for device-behavior claims.
- Expected result: Lessons 008-010 include caveats where generated examples could otherwise be read as exact phone camera behavior; invalid uncaveated claims fail or are blocked by manual review.
- Failure proves: Generated examples could mislead learners about real phone camera physics.
- Evidence artifact: terminal output and teaching review notes.
- Automation location: `scripts/check_v1_lessons.py`
- Required by milestone: M1 for validator behavior; M3-M4 for completed light/lens lessons

### T9. Phone actions, drills, rubrics, and common mistakes

- Covers: R2, R24, R25, R26, R27, AC1
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Completed learner pages and content files plus invalid fixtures missing each learner-loop element.
- Steps: Run V1 completion validation.
- Expected result: Each completed lesson includes a concrete phone action, a no-upload/no-account/no-paid-gear practice drill, a private self-check rubric, and common mistakes with practical corrections.
- Failure proves: The lesson reads as a guide but does not support the intended practice loop.
- Evidence artifact: terminal output and lesson files.
- Automation location: `scripts/check_v1_lessons.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T10. Review status gates for generated and annotated assets

- Covers: R17, R18, R28, R29, EC8
- Level: integration
- Command IDs: CMD1, CMD3, CMD4
- Fixture/setup: Real manifest entries and invalid fixtures with approved status but missing teaching or accessibility/provenance review records.
- Steps: Run V1 completion, asset-manifest, and alt-text validation.
- Expected result: Assets cannot be treated as approved for instructional use unless teaching review and accessibility/provenance review are both recorded or same-maintainer dual review is explicit.
- Failure proves: Unreviewed generated or annotated assets can appear publishable.
- Evidence artifact: terminal output, manifest entries, review notes.
- Automation location: `scripts/check_v1_lessons.py`, `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T11. Forbidden first-release surfaces remain excluded

- Covers: R19, R25, R32, E5, EC6, AC10
- Level: smoke
- Command IDs: CMD1, CMD3, CMD7
- Fixture/setup: Repository tree plus invalid fixtures containing upload, critique, face-analysis, app runtime, backend, real-photo sample, professional-camera, or public-sharing surfaces.
- Steps: Run V1 completion, asset-manifest, and repository-health validation.
- Expected result: Forbidden files, paths, links, or lesson surfaces fail validation; test fixtures may contain forbidden examples only when the validator intentionally treats them as fixtures.
- Failure proves: The documentation-only, no-upload first-release boundary is unenforced.
- Evidence artifact: terminal output and fixture files.
- Automation location: `scripts/check_v1_lessons.py`, `scripts/check_asset_manifest.py`, `scripts/validate_repo_health.py`
- Required by milestone: M1 for validator behavior; M4 for full repository check

### T12. Aggregate validation remains the broad local command

- Covers: R1, R3, R31, R33, AC11
- Level: smoke
- Command IDs: CMD8
- Fixture/setup: Repository after each implementation milestone.
- Steps: Run aggregate validation.
- Expected result: `python scripts/validate_all.py` includes existing bootstrap validators and the V1 completion validator once implemented, and exits non-zero if any required validator fails.
- Failure proves: The project lacks one broad local validation command for reviewers.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_all.py`
- Required by milestone: M1-M5

### T13. Starter lessons 001-003 do not regress

- Covers: R34, EC9
- Level: integration
- Command IDs: CMD6, CMD8
- Fixture/setup: Lessons 001-003 after the M4 consistency pass.
- Steps: Run seed lesson and aggregate validation; inspect consistency edits if any.
- Expected result: Starter lessons retain learner pages, generated examples, annotated PNGs, prompt-backed manifest entries, exercises, rubrics, and working links.
- Failure proves: Completing V1 damaged already-complete seed lessons.
- Evidence artifact: terminal output and diff inspection.
- Automation location: `scripts/check_seed_lessons.py`, `scripts/validate_all.py`
- Required by milestone: M4

### T14. Generated and annotated asset size limit

- Covers: R31, performance expectations, AC9
- Level: unit
- Command IDs: CMD3, CMD5
- Fixture/setup: Real generated and annotated assets plus invalid oversized fixture above the configured 10 MB per-file limit.
- Steps: Run asset manifest and generated-image size validation.
- Expected result: Assets above the configured limit fail with file path and size-limit context; selected high-quality assets below the limit pass.
- Failure proves: Direct-Git image storage can grow without enforcement.
- Evidence artifact: terminal output and oversized fixture.
- Automation location: `scripts/check_asset_manifest.py`, `scripts/optimize_images.py --check`
- Required by milestone: M1 for validator behavior; M2-M4 for asset batches

### T15. Topic-batch implementation evidence

- Covers: R35
- Level: manual
- Command IDs: none
- Fixture/setup: Plan Current Handoff Summary, code-review records, and milestone evidence.
- Steps: Confirm implementation and review proceeded through M1 validation, M2 composition, M3 light, M4 background/lens plus consistency, and M5 lifecycle closeout.
- Expected result: Review records show each implementation batch closed before the next batch depends on it, or explain any owner-approved sequencing adjustment.
- Failure proves: The intended review batching was bypassed without evidence.
- Evidence artifact: plan updates and code-review records.
- Automation location: not automated; workflow evidence review.
- Required by milestone: M5

## Fixtures and data

- Add V1 completion fixtures under `tests/fixtures/complete-v1-lessons/` or an equivalent scoped path during M1.
- Required negative fixtures include missing learner page, shell copy, missing content-model file, missing weak/improved pair, missing annotated PNG, missing prompt reference, missing overlay text equivalent, uncaveated device-behavior claim, forbidden surface, and oversized asset.
- Existing asset-manifest, alt-text, repository-health, and seed-lesson fixtures remain valid and should be extended only when the new V1 contract needs direct negative proof.
- Real lesson files, generated images, overlays, prompts, and manifest entries are integration data after each content milestone.

## Mocking/stubbing policy

No external service mocking is required because image generation is manual and validators run locally.
Use small fixture files for invalid cases instead of invoking `imagegen`, network calls, API credentials, app runtimes, or upload services.
Generated example image content quality is reviewed manually from selected final assets, not mocked.

## Migration or compatibility tests

Compatibility coverage is limited to preserving current bootstrap behavior, existing lesson IDs, curriculum order, lessons 001-003, direct-Git image storage with the 10 MB per-file limit, generated-media labeling, and no-upload scope.
T12 and T13 are the primary compatibility checks.
No database, API, old-client, or content migration tests are applicable.

## Observability verification

Validators must identify failed lesson IDs, asset IDs, overlay IDs, prompt paths, Markdown paths, or forbidden path parts when available.
Manual review notes must identify the lesson ID, asset or overlay ID, reviewer, date, review gate, status, and blocking notes.
Aggregate validation output must identify the failed child command.

## Security/privacy verification

T11 verifies the first-release boundary against upload, critique, face-analysis, backend, app runtime, real-photo sample, professional-camera, and public-sharing surfaces.
Existing repository-health secret scanning remains part of CMD7 and CMD8.
This slice must not introduce secrets, API keys, image-generation automation credentials, user-photo collection, or location/consent handling.

## Performance checks

T14 verifies generated and annotated assets stay below the configured 10 MB per-file direct-Git limit.
CMD5 must run in check-only mode and must not rewrite images during validation.
Repository-size policy is enforced by keeping only selected final assets and rejecting oversized files.

## Manual QA checklist

| Manual proof ID | Check | Required evidence | Pass condition | Failure condition | Owning stage |
| --- | --- | --- | --- | --- | --- |
| MQA1 | Teaching and photography review | Review notes tied to lesson ID and asset IDs | Image pair teaches the intended visual decision, isolates one primary instructional variable, avoids artifacts that confuse the lesson, and avoids false device-behavior claims. | Reviewer cannot tell what the learner should learn, or the example implies unsupported camera physics. | M2-M4 code-review |
| MQA2 | Accessibility and provenance review | Review notes tied to overlay IDs and manifest entries | Generated labels, prompt traceability, license notes, alt text, text equivalents, annotation readability, and review statuses are complete. | Annotation meaning relies only on color, labels are unreadable, or provenance/accessibility metadata is missing. | M2-M4 code-review |
| MQA3 | Lifecycle closeout review | Explain-change, verify report, plan update, and review log | Final evidence links implementation to spec, test spec, code review, validation, and PR handoff readiness. | A milestone remains open or final validation/rationale evidence is missing. | M5 verify and PR handoff preparation |

## What not to test and why

- Do not test a mobile app, static site renderer, backend, API, upload flow, or account flow because those are out of scope.
- Do not test AI critique, face analysis, public sharing, or user-photo privacy flows because users will not upload photos in this release.
- Do not test real phone camera physics, real sensor noise, HDR, night mode, RAW recovery, true optical bokeh, or lens flare because generated images are not proof for those topics.
- Do not test operational translations because the schema is translation-ready only.
- Do not automate image generation or validate external image-generation credentials because generated assets are manually produced and reviewed.

## Uncovered gaps

None.
Manual review remains required for visual teaching quality and annotation readability, but those checks are explicitly owned by MQA1 and MQA2.

## Next artifacts

- `docs/changes/complete-v1-learner-lessons/reviews/test-spec-review-r1.md`
- Implementation of M1 after test-spec-review approval.

## Follow-on artifacts

None yet

## Readiness

Ready for test-spec-review.
Not implementation-ready until test-spec-review records approval and allows implementation handoff.
