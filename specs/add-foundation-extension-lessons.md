# Add Foundation-Extension Lessons Spec

## Status

approved

## Related proposal

- `docs/proposals/2026-07-09-add-foundation-extension-lessons.md`
- `docs/changes/add-foundation-extension-lessons/reviews/proposal-review-r2.md`

## Goal and context

OpenPhotoCoach will add seven V1.1 Foundation Extension lessons after the ten V1 Core Foundations.

The change expands the phone-first, documentation-only curriculum with practical visual-judgment decisions that are not fully covered by lessons 001-010.

The change is content, asset, navigation, and validation work.

It is not a website, app, upload service, critique workflow, real-phone sample library, professional-camera expansion, or genre-specific guide set.

## Glossary

| Term | Meaning |
|---|---|
| V1 Core Foundations | Lessons 001-010. |
| V1.1 Foundation Extensions | Lessons 011-017 added by this change. |
| Concrete visual example | A weak/improved comparison, generated sequence, annotated generated image, text-based scene comparison, practice-driven learner comparison, or later real-phone sample. |
| Generated educational example | An image generated for teaching a controlled visual concept, not a real smartphone capture or user photo. |
| Annotated PNG | A deterministic PNG derived from a base image or comparison image with sparse teaching marks. |
| Device-behavior caveat | Text that warns learners that generated examples teach visual judgment and are not evidence of exact phone processing or camera physics. |
| Canonical curriculum map | `learn/README.md`, which lists the learner path. |

## Examples first

Example E1: V1.1 navigation
Given a learner opens `learn/README.md`
When they inspect the curriculum map
Then lessons 001-010 appear as Core Foundations and lessons 011-017 appear as Foundation Extensions.

Example E2: perspective lesson
Given a learner opens `learn/011-perspective-camera-position.md`
When they read the lesson
Then they see how moving the phone higher, lower, closer, farther, left, or right changes visual relationships before cropping or settings.

Example E3: generated example policy
Given lesson 015 uses a generated freeze-versus-blur comparison
When the learner reads the explanation
Then the lesson states that generated examples are conceptual coaching aids and do not prove exact phone motion, stabilization, shutter, low-light, or processing behavior.

Example E4: annotation policy
Given a generated comparison has an obvious visual difference
When the lesson explains it clearly in Markdown with caption, alt text, and text equivalent
Then an annotated PNG is optional rather than required.

Example E5: no genre-guide drift
Given the extension lesson set is complete
When a reviewer inspects the learner path
Then it contains foundation lessons 011-017 and does not add portraits, food, travel, street, landscapes, architecture, pets, products, or night-scene guide pages.

## Requirements

