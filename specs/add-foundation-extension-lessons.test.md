# Add Foundation-Extension Lessons Test Spec

## Status

active

## Related spec and plan

- Spec: `specs/add-foundation-extension-lessons.md`
- Plan: `docs/plans/2026-07-09-add-foundation-extension-lessons.md`
- Architecture/ADRs: `docs/changes/add-foundation-extension-lessons/architecture-assessment.md`; no ADRs

## Input artifact identities

| Input | Path | Status / Review state | Identity |
|---|---|---|---|
| Proposal | `docs/proposals/2026-07-09-add-foundation-extension-lessons.md` | accepted | owner accepted proposal on 2026-07-09 |
| Proposal review | `docs/changes/add-foundation-extension-lessons/reviews/proposal-review-r2.md` | approved | review status approved |
| Feature spec | `specs/add-foundation-extension-lessons.md` | approved | spec-review r1 approved |
| Spec review | `docs/changes/add-foundation-extension-lessons/reviews/spec-review-r1.md` | approved | review status approved |
| Architecture assessment | `docs/changes/add-foundation-extension-lessons/architecture-assessment.md` | architecture-not-required | no runtime, persistence, upload, external-service, or new data-flow architecture required |
| Plan | `docs/plans/2026-07-09-add-foundation-extension-lessons.md` | reviewed | plan-review r1 approved |
| Plan review | `docs/changes/add-foundation-extension-lessons/reviews/plan-review-r1.md` | approved | review status approved |

## Testing strategy

Unit-style validation will prove extension lesson schema fields, required sections, generated-asset metadata, prompt references, alt text, overlay text equivalents, review status, and forbidden-surface checks.

Integration-style checks will run validators against the repository's real lesson, curriculum, asset, overlay, and manifest files as each milestone lands.

Smoke checks will verify the documentation-only, no-upload, no-backend, no-real-photo, no-professional-module, no-use-case-guide boundary.

Manual review remains necessary for generated-image teaching clarity, annotation readability, motion/editing caveat honesty, and lesson-specific concept fit.

Migration testing is limited to compatibility checks that lessons 001-010 remain complete and that existing V1 validation continues to pass.

End-to-end app testing is not applicable because this slice has no app runtime or rendered website.

## Requirement coverage map

| Requirement ID | Covered by | Level | Notes |
|---|---|---|---|
| R1 | T1, T2, T14 | integration | Learner pages 011-017 must exist under `learn/`. |
| R2 | T2, T14 | integration | Curriculum label and navigation split. |
| R3 | T2 | integration | `learn/README.md` is the canonical learner map. |
| R4 | T2, MQA4 | manual | Root README remains project-oriented. |
| R5 | T1, T9 | integration | Required coaching-depth sections. |
| R6 | T3, T9, MQA1 | integration, manual | Concrete visual examples in every lesson. |
| R7 | T3, T10 | integration | Generated examples expected for 011, 012, 013, 017. |
| R8 | T4, T8, MQA1 | integration, manual | Optional/caveated generated examples for 014, 015, 016. |
| R9 | T3, T11 | integration | Generated examples are labeled educational media, not real captures. |
| R10 | T3, T10 | integration | Captions, alt text, text equivalents, and Markdown explanations. |
| R11 | T5, MQA2 | integration, manual | Annotated PNGs used where they clarify decisions, not mechanically. |
| R12 | T5, T10 | integration | Annotation meaning does not depend on color alone. |
| R13 | T6, MQA1 | manual | Lesson 011 objective. |
| R14 | T6, MQA1 | manual | Lesson 012 objective. |
| R15 | T6, MQA1 | manual | Lesson 013 objective. |
| R16 | T7, MQA1 | manual | Lesson 014 objective and timing practice. |
| R17 | T7, T8, MQA1 | manual | Lesson 015 objective and motion caveats. |
| R18 | T7, T8, MQA1 | manual | Lesson 016 `Clarify, Don't Rescue` objective. |
| R19 | T6, MQA1 | manual | Lesson 017 objective. |
| R20 | T8, MQA1 | integration, manual | Motion and editing device-behavior caveats. |
| R21 | T8, T11, MQA1 | integration, manual | Unsupported phone-processing claims remain excluded. |
| R22 | T3, T10 | integration | Generated asset manifest metadata. |
| R23 | T5, T10 | integration | Overlay metadata and text equivalents. |
| R24 | T3, T10 | integration | Prompt files and required fields. |
| R25 | T10, MQA1, MQA2 | integration, manual | Review status gates for generated and annotated assets. |
| R26 | T9, T11 | integration, smoke | Lessons are usable from Markdown without upload, app, account, or renderer. |
| R27 | T11 | smoke | Forbidden scope surfaces excluded. |
| R28 | T1, T2 | integration | Validation distinguishes shells from completed extension lessons. |
| R29 | T1, T2, T3, T5, T10, T11, T13 | integration, smoke | Validation rejects missing content, metadata, links, text equivalents, and forbidden surfaces. |
| R30 | T14 | smoke | `python scripts/validate_all.py` remains broad local command. |

