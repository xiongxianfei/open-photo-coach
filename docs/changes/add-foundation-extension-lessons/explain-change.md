# Explain Change: Add Foundation-Extension Lessons

## Status

complete

This artifact explains why the foundation-extension change modified each major repository area.

It covers the reviewed implementation range from `1f6f02e` through `1ac5ad4`.

It does not claim final verification, hosted CI success, branch readiness, PR readiness, or release readiness.

## Summary

This change adds seven V1.1 Foundation Extension lessons after the ten V1 Core Foundation lessons.

The extension layer teaches perspective, shot-size storytelling, subject hierarchy, timing, motion, editing judgment, and visual design elements.

The work stays documentation-only, phone-first, no-upload, and Markdown-usable.
It adds learner pages, content-model files, generated educational diagrams where expected, annotated overlays where useful, prompt and manifest metadata, navigation updates, validation, tests/fixtures, and workflow evidence.

## Problem

The existing V1 curriculum covered core composition, light, focus, exposure, background cleanup, and phone lens choice.

It did not yet cover several everyday transfer skills:

- where to stand;
- what shot size to choose;
- what the photo is about;
- when to press the shutter;
- how to handle movement;
- how to edit with restraint;
- how to use color, contrast, texture, and pattern.

The accepted direction was to broaden the curriculum without introducing a website, app, upload flow, AI critique, real-phone sample library, professional-camera layer, translations, or genre-specific guides.

## Decision Trail

| Source | Decision | Effect on diff |
|---|---|---|
| Proposal | Lessons 011-017 are V1.1 Foundation Extensions; lessons 001-010 remain V1 Core Foundations. | Added `v1_1_foundation_extensions` in `content/curriculum.yaml` and split `learn/README.md`. |
| Proposal | Every extension lesson needs concrete visual examples. | Added weak/improved examples to every learner page. |
| Proposal | Generated examples are expected for 011, 012, 013, and 017; optional/caveated for 014-016. | Added generated assets for 011/012/013/017 and used text/practice examples for 014-016. |
| Proposal | Annotated PNGs are used only where they clarify the primary visual decision. | Added overlays for 011/012/013/017; used empty overlay rationale files for 014-016. |
| Proposal | Motion and editing teach conceptual judgment with device-behavior caveats. | Added caveated lessons 015 and 016 and avoided generated motion/editing assets. |
| Spec R1-R6 | Provide learner pages with the full coaching loop and concrete visual examples. | Added `learn/011-*.md` through `learn/017-*.md`. |
| Spec R7-R12, R22-R25 | Keep generated examples auditable and accessible. | Added prompt files, manifest entries, alt text, text equivalents, review statuses, and overlays. |
| Spec R13-R19 | Teach the seven lesson-specific decisions. | Authored the seven lesson pages and content-model files around those primary decisions. |
| Spec R20-R21 | Avoid unsupported exact phone-processing claims. | Used caveats and no generated assets for timing, motion, and editing. |
| Spec R26-R27 | Preserve the no-upload, Markdown-only, no-runtime boundary. | Kept implementation to docs, content, assets, validation, and workflow records. |
| Spec R28-R30 | Validation must distinguish shells from complete lessons and keep `validate_all.py` broad. | Added `scripts/check_foundation_extensions.py`, fixtures, and `validate_all.py` wiring. |
| Architecture assessment | No runtime architecture change required. | No backend, app, persistence, API, account, upload, or service integration was added. |
| Plan | Split implementation into M1 validation/navigation, M2 visual-comparison lessons, M3 caveat-heavy lessons, M4 final design lesson, M5 lifecycle closeout. | Commits and review records follow those milestones. |

## Diff Rationale by Area

