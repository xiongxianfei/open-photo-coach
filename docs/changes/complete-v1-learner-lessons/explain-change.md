# Change Rationale: Complete V1 Learner Lessons

## Summary

This change completes the OpenPhotoCoach V1 learner lesson set.
It expands lessons 004-010 from content-model shells into learner-facing Markdown lessons with generated weak/improved examples, deterministic annotated PNG explanations, phone actions, practice drills, self-check rubrics, common mistakes, prompt traceability, and asset metadata.

It also adds validation that distinguishes complete learner lessons from schema-valid shells.
The validation proves required lesson surfaces, prompt references, manifest metadata, alt text, text equivalents, review gates, broken links, image-size limits, device-behavior caveats, and first-release scope boundaries.

The change remains documentation-only and no-upload.
It does not add an app, backend, upload flow, AI critique, real-phone sample library, professional-camera module, public sharing, operational translation, external credential handling, or image-generation automation.

## Problem

OpenPhotoCoach had a phone-first vision, a ten-lesson V1 curriculum, and three complete starter lessons.
Lessons 004-010 existed as draft shells, so the learner path stopped before the broader V1 foundations: leading lines, foreground depth, framing, negative space, light direction, golden hour versus harsh light, and background cleanup with lens choice.

The accepted goal was to complete those lessons as actual learner experiences, not to build an app or upload-based critique tool.
Each lesson needed to make one visual decision clear enough that a learner could practice it privately with a phone.

## Decision Trail

| Source | Decision | Implementation impact |
|---|---|---|
| Proposal `docs/proposals/2026-07-09-complete-v1-learner-lessons.md` | Complete lessons 004-010 with generated examples, annotated PNGs, phone actions, drills, rubrics, and common mistakes. | Added learner pages, content-model files, generated assets, overlays, prompts, and metadata for lessons 004-010. |
| Proposal option selection | Use one V1 completion initiative executed in topic batches. | Implemented M2 composition lessons 004-007, M3 light lessons 008-009, and M4 background/lens lesson 010 plus index consistency. |
| Spec R1-R8 | Completed lessons require learner pages, source files, generated pairs, annotated PNGs, deterministic annotations, and clear instructional variables. | Added the lesson content and asset surfaces, with annotations drawn after generation rather than embedded in base images. |
| Spec R9-R15 | Each lesson has a specific visual-judgment objective. | Wrote lesson-specific content for leading lines, depth, framing, negative space, light direction, golden hour/harsh light, and background cleanup/lens choice. |
| Spec R16, R19 | Generated images must not imply real phone captures or exact device physics. | Added generated-media labels, prompt constraints, manifest provenance, and caveats for light and lens-choice lessons. |
| Spec R17-R23 | Assets require prompt traceability, metadata, alt text, text equivalents, and readable semantic annotations. | Updated `assets/manifests/assets.yaml`, prompt files, `annotations.yaml`, and overlay PNGs. |
| Spec R24-R27 | Lessons must end in phone-feasible practice and private self-review. | Added concrete phone actions, no-upload drills, rubrics, and common mistakes to each completed lesson. |
| Spec R28-R29 | Generated examples and overlays must remain not-yet-published until review gates are recorded. | Kept new asset and lesson statuses at `needs-review`. |
| Spec R30-R33 | Validation must prove completion and preserve first-release boundaries. | Added `scripts/check_v1_lessons.py` and wired it into `scripts/validate_all.py`. |
| Spec R34 | Starter lessons 001-003 must not regress during consistency work. | Kept their content intact and used `scripts/check_seed_lessons.py` in final review validation. |
| Architecture assessment | No new runtime or architecture surface is required. | Kept the work in docs, content, assets, scripts, tests, and lifecycle records. |

## Diff Rationale By Area