## Example coverage map

| Example | Covered by | Notes |
|---|---|---|
| E1 | T2 | Curriculum map split between Core Foundations and Foundation Extensions. |
| E2 | T1, T6, T9 | Perspective lesson completion and objective. |
| E3 | T4, T8, MQA1 | Motion generated-example caveat. |
| E4 | T5, T10 | Annotation optionality when explanation is enough. |
| E5 | T11, T13 | Use-case guides remain excluded. |

## Edge case coverage

| Edge case | Covered by | Notes |
|---|---|---|
| EC1 | T4, T7, T9 | Timing lesson may use practice-driven comparison instead of generated image. |
| EC2 | T4, T8, MQA1 | Motion blur generated examples must be conceptual and caveated. |
| EC3 | T7, T8, MQA1 | Editing before/after examples must not become preset or app tutorial. |
| EC4 | T5, T10 | Obvious visual difference can skip annotated PNG if text equivalents are complete. |
| EC5 | T5, MQA2 | Subtle visual decision requires annotation or equivalent visual explanation. |
| EC6 | T2, MQA4 | Root README stays project-oriented when curriculum navigation changes. |
| EC7 | T8, T11 | Exact device-behavior examples are deferred to a real-phone sample proposal. |

## Validation commands

| Command ID | Command | Classification | Owner | Owning milestone | First required milestone | Failure behavior | Zero-test behavior | Evidence artifact | Safe mode / side-effect boundary |
|---|---|---|---|---|---|---|---|---|---|
| CMD1 | `python scripts/check_foundation_extensions.py` | planned-for-implementation | implementer | M1 | M1 code-review | Non-zero exit blocks extension completion validation and milestone closeout. | Fails if no lessons 011-017 or extension fixtures are discovered after M1. | terminal output and CI log | Local read-only content, link, prompt, and metadata checks. |
| CMD2 | `python scripts/check_v1_lessons.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks regression closeout for existing V1 completion. | Fails if no V1 lessons are discovered. | terminal output and CI log | Local read-only content checks. |
| CMD3 | `python scripts/validate_lessons.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks lesson-schema closeout. | Fails if no curriculum or lesson metadata is discovered. | terminal output and CI log | Local read-only content checks. |
| CMD4 | `python scripts/check_asset_manifest.py` | existing/configured | implementer | M2 | M2 code-review | Non-zero exit blocks asset-manifest closeout. | Fails if no asset manifest or fixture cases are discovered. | terminal output and CI log | Local read-only asset and metadata checks. |
| CMD5 | `python scripts/check_alt_text.py` | existing/configured | implementer | M2 | M2 code-review | Non-zero exit blocks accessibility metadata closeout. | Fails if no alt-text validation surface is discovered. | terminal output and CI log | Local read-only content and manifest checks. |
| CMD6 | `python scripts/optimize_images.py --check` | existing/configured | implementer | M2 | M2 code-review | Non-zero exit blocks generated-image size closeout. | Prints explicit no-image message before assets exist; fails after extension assets exist if image checks are missing. | terminal output and CI log | Check mode only; no file writes. |
| CMD7 | `python scripts/validate_repo_health.py` | existing/configured | implementer | M1 | M1 code-review | Non-zero exit blocks repository-boundary closeout. | Fails if repository health checks are missing. | terminal output and CI log | Local read-only repository checks. |
| CMD8 | `python scripts/validate_all.py` | existing/configured | implementer | M1 | M1 code-review and final verify | Non-zero exit blocks milestone closeout and final verification. | Fails if aggregate command does not run its configured validators. | terminal output and CI log | Local read-only aggregate validation. |