| Area | Files | Why changed | Requirements/tests |
|---|---|---|---|
| Learner lessons | `learn/011-*.md` through `learn/017-*.md` | Added the seven learner-facing extension lessons with concept, examples, visual explanation, phone action, drill, rubric, diagnostics, reshoot guidance, common mistakes, related links, and rule-breaking guidance. | R1, R5, R6, R13-R19; T1, T6, T7, T9, T13 |
| Learner map | `learn/README.md` | Made `learn/README.md` the canonical curriculum map with Core Foundations and Foundation Extensions. | R2, R3; T2 |
| Curriculum metadata | `content/curriculum.yaml` | Recorded lessons 011-017 as `v1_1_foundation_extensions`. | R2, R3; T2 |
| Lesson source model | `content/lessons/011-*` through `content/lessons/017-*` | Added structured lesson files, exercises, rubrics, annotations metadata, and prompt files where generated assets exist. | R1, R5, R13-R19, R24; T1, T3, T9 |
| Technique metadata | `content/techniques.yaml` | Registered new lesson techniques so existing lesson validation recognizes the content-model files. | R5; T12 |
| Generated examples | `assets/generated/011-*`, `012-*`, `013-*`, `017-*` | Added selected deterministic educational diagrams for topics where controlled visual comparison is expected. | R7, R9, R10, R22, R25; T3, T10 |
| Annotated overlays | `assets/overlays/011-*`, `012-*`, `013-*`, `017-*` | Added sparse annotated PNGs and overlay metadata where marks clarify viewpoint, shot size, hierarchy, or visual design. | R11, R12, R23; T5 |
| Asset manifest | `assets/manifests/assets.yaml` | Added generated asset and overlay records with file paths, prompt references, provenance, license notes, review status, labels, alt text, text equivalents, and lesson refs. | R22-R25; T3, T5, T10 |
| Extension validator | `scripts/check_foundation_extensions.py` | Added completion, navigation, generated-asset, prompt, overlay, caveat, link, and forbidden-scope checks for the V1.1 layer. | R28, R29; T1-T5, T8-T13 |
| Aggregate validation | `scripts/validate_all.py` | Included the new foundation-extension validator in the broad local smoke command. | R30; T14 |
| Validator fixtures | `tests/fixtures/foundation-extensions/` | Added positive and negative fixtures for missing pages, missing sections, shell copy, generated asset gaps, prompt gaps, alt text, text equivalent, navigation split, and forbidden surfaces. | R28, R29; T1, T2, T3, T5, T10, T11 |
| Workflow records | `docs/changes/add-foundation-extension-lessons/`, `docs/plans/2026-07-09-add-foundation-extension-lessons.md`, `docs/plan.md`, `specs/` | Recorded proposal/spec/test/plan/review decisions, validation evidence, architecture assessment, and current lifecycle state. | T15 |

## Tests Added or Changed

| Test ID | Automation | What it proves | Why this level fits |
|---|---|---|---|
| T1 | `scripts/check_foundation_extensions.py` plus fixtures | Extension pages exist and contain the required completion contract. | Integration-style Markdown/content checks match a documentation curriculum. |
| T2 | `scripts/check_foundation_extensions.py` | `learn/README.md` splits V1 Core Foundations from V1.1 Foundation Extensions. | Navigation is file-based, so direct Markdown validation is sufficient. |
| T3 | `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py` | Expected generated examples and prompt references exist for 011, 012, 013, and 017. | Asset traceability is repository metadata, not runtime behavior. |
| T4 | `scripts/check_foundation_extensions.py` | Lessons 014-016 can use text/practice examples and caveats instead of generated images. | Device-behavior risk is best checked in lesson text and metadata. |
| T5 | `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py` | Annotated overlays have accessible text equivalents and are present where useful. | Accessibility/provenance is manifest and Markdown evidence. |
| T8 | `scripts/check_foundation_extensions.py` | Motion and editing avoid unsupported exact phone-processing claims. | The risk is wording drift, so text validation and review are appropriate. |
| T10 | `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py` | Generated and annotated assets remain in review-gated metadata states. | Prevents unreviewed educational media from appearing approved. |
| T11 | `scripts/check_foundation_extensions.py`, `scripts/check_asset_manifest.py`, `scripts/validate_repo_health.py` | Forbidden scope surfaces remain excluded. | Smoke checks match the documentation-only boundary. |
| T12 | `scripts/check_v1_lessons.py`, `scripts/validate_lessons.py`, `scripts/validate_all.py` | Existing V1 Core Foundations remain complete. | Regression coverage protects the original curriculum. |
| T13 | `scripts/check_foundation_extensions.py` | Internal lesson and related-lesson links resolve. | Markdown link integrity is a direct learner-experience concern. |
| T14 | `scripts/validate_all.py` | Broad local validation includes the new extension checks. | Keeps one aggregate smoke command for handoff and final verify. |
| T15 | Review and lifecycle artifacts | Final review, explanation, verify, and PR handoff evidence exist in the workflow. | Lifecycle evidence is document-driven, not runtime-testable. |