| Area / files | Change | Reason | Source artifact | Test / evidence |
|---|---|---|---|---|
| `learn/004-leading-lines.md` through `learn/010-background-cleanup-lens-choice.md` | Added complete learner-facing pages. | Give learners a direct, readable lesson path with examples, annotations, phone actions, drills, rubrics, and common mistakes. | R1, R2, R9-R15, R24-R27 | `python scripts/check_v1_lessons.py`; final holistic code review |
| `learn/README.md`, `README.md` | Updated learner entry points to list the full ten-lesson V1 path. | Make the completed learner interface discoverable without exposing contributor internals first. | Proposal G-01, R1, M4 consistency pass | Link and completion validation |
| `content/lessons/004-*` through `content/lessons/010-*` | Expanded lesson source files, exercises, rubrics, metadata, annotations, and prompts. | Keep contributor-facing source aligned with learner pages and generated assets. | R3, R20, R24-R27 | `python scripts/validate_lessons.py`; `python scripts/check_v1_lessons.py` |
| `assets/generated/004-*` through `assets/generated/010-*` | Added weak and improved generated PNG examples. | Provide controlled visual comparisons for one lesson variable at a time. | R4, R7, R8, proposal G-02 | Manual image review; image-size validation |
| `assets/overlays/004-*` through `assets/overlays/010-*` | Added deterministic annotated PNG explanations. | Make visual decisions legible with reference lines, subject markers, distraction markers, light arrows, and layer/frame cues. | R5, R6, R21-R23 | Manual overlay review; `python scripts/check_alt_text.py` |
| `assets/manifests/assets.yaml` | Added generated asset and overlay entries for lessons 004-010. | Preserve source type, prompt reference, provenance, license, review status, alt text, generated labels, lesson refs, and overlay text equivalents. | R17-R19, R22, R28-R29 | `python scripts/check_asset_manifest.py`; `python scripts/check_alt_text.py` |
| `scripts/check_v1_lessons.py` | Added V1 completion-contract validation. | Distinguish shell-valid lessons from learner-ready lessons and reject missing surfaces or forbidden first-release scope. | R30-R32 | Fixture-backed validator run |
| `scripts/validate_all.py` | Added the V1 completion validator to the aggregate command. | Preserve `python scripts/validate_all.py` as the broad local validation command. | R33 | `python scripts/validate_all.py` |
| `tests/fixtures/complete-v1-lessons/*` | Added valid and invalid fixture cases. | Prove completion, missing data, broken links, oversized assets, review gates, uncaveated device behavior, and forbidden surfaces directly. | T1-T4, T8, T10-T14 | `python scripts/check_v1_lessons.py` |
| `docs/proposals/2026-07-09-complete-v1-learner-lessons.md` | Recorded accepted product/content decision. | Preserve problem, goals, options, non-goals, scope, risks, and readiness before specification. | Proposal workflow | Proposal review approved |
| `specs/complete-v1-learner-lessons.md` | Added approved contract for completed lessons. | Make lesson, asset, validation, scope, privacy, accessibility, and review-gate behavior testable. | Spec workflow | Spec review approved |
| `specs/complete-v1-learner-lessons.test.md` | Added requirement-to-proof map and validation commands. | Make automated and manual proof obligations explicit before implementation. | Test-spec workflow | Test-spec review approved |
| `docs/changes/complete-v1-learner-lessons/*`, `docs/plans/2026-07-09-complete-v1-learner-lessons.md`, `docs/plan.md` | Added and updated lifecycle records, review records, review resolution, and plan state. | Preserve staged implementation, review findings, resolution, validation evidence, and current handoff. | Workflow artifacts | Code reviews M1-M4 and final holistic review |

## Tests Added Or Changed

| Test / proof surface | What it proves | Why this level is appropriate |
|---|---|---|
| `scripts/check_v1_lessons.py` | Completed lessons 004-010 have learner pages, aligned content files, generated pairs, prompt references, annotated PNGs, metadata, caveats, review statuses, valid links, and no forbidden surfaces. | Integration validation is appropriate because the contract spans Markdown, metadata, prompts, assets, and repository paths. |
| `tests/fixtures/complete-v1-lessons/valid` | A minimal complete lesson passes the V1 completion contract. | Fixture proof prevents validation from depending only on the real repository state. |
| Invalid fixture cases | Missing learner page, shell copy, missing content file, missing generated pair, missing annotated PNG, missing prompt reference or fields, missing overlay text equivalent, missing review gates, uncaveated device behavior, broken link, oversized asset, and forbidden surface cases fail with stable codes. | Direct negative proof is required for named edge cases and validator error paths. |
| `scripts/validate_all.py` update | The new V1 validator participates in broad local validation. | The spec requires the aggregate command to remain the broad local command. |
| Existing validators | `validate_lessons.py`, `check_asset_manifest.py`, `check_alt_text.py`, `optimize_images.py --check`, `check_seed_lessons.py`, and `validate_repo_health.py` still pass. | Compatibility and regression checks are enough because this slice does not add runtime behavior. |
| Manual image and overlay review | Generated examples teach the intended visual decision, base images lack embedded teaching marks, and overlays are readable with text equivalents. | Visual teaching quality and annotation readability require human judgment. |