## Milestone proof map

| Milestone | Required test IDs | Manual proof IDs | Command IDs | Evidence artifacts | Required before | Notes |
|---|---|---|---|---|---|---|
| M1 | T1, T2, T10, T11, T12, T13, T14 | MQA4 | CMD1, CMD2, CMD3, CMD7, CMD8 | terminal output, validator fixtures, changed scripts, navigation files | M1 code-review | Establishes extension shell-vs-complete validation and curriculum map checks before content batches rely on them. |
| M2 | T1, T2, T3, T5, T6, T9, T10, T14 | MQA1, MQA2 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD6, CMD8 | terminal output, lesson files, prompts, assets, overlays, manifest entries, manual review notes | M2 code-review | Proves lessons 011-013 with expected generated examples. |
| M3 | T1, T4, T5, T7, T8, T9, T10, T11, T14 | MQA1, MQA2, MQA3 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD6, CMD8 | terminal output, lesson files, optional prompts/assets, caveat review notes | M3 code-review | Proves lessons 014-016 with timing, motion, editing, and device-behavior caveats. |
| M4 | T1, T2, T3, T5, T6, T9, T10, T12, T13, T14 | MQA1, MQA2, MQA4 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD6, CMD7, CMD8 | terminal output, lesson files, prompts, assets, overlays, manifest entries, link/navigation evidence | M4 code-review | Proves lesson 017 and final V1.1 curriculum consistency. |
| M5 | T14, T15 | MQA5 | CMD8 | final validation output, explain-change record, verify report | verify and PR handoff preparation | Lifecycle closeout only; no new implementation tests unless reviews find a gap. |

## Test cases

### T1. Extension lesson pages exist and contain the completion contract