Manual review remains necessary for teaching quality, generated-image usefulness, and final asset approval.
That is why generated and annotated assets remain in `needs-review`.

## Validation Evidence Available Before Final Verify

The following commands passed during milestone implementation and code review:

```sh
python scripts/check_foundation_extensions.py
python scripts/validate_lessons.py
python scripts/check_asset_manifest.py
python scripts/check_alt_text.py
python scripts/optimize_images.py --check
python scripts/check_v1_lessons.py
python scripts/validate_repo_health.py
python scripts/validate_all.py
git diff --check
```

The final holistic code review also reran:

```sh
git diff --check 0e0191e..HEAD
```

Hosted CI status is not claimed here.
Final verification is still a separate downstream stage.

## Review Resolution Summary

There was one material proposal-review finding:

| Finding | Disposition | Evidence |
|---|---|---|
| PR-FEL-001 | resolved | `docs/changes/add-foundation-extension-lessons/review-resolution.md` records that the proposal was amended, proposal-review R2 approved the resolution, and owner acceptance completed. |

Implementation code reviews M1, M2, M3, M4, and final holistic code review all recorded `clean-with-notes` with no material findings.

## Alternatives Rejected

| Alternative | Why rejected |
|---|---|
| Stop after ten core lessons | Leaves practical transfer gaps around viewpoint, storytelling, subject choice, timing, motion, editing, and visual design. |
| Add short text-only tip pages | Too shallow for the established coaching loop and self-check model. |
| Generate images for every extension lesson | Motion, timing, and editing can mislead learners about real phone behavior if shown as synthetic visual proof. |
| Annotate every generated pair | Some comparisons are clear with captions, alt text, text equivalents, and Markdown explanation; automatic annotation would add noise. |
| Build a website, app, upload flow, or AI critique | Out of scope for this curriculum-document slice and introduces privacy/product complexity too early. |
| Add real-phone samples now | Deferred because real samples need consent, metadata, storage, and device-behavior review. |
| Add use-case guides now | Deferred until the reusable foundation-extension layer is stable. |
| Add professional-camera modules now | Would shift away from the phone-first visual-judgment center. |

## Scope Control

The implementation preserved the approved non-goals:

- no website or app runtime;
- no backend, account, database, upload flow, or custom renderer;
- no AI critique, face analysis, public submissions, private photo storage, or learner-photo review;
- no real-phone sample library;
- no professional-camera, RAW, flash, studio, or gear-buying module;
- no operational translations;
- no genre-specific use-case guide pages;
- no generated-image automation service or credentials.

The root `README.md` was already modified before this work and remains outside this change's committed diff.

## Risks and Follow-Ups

Generated examples are intentionally simplified educational diagrams.
They are useful for controlled comparisons, but they are not real phone captures or evidence of exact phone behavior.

Motion and editing exact behavior remains deferred to a later real-phone sample proposal.

Generated and annotated assets remain in `needs-review` until teaching review and accessibility/provenance review approve them for instructional use.

Future follow-ups can add real-phone samples, use-case guides, website rendering, or professional-camera translation only through separate proposals.

## Readiness

Explain-change is complete.

The active plan can hand off to `verify`.

This artifact does not claim final verification, hosted CI success, branch readiness, PR readiness, or release readiness.