| ID | Requirement |
|---|---|
| R1 | The system MUST provide learner-facing Markdown pages for lessons 011-017 under `learn/`. |
| R2 | Lessons 011-017 MUST be labeled and navigated as V1.1 Foundation Extensions, while lessons 001-010 remain V1 Core Foundations. |
| R3 | `learn/README.md` MUST be the canonical curriculum map and MUST split the learner path into Core Foundations and Foundation Extensions. |
| R4 | The root `README.md` SHOULD remain project-oriented and link to the learning path without becoming a competing full curriculum index. |
| R5 | Each extension lesson MUST include a stable lesson ID, title, primary teaching decision, concept explanation, weak and improved example, visual explanation, phone action, practice drill, self-check rubric, diagnostic questions, reshoot guidance, common mistakes, related lessons, and when-to-break-the-rule guidance. |
| R6 | Each extension lesson MUST include concrete visual examples. |
| R7 | Generated educational examples MUST be expected for lessons 011, 012, 013, and 017. |
| R8 | Generated educational examples for lessons 014, 015, and 016 MUST be optional, selective, and caveated when used. |
| R9 | Each generated educational example MUST be labeled as generated educational media and MUST NOT be described as a real phone capture, learner photo, real sample, or camera-physics proof. |
| R10 | Generated example pairs or sequences MUST include captions, meaningful alt text, text equivalents, and Markdown explanations. |
| R11 | Annotated PNGs MUST be used when they clarify the primary visual decision and MUST NOT be required mechanically for every generated pair. |
| R12 | Annotated PNG meaning MUST NOT depend on color alone; adjacent lesson text or metadata MUST provide text equivalents for teaching marks. |
| R13 | Lesson 011 MUST teach perspective and camera position as decisions about phone height, distance, and side-to-side movement before cropping or settings. |
| R14 | Lesson 012 MUST teach wide, medium, close-up, and detail shot sizes as storytelling decisions, not only crops. |
| R15 | Lesson 013 MUST teach subject selection and visual hierarchy so the main subject and supporting elements are clear. |
| R16 | Lesson 014 MUST teach timing, gesture, expression, alignment, light, movement, and burst practice as real-world timing decisions. |
| R17 | Lesson 015 MUST teach motion choices: freeze movement, show movement, use burst, pan intentionally, hold steady, and avoid unwanted blur when needed. |
| R18 | Lesson 016 MUST teach editing basics as `Clarify, Don't Rescue`: crop, straighten, exposure, highlights, shadows, contrast, white balance, saturation restraint, sharpening restraint, and subject clarification. |
| R19 | Lesson 017 MUST teach color, tonal contrast, repetition, texture, and pattern as visual design tools for emphasis, separation, and mood. |
| R20 | Lessons 015 and 016 MUST include device-behavior caveats when generated or synthetic examples could be mistaken for exact phone behavior. |
| R21 | Lessons 014, 015, and 016 MUST avoid unsupported exact claims about shutter speed, stabilization, rolling shutter, sensor noise, night-mode stacking, HDR processing, sharpening, color science, or app-specific processing. |
| R22 | Each generated asset entry MUST include source type, file path, prompt reference, provenance note, license note, review status, alt text, generated educational label, and lesson reference. |
| R23 | Each annotated overlay entry MUST include file path, lesson reference, alt text, text equivalent, and review status. |
| R24 | Prompt files for generated examples MUST include lesson ID, purpose, asset target, prompt text, negative constraints, status, and review notes. |
| R25 | New generated examples and annotated PNGs MUST remain in a not-yet-published review status until teaching review and accessibility/provenance review are recorded. |
| R26 | Each extension lesson MUST be usable directly from Markdown without an account, upload, website, custom renderer, app runtime, paid gear, or public sharing. |
| R27 | The implementation MUST NOT introduce a website, app runtime, backend, account system, upload flow, AI critique, face analysis, real-phone sample library, professional-camera module, operational translation, or genre-specific use-case guide. |
| R28 | Validation MUST be able to distinguish extension lesson shells from completed V1.1 extension lessons. |
| R29 | Validation MUST reject missing learner pages, missing content-model entries, missing required sections, missing required generated examples for lessons 011, 012, 013, and 017, missing required metadata, broken links, missing alt text, missing text equivalents, and forbidden scope surfaces. |
| R30 | `python scripts/validate_all.py` MUST remain the broad local validation command. |

## Inputs and outputs

Inputs:

- Accepted proposal and approved proposal-review record.
- Existing V1 Core Foundation curriculum and completed lessons 001-010.
- Lesson copy for lessons 011-017.
- Prompt files and selected generated educational assets where used.
- Annotated PNGs where they clarify visual decisions.
- Asset manifest and overlay metadata.
- Validation scripts and fixtures.

Outputs:

- Learner-facing Markdown pages for lessons 011-017.
- Content-model lesson files for lessons 011-017.
- Updated `learn/README.md` curriculum map.
- Optional root `README.md` orientation link updates.
- Generated educational assets for expected lessons and optional/caveated generated assets where useful.
- Annotated PNG overlays where helpful.
- Updated asset manifest metadata, prompt files, alt text, text equivalents, review status, and validation.

## State and invariants

- Lessons 001-010 remain V1 Core Foundations.
- Lessons 011-017 are V1.1 Foundation Extensions.
- Core learning remains no-upload and documentation-first.
- Generated images remain instructional assets, not learner photos or device-behavior evidence.
- Device-dependent behavior remains caveated or deferred to a later real-phone sample proposal.
- Use-case guides remain out of scope until foundation extensions stabilize.

## Error and boundary behavior

- A missing lesson 011-017 learner page causes validation failure after this spec is implemented.
- A completed extension lesson missing the required coaching-depth sections causes validation failure.
- A lesson 011, 012, 013, or 017 missing expected generated examples causes validation failure unless the spec is revised.
- A generated example described as a real phone capture causes validation failure.
- A generated or annotated asset without required metadata, alt text, or text equivalent causes validation failure.
- A motion or editing lesson that implies exact phone behavior without caveat causes validation or manual review failure.
- A root README change that replaces project orientation with a full competing curriculum index fails review.
- A forbidden website, app, backend, upload, critique, real-phone sample, professional-camera, translation, or use-case guide surface fails validation or review.

## Compatibility and migration

Existing lesson IDs 001-010, learner pages, content-model files, generated assets, overlays, prompts, and validation behavior remain compatible.

The change extends the curriculum and validation rules without replacing the V1 Core Foundations.