- Covers: R1, R5, R28, R29, AC1
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Repository after each implementation batch; invalid fixtures for missing page, shell copy, and missing required section.
- Steps: Run extension completion validation against real `learn/011-*` through `learn/017-*` pages and invalid fixtures.
- Expected result: Real completed pages pass after their milestone; missing pages, placeholder copy, missing lesson-depth sections, and broken local links fail with lesson IDs and Markdown paths.
- Failure proves: Validation cannot distinguish learner-ready extension lessons from shells.
- Evidence artifact: terminal output and fixture files.
- Automation location: `scripts/check_foundation_extensions.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T2. Curriculum navigation splits core foundations and extensions

- Covers: R2, R3, R4, R28, R29, E1, EC6, AC3
- Level: integration
- Command IDs: CMD1
- Fixture/setup: `learn/README.md`, root `README.md`, and invalid fixture missing the V1/V1.1 split.
- Steps: Run extension navigation validation and manually inspect root README orientation if it changes.
- Expected result: `learn/README.md` lists 001-010 as Core Foundations and 011-017 as Foundation Extensions; root `README.md` links to the learner path without becoming a competing full index.
- Failure proves: Learners cannot reliably distinguish core from extension lessons.
- Evidence artifact: terminal output, navigation diff, manual review note when root README changes.
- Automation location: `scripts/check_foundation_extensions.py`
- Required by milestone: M1 and M4

### T3. Expected generated examples and prompt traceability

- Covers: R6, R7, R9, R10, R22, R24, AC4
- Level: integration
- Command IDs: CMD1, CMD4
- Fixture/setup: Real asset manifest and prompt files plus invalid fixtures for missing expected generated example, missing prompt reference, and real-capture wording.
- Steps: Run extension completion and asset-manifest validation.
- Expected result: Lessons 011, 012, 013, and 017 have generated educational examples, generated labels, prompt references, provenance notes, license notes, review status, alt text, text equivalents, and lesson references.
- Failure proves: Expected generated examples are not auditable or could be mistaken for real captures.
- Evidence artifact: terminal output, manifest diff, prompt files.
- Automation location: `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`
- Required by milestone: M1 for validator behavior; M2 and M4 for content batches

### T4. Optional generated examples for timing, motion, and editing are caveated

- Covers: R8, R20, R21, E3, EC1, EC2, AC5, AC7
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Lessons 014-016 with and without optional generated examples; invalid fixture that uses generated motion or editing examples without caveats.
- Steps: Run extension completion validation and inspect manual teaching notes for optional generated assets.
- Expected result: Lessons 014-016 can use practice-driven or text-based visual examples; generated examples, if used, include explicit caveats and metadata.
- Failure proves: Optional generated examples can mislead learners about timing, motion, editing, or phone processing.
- Evidence artifact: terminal output and teaching review notes.
- Automation location: `scripts/check_foundation_extensions.py`
- Required by milestone: M1 for validator behavior; M3 for content batch

### T5. Annotated PNG policy and text equivalents

- Covers: R10, R11, R12, R23, E4, EC4, EC5, AC6
- Level: integration
- Command IDs: CMD1, CMD4, CMD5
- Fixture/setup: Real overlays and manifest entries plus invalid fixtures for missing needed annotation, missing overlay entry, missing text equivalent, and color-only annotation description.
- Steps: Run extension completion, asset-manifest, and alt-text validation.
- Expected result: Annotated PNGs exist where needed; when annotation is skipped, captions, alt text, text equivalents, and Markdown explanations still carry the learning point.
- Failure proves: Lessons may show images without accessible explanation or may require unnecessary noisy annotation.
- Evidence artifact: terminal output, overlay files, manifest entries.
- Automation location: `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py`
- Required by milestone: M1 for validator behavior; M2-M4 for content batches

### T6. Lesson-specific visual judgment objectives for 011-013 and 017

- Covers: R13, R14, R15, R19, E2
- Level: manual
- Command IDs: none
- Fixture/setup: Completed learner pages and lesson source files for lessons 011-013 and 017.
- Steps: Review each lesson against its required teaching decision.
- Expected result: Lesson 011 teaches perspective/camera position; 012 teaches shot sizes/storytelling; 013 teaches subject hierarchy; 017 teaches color, contrast, texture, and pattern.
- Failure proves: A lesson may be structurally complete but miss the intended photography concept.
- Evidence artifact: manual teaching review notes.
- Automation location: not automated; concept fit is a reviewer judgment.
- Required by milestone: M2 and M4

### T7. Lesson-specific timing, motion, and editing objectives

- Covers: R16, R17, R18, EC3, AC8
- Level: manual
- Command IDs: none
- Fixture/setup: Completed learner pages and lesson source files for lessons 014-016.
- Steps: Review each lesson against its required teaching decision and scope limits.
- Expected result: Lesson 014 teaches timing and gesture practice; 015 teaches motion choices without exact phone behavior claims; 016 teaches editing as `Clarify, Don't Rescue` without becoming a preset, retouching, beauty-filter, or app tutorial.
- Failure proves: The highest-drift lessons do not preserve OpenPhotoCoach's visual-judgment center.
- Evidence artifact: manual teaching review notes.
- Automation location: not automated; concept fit and drift risk require reviewer judgment.
- Required by milestone: M3

### T8. Device-behavior caveat and unsupported-claim checks

- Covers: R20, R21, EC2, EC7, AC7
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Lessons 014-016 plus invalid fixtures that make generated or synthetic examples sound like exact shutter speed, stabilization, rolling shutter, HDR, night-mode, sharpening, color science, or app-processing evidence.
- Steps: Run extension completion validation and inspect reviewer notes for device-behavior claims.
- Expected result: Motion and editing lessons include caveats where generated examples could otherwise be read as exact phone behavior; invalid uncaveated claims fail or are blocked by manual review.
- Failure proves: Generated examples could mislead learners about real phone camera or editing behavior.
- Evidence artifact: terminal output and teaching review notes.
- Automation location: `scripts/check_foundation_extensions.py`
- Required by milestone: M1 for validator behavior; M3 for completed lessons