## Validation Evidence Available Before Final Verify

The following commands passed during final holistic code review:

```sh
python -m py_compile scripts/check_v1_lessons.py scripts/validate_all.py scripts/validate_lessons.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py scripts/check_seed_lessons.py scripts/validate_repo_health.py
python scripts/check_v1_lessons.py
python scripts/validate_lessons.py
python scripts/check_asset_manifest.py
python scripts/check_alt_text.py
python scripts/optimize_images.py --check
python scripts/check_seed_lessons.py
python scripts/validate_repo_health.py
python scripts/validate_all.py
```

Manual evidence is recorded in milestone reviews and final holistic code review.
It includes direct inspection of generated examples and annotated PNGs, including the corrected lesson 004 leading-lines overlay and the full lesson 004-010 overlay contact sheet.

Hosted CI and final verify have not been claimed by this artifact.

## Review Resolution Summary

Material review findings: 3 total.

| Finding | Disposition | Resolution artifact |
|---|---|---|
| CR-M1-001 | resolved | `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r3.md` |
| CR-M1-002 | resolved | `docs/changes/complete-v1-learner-lessons/reviews/code-review-m1-r3.md` |
| CR-M2-001 | resolved | `docs/changes/complete-v1-learner-lessons/review-resolution.md`, then `docs/changes/complete-v1-learner-lessons/reviews/code-review-m2-r2.md` |

Final holistic code review recorded `clean-with-notes` with no material findings in `docs/changes/complete-v1-learner-lessons/reviews/code-review-final-r1.md`.
No `needs-decision` finding remains open.

## Alternatives Rejected

| Alternative | Why it was not used |
|---|---|
| Leave the repository after three starter lessons | The accepted proposal identified the short learner path as the current blocker to proving V1 value. |
| Text-only lesson expansion | The vision and proposal require visual examples, annotations, and practice loops, not another static tip collection. |
| Unannotated generated-image gallery | This would drift toward visual browsing and weaken the coaching mechanism. |
| Build a site or app first | Rendering can follow later; this slice needed a complete content model and lesson set first. |
| Add user photo upload or AI critique | That would introduce privacy, consent, storage, safety, and accuracy obligations outside the accepted no-upload scope. |
| Store real phone samples now | Real samples need separate consent, metadata, and privacy policy work. |
| Add professional-camera modules | The V1 promise is phone-first; advanced devices remain a future translation layer. |

## Scope Control

This change preserves the non-goals:

- no mobile app, web app, static site renderer, backend, account flow, or runtime service;
- no user photo upload, user photo storage, AI critique, face analysis, or public sharing;
- no real phone sample library;
- no professional-camera or studio-production module;
- no operational translations;
- no image-generation automation or credentials;
- no claim that generated examples are real phone captures;
- no claim that generated examples prove exact camera physics.

Generated examples and overlays remain `needs-review`.
That status is intentional: the work is complete for the V1 lesson-completion implementation, but the assets are not marked approved for instructional publication under the review-gate policy.

## Risks And Follow-Ups

| Risk / follow-up | Status |
|---|---|
| Generated-image teaching quality is partly manual. | Mitigated by milestone reviews and final holistic review; future publication approval should keep teaching and accessibility/provenance gates separate. |
| Lesson 010 has a denser comparison overlay than most lessons. | Accepted in review because the diagnostic comparison needs red distraction markers plus subject and tighter-frame cues, and the meaning is backed by text equivalents. |
| Existing lessons 001-003 use older `What Changed` / `Self-Check` headings while lessons 004-010 use newer headings. | Seed lesson validation passes and the proposal allowed only small consistency edits; a later UX polish proposal can standardize headings if desired. |
| Final verify is still pending. | This artifact hands off to `verify`; it does not claim final verification, branch readiness, PR readiness, hosted CI status, or release readiness. |

## Current Handoff

The active plan is still `Active`.
All implementation milestones M1-M4 are closed, and final holistic code review is complete.

Current next stage: `verify`.
Final closeout remains incomplete until verify and PR handoff are recorded.