Any validation tightening should preserve current completed V1 behavior for lessons 001-010.

## Observability

Validation output MUST identify failed lesson IDs, missing section names, broken paths, asset IDs, overlay IDs, prompt paths, or forbidden-surface matches when available.

Manual teaching review and accessibility/provenance review status MUST be visible in metadata or review records for generated and annotated assets.

## Security and privacy

The extension lessons MUST NOT collect, store, request, upload, analyze, publish, or critique learner photos.

The change MUST NOT introduce secrets, API keys, upload endpoints, face analysis, public sharing, private photo storage, or generated-image automation credentials.

Generated examples MUST NOT imply real-person consent, real capture provenance, or real location evidence.

## Accessibility and UX

Learner-facing pages MUST use readable Markdown, stable headings, direct image references, and practical phone actions.

Image alt text MUST communicate the educational point rather than only describing visible objects.

Annotated PNGs MUST have text equivalents in metadata or adjacent Markdown.

Lessons MUST NOT rely on color alone to communicate annotation meaning.

## Performance expectations

Generated and annotated image files MUST remain below the configured per-file asset-size limit.

Validation SHOULD run locally through `python scripts/validate_all.py` without requiring network access, image generation, external services, or secrets.

The repository SHOULD store selected final assets rather than unnecessary generated variants.

## Edge cases

EC1. Lesson 014 has a useful practice-driven comparison but no generated image.
The lesson can be complete if it includes concrete visual examples, timing drills, and caveats.

EC2. Lesson 015 uses generated motion blur.
The lesson must frame the image as conceptual, not proof of phone shutter, stabilization, or panning performance.

EC3. Lesson 016 shows a before/after edit.
The lesson must teach clarification and restraint, not presets, retouching, automated editing, beauty filters, or app-specific workflow.

EC4. A generated pair is obvious without annotation.
An annotated PNG is optional if caption, alt text, text equivalent, and Markdown explanation make the learning point clear.

EC5. A visual decision is subtle.
An annotated PNG or equivalent explicit visual explanation is required.

EC6. `README.md` already contains curriculum material.
Changes should keep the root README project-oriented and put the canonical learner map in `learn/README.md`.

EC7. A future real-phone sample is needed to teach exact behavior.
The exact device-behavior example is deferred to a separate real-phone sample proposal.

## Non-goals

- Building a website, app, static renderer, backend, dashboard, account system, or upload flow.
- Adding AI critique, face analysis, public submissions, private photo storage, or learner-photo review.
- Creating a real-phone sample library in this slice.
- Teaching exact device behavior with generated images.
- Adding professional-camera, manual exposure, RAW, flash, studio-lighting, lens-buying, or camera-system lessons.
- Adding genre-specific use-case guides.
- Creating operational translations.
- Changing licensing, governance, contribution policy, or release policy.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | A reviewer can open `learn/011-perspective-camera-position.md` through `learn/017-color-contrast-texture-pattern.md` and find the required extension lesson structure in each page. |
| AC2 | A reviewer can inspect `content/lessons/011-*` through `content/lessons/017-*` and find aligned content-model files for each lesson. |
| AC3 | `learn/README.md` lists lessons 001-010 as Core Foundations and lessons 011-017 as Foundation Extensions. |
| AC4 | Lessons 011, 012, 013, and 017 include generated educational examples with required prompt, manifest, alt-text, text-equivalent, review-status, and provenance metadata. |
| AC5 | Lessons 014, 015, and 016 either use optional generated examples with caveats and metadata or provide another concrete visual example format accepted by the spec. |
| AC6 | Annotated PNGs exist where the primary visual decision is not obvious and all annotated PNGs include text equivalents. |
| AC7 | Lessons 015 and 016 include device-behavior caveats and avoid exact phone-processing claims. |
| AC8 | Lesson 016 frames editing as `Clarify, Don't Rescue` and does not become a preset, retouching, beauty-filter, or app-specific tutorial. |
| AC9 | Validation rejects missing lesson pages, missing required sections, missing expected generated examples, missing metadata, missing alt text, missing text equivalents, broken links, and forbidden scope surfaces. |
| AC10 | `python scripts/validate_all.py` passes after implementation. |

## Open questions

None.

## Next artifacts

- `docs/changes/add-foundation-extension-lessons/architecture-assessment.md`
- `docs/plans/2026-07-09-add-foundation-extension-lessons.md`
- `specs/add-foundation-extension-lessons.test.md`

## Follow-on artifacts

None yet.

## Readiness

Approved by spec-review and ready for architecture assessment and planning.