### T9. Phone actions, drills, rubrics, diagnostics, reshoot guidance, related lessons, and rule-breaking guidance

- Covers: R5, R6, R26, AC1
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Completed learner pages and content files plus invalid fixtures missing each coaching-depth element.
- Steps: Run extension completion validation.
- Expected result: Each completed lesson includes concrete phone action, no-upload practice drill, self-check rubric, diagnostic questions, reshoot guidance, common mistakes, related lessons, and when-to-break-the-rule guidance.
- Failure proves: The lesson reads as a tip rather than a coaching document.
- Evidence artifact: terminal output and lesson files.
- Automation location: `scripts/check_foundation_extensions.py`
- Required by milestone: M1 for validator behavior; M2-M4 for completed lesson batches

### T10. Review status gates for generated and annotated assets

- Covers: R10, R22, R23, R24, R25, R29
- Level: integration
- Command IDs: CMD1, CMD4, CMD5
- Fixture/setup: Real manifest entries and invalid fixtures with approved status but missing teaching or accessibility/provenance review records.
- Steps: Run extension completion, asset-manifest, and alt-text validation.
- Expected result: Assets cannot be treated as approved for instructional use unless teaching review and accessibility/provenance review are recorded or same-maintainer dual review is explicit.
- Failure proves: Unreviewed generated or annotated assets can appear publishable.
- Evidence artifact: terminal output, manifest entries, review notes.
- Automation location: `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py`
- Required by milestone: M1 for validator behavior; M2-M4 for content batches

### T11. Forbidden scope surfaces remain excluded

- Covers: R9, R21, R26, R27, E5, EC7
- Level: smoke
- Command IDs: CMD1, CMD4, CMD7
- Fixture/setup: Repository tree plus invalid fixtures containing upload, critique, face-analysis, app runtime, backend, real-phone sample, professional-camera, use-case guide, operational translation, or public-sharing surfaces.
- Steps: Run extension completion, asset-manifest, and repository-health validation.
- Expected result: Forbidden files, paths, links, or lesson surfaces fail validation; test fixtures may contain forbidden examples only when the validator intentionally treats them as fixtures.
- Failure proves: The implementation drifted outside the approved documentation-only foundation-extension slice.
- Evidence artifact: terminal output and fixture files.
- Automation location: `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`, `scripts/validate_repo_health.py`
- Required by milestone: M1 and M4

### T12. Existing V1 Core Foundations remain complete

- Covers: R2, R29
- Level: integration
- Command IDs: CMD2, CMD3, CMD8
- Fixture/setup: Existing lessons 001-010 after navigation and link edits.
- Steps: Run V1 lesson, lesson schema, and aggregate validation.
- Expected result: Lessons 001-010 remain complete and schema-valid after extension work.
- Failure proves: Foundation extension work regressed the existing core curriculum.
- Evidence artifact: terminal output.
- Automation location: `scripts/check_v1_lessons.py`, `scripts/validate_lessons.py`, `scripts/validate_all.py`
- Required by milestone: M1-M4

### T13. Link integrity for extension lessons and related lessons

- Covers: R5, R29, E5
- Level: integration
- Command IDs: CMD1
- Fixture/setup: Completed lessons 011-017 with related-lesson links.
- Steps: Run extension completion validation with link checking.
- Expected result: Internal links from lessons 011-017 to prior core lessons and the curriculum map resolve.
- Failure proves: Learners cannot navigate the extension layer from Markdown.
- Evidence artifact: terminal output.
- Automation location: `scripts/check_foundation_extensions.py`
- Required by milestone: M1 for validator behavior; M2-M4 for content batches

### T14. Aggregate validation remains the broad smoke

- Covers: R1, R2, R30, AC10
- Level: smoke
- Command IDs: CMD8
- Fixture/setup: Repository after each milestone.
- Steps: Run `python scripts/validate_all.py`.
- Expected result: Aggregate validation includes existing checks and any new extension checks, then exits zero after each completed milestone.
- Failure proves: The broad local validation command no longer represents repository health for this slice.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_all.py`
- Required by milestone: M1-M4 and final verify

### T15. Lifecycle closeout evidence exists

- Covers: R30
- Level: manual
- Command IDs: CMD8
- Fixture/setup: Completed implementation milestones and final lifecycle artifacts.
- Steps: Inspect final holistic code-review, explain-change, verify report, and PR handoff evidence.
- Expected result: Final closeout records validation evidence and remaining hosted-CI or PR notes without claiming unobserved downstream state.
- Failure proves: The change lacks durable reasoning or verification evidence for PR handoff.
- Evidence artifact: final review record, explain-change, verify report, PR notes.
- Automation location: not automated; lifecycle evidence review.
- Required by milestone: M5

## Fixtures and data

- Negative fixtures should cover missing lesson page, missing required section, shell copy, missing generated example for expected lessons, missing prompt reference, missing alt text, missing text equivalent, missing overlay metadata, uncaveated motion/editing claim, broken internal link, and forbidden scope surface.
- Generated media fixtures should be small synthetic or fixture-only entries when possible; full image generation is not required for validator negative tests.
- Manual review notes should identify lesson ID, asset ID or overlay ID, reviewer, review gate, status, and reason.

## Mocking/stubbing policy

No network, upload, account, or external image-generation service should be mocked because none is in scope.

Validation fixtures may stub asset metadata and minimal image files where needed to test failure modes.

Manual visual review remains real reviewer judgment, not mocked.

## Migration or compatibility tests

Compatibility coverage is limited to proving lessons 001-010 remain complete, existing validation remains green, and root README orientation does not replace `learn/README.md` as the canonical curriculum map.

No data migration, old client, or old API compatibility tests are applicable.

## Observability verification

Validation failures should identify failed lesson IDs, missing sections, broken paths, asset IDs, overlay IDs, prompt paths, or forbidden-surface matches when available.

Review status should be visible through manifest metadata, lesson metadata, or review records.

## Security/privacy verification

Scope-boundary tests cover absence of uploads, critique, face analysis, private storage, public sharing, secrets, API keys, and real-phone sample library surfaces.

Manual review should reject generated examples or copy that imply real-person consent, real capture provenance, or real location evidence.

## Performance checks

Generated and annotated images should pass `python scripts/optimize_images.py --check` after extension assets are introduced.

Aggregate validation should remain local and not require network access, secrets, external services, or image generation.

## Manual QA checklist

| Manual proof ID | Check | Required milestone |
|---|---|---|
| MQA1 | Teaching review confirms each lesson's primary visual decision, generated examples, caveats, and no exact device-behavior overclaim. | M2-M4 |
| MQA2 | Accessibility/provenance review confirms alt text, text equivalents, annotation readability, generated labels, prompt references, provenance, license notes, and review status. | M2-M4 |
| MQA3 | Editing drift review confirms lesson 016 teaches `Clarify, Don't Rescue` and avoids preset, retouching, beauty-filter, app-specific, or automated-editing drift. | M3 |
| MQA4 | Navigation review confirms root README stays project-oriented and `learn/README.md` is the canonical curriculum map. | M1 and M4 |
| MQA5 | Lifecycle closeout review confirms final rationale and verification artifacts match implemented scope. | M5 |

## What not to test

- Do not test website, app, backend, account, upload, or renderer behavior because those are out of scope.
- Do not test real phone camera physics, HDR, rolling shutter, stabilization, sensor noise, night-mode stacking, or app processing because exact device behavior is deferred.
- Do not test professional-camera controls, RAW, flash, studio lighting, or gear-buying behavior.
- Do not test genre-specific use-case guides.
- Do not run external image generation, network calls, or secret-backed services as part of validation.

## Uncovered gaps

None.

## Next artifacts

- Implementation milestone M1.
- Code-review for M1 after implementation and validation evidence.

## Follow-on artifacts

None yet.

## Readiness

Active and ready for test-spec-review.
