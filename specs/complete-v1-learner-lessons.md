# Complete V1 Learner Lessons Spec

## Status

approved

## Related proposal

- `docs/proposals/2026-07-09-complete-v1-learner-lessons.md`
- `docs/changes/complete-v1-learner-lessons/reviews/proposal-review-r1.md`

## Goal and context

OpenPhotoCoach will complete its V1 learner lesson set by expanding lessons 004-010 from draft shells into complete learner-facing lessons.
The completed set will preserve the phone-first, documentation-only, no-upload product shape.

The change is content and validation work.
It is not an app, website, upload service, critique workflow, real-phone sample library, or professional-camera expansion.

## Glossary

| Term | Meaning |
|---|---|
| V1 lesson | One of the ten lessons listed in `content/curriculum.yaml` for `open-photo-coach-v1`. |
| Completed learner lesson | A lesson with learner-facing Markdown, content-model files, generated examples, at least one annotated PNG, phone action, drill, rubric, common mistakes, metadata, and validation coverage. |
| Base generated example | A generated educational image without in-image teaching marks, labels, arrows, watermarks, camera UI, or fake phone frame. |
| Annotated PNG | A deterministic PNG derived from a base image or comparison image with sparse teaching marks such as guide lines, subject boxes, light arrows, layer markers, or distraction markers. |
| Instructional variable | The one primary visual decision that differs between a weak and improved example pair. |
| Device-behavior caveat | Text that warns learners that generated images teach broad visual judgment and are not proof of exact phone camera processing or camera physics. |
| Teaching review | Manual review for visual lesson clarity, single-variable comparison, generated-image artifacts, and camera-physics honesty. |
| Accessibility/provenance review | Manual review for generated-media labeling, prompt traceability, manifest metadata, alt text, text equivalents, license notes, and annotation readability. |

## Examples first

Example E1: completed leading-lines lesson
Given a learner opens `learn/004-leading-lines.md`
When they read the lesson
Then they see a weak generated example, an improved generated example, an annotated PNG showing lines leading toward the subject, a concrete phone action, a practice drill, a self-check rubric, and common mistakes.

Example E2: generated example remains traceable
Given a generated image is referenced by lesson 006
When a reviewer inspects `assets/manifests/assets.yaml`
Then the asset entry identifies it as generated, links to its prompt file, records provenance and license notes, includes alt text, and does not describe it as a real phone capture.

Example E3: weak image annotation is optional
Given lesson 007 has a clear weak example and an improved example
When the lesson is reviewed
Then the improved example has an annotated PNG, and the weak example may remain unannotated unless the failure mode needs diagnostic callouts.

Example E4: light lesson caveat
Given lesson 009 compares harsh light and golden-hour light
When the lesson explains the generated images
Then it teaches visible light judgment and includes a caveat if the copy might otherwise imply exact phone HDR, sensor, night-mode, flare, or exposure-processing behavior.

Example E5: no upload behavior
Given the completed V1 lesson set is inspected
When files, links, lesson text, and validation surfaces are checked
Then there is no user photo upload, AI critique, face analysis, backend, app runtime, real-photo sample library, or professional-camera module.

## Requirements

| ID | Requirement |
|---|---|
| R1 | The system MUST provide learner-facing Markdown pages for lessons 004-010 under `learn/`. |
| R2 | Each learner-facing lesson page for lessons 004-010 MUST follow the V1 learning loop: concept, weak example, improved example, annotated explanation, phone action, practice drill, self-check rubric, and common mistakes. |
| R3 | Each lesson 004-010 MUST have aligned content-model files under `content/lessons/<lesson-id>/`, including `lesson.md`, `lesson.yaml`, `exercises.md`, `rubric.md`, and `annotations.yaml`. |
| R4 | Each completed lesson 004-010 MUST include at least one weak base generated example and one improved base generated example, unless a justified exception is recorded in the lesson metadata. |
| R5 | Each completed lesson 004-010 MUST include at least one annotated PNG referenced from the learner-facing lesson page and from asset or overlay metadata. |
| R6 | Annotated PNGs MUST be deterministic post-generation assets and MUST NOT rely on `imagegen` to create exact teaching marks, labels, arrows, or grid lines. |
| R7 | Base generated examples MUST NOT contain in-image text, arrows, teaching labels, watermarks, camera UI, or fake phone frames. |
| R8 | Each weak/improved generated image pair SHOULD change one primary instructional variable; secondary differences MUST NOT obscure the lesson objective. |
| R9 | Lesson 004 MUST teach leading lines as a phone-positioning decision where scene geometry guides attention toward the subject. |
| R10 | Lesson 005 MUST teach foreground depth as a layer decision where foreground, subject, and background create depth without hiding the subject. |
| R11 | Lesson 006 MUST teach framing within a frame as a decision to use scene elements to contain or emphasize the subject. |
| R12 | Lesson 007 MUST teach negative space as a deliberate subject-emphasis decision, not as empty space by accident. |
| R13 | Lesson 008 MUST teach light direction as a visible subject-emphasis decision across front, side, and backlight. |
| R14 | Lesson 009 MUST teach golden hour versus harsh light as a practical light-choice and adaptation lesson, not as a universal rule. |
| R15 | Lesson 010 MUST teach background cleanup and phone lens choice as ways to reduce distraction and improve subject separation. |
| R16 | Lessons 008, 009, and 010 MUST include device-behavior caveats when generated examples could otherwise be read as proof of exact phone camera physics or processing. |
| R17 | Each generated asset entry MUST include source type, file path, prompt reference, provenance notes, license notes, review status, alt text, generated educational label, and lesson references. |
| R18 | Each annotated PNG overlay entry MUST include file path, lesson references, alt text, text equivalent, and review status. |
| R19 | Generated examples MUST be labeled as generated educational examples and MUST NOT be described as real smartphone captures, user photos, or real phone samples. |
| R20 | Prompt files for each generated example MUST be stored beside the relevant lesson content and MUST include purpose, lesson ID, asset target, prompt text, negative constraints, review notes, and status. |
| R21 | Each annotated PNG SHOULD use the established semantic annotation vocabulary: yellow for subject/focal area, blue for guide or structure lines, red for distractions or problems, and labeled arrows or markers for light, depth, framing, negative space, and edge issues. |
| R22 | Annotated PNG meaning MUST NOT depend on color alone; learner-facing Markdown or manifest text equivalents MUST explain the teaching marks. |
| R23 | Most annotated PNGs SHOULD contain one to three teaching marks; a denser annotation MUST be justified by lesson clarity. |
| R24 | Each completed lesson MUST include a concrete phone action that can be performed with common phone controls or physical positioning. |
| R25 | Each completed lesson MUST include a practice drill that can be completed without account creation, upload, paid gear, app runtime, or public sharing. |
| R26 | Each completed lesson MUST include a self-check rubric that lets learners evaluate private before/after attempts. |
| R27 | Each completed lesson MUST include common mistakes with practical correction guidance. |
| R28 | New generated examples and annotated PNGs MUST remain `needs-review` or an equivalent not-yet-published status until teaching review and accessibility/provenance review are recorded. |
| R29 | A generated example may be approved for instructional use only after teaching review and accessibility/provenance review both pass or are explicitly recorded as performed by the same maintainer. |
| R30 | Validation MUST be able to distinguish a schema-valid lesson shell from a completed V1 learner lesson for lessons 004-010. |
| R31 | Validation MUST reject missing learner pages, missing generated example pairs, missing annotated PNGs, missing prompt references, missing manifest metadata, missing alt text, missing text equivalents, broken Markdown links, and oversized generated assets for completed V1 lessons. |
| R32 | Validation MUST preserve first-release scope boundaries by rejecting app runtime, backend, upload, AI critique, face analysis, real-phone sample library, and professional-camera module surfaces in this slice. |
| R33 | The completed lesson set MUST keep `python scripts/validate_all.py` as the broad local validation command. |
| R34 | Lessons 001-003 MAY receive small consistency edits, but their learner value and existing complete status MUST NOT regress. |
| R35 | The implementation SHOULD proceed in topic batches: composition lessons 004-007, light lessons 008-009, and lesson 010 plus a consistency pass. |

## Inputs and outputs

Inputs:

- Accepted proposal and proposal-review record.
- Existing V1 curriculum and lesson shells.
- Prompt files for generated examples.
- High-quality generated image files.
- Deterministic annotated PNG files.
- Asset manifest entries.
- Lesson Markdown and metadata.
- Manual review notes or review status fields.

Outputs:

- Learner-facing pages for lessons 004-010.
- Completed content-model files for lessons 004-010.
- Generated weak and improved example images for lessons 004-010.
- Annotated PNG explanations for lessons 004-010.
- Updated asset manifest metadata.
- Updated validation capable of proving V1 lesson completion.
- Validation output from existing and new checks.

## State and invariants

- V1 contains exactly the ten lesson IDs already listed in `content/curriculum.yaml`.
- Lessons 004-010 move from shell state to completed learner lesson state only when the completion contract passes.
- Core learning remains no-upload.
- Generated examples remain instructional assets and not evidence of real phone capture or exact camera physics.
- Prompt traceability is preserved for every generated example.
- Accessibility metadata is present when image assets are introduced.
- Lessons 001-003 remain complete after any consistency pass.

## Error and boundary behavior

- A missing learner-facing lesson page for 004-010 causes validation failure after this spec is implemented.
- A completed lesson with shell copy such as `Concept shell` causes validation failure.
- A completed lesson without weak and improved generated examples causes validation failure unless the spec-defined exception field is present and justified.
- A completed lesson without an annotated PNG causes validation failure.
- A generated image without a prompt file or manifest entry causes validation failure.
- An annotated PNG without alt text or text equivalent causes validation failure.
- A generated example described as a real phone capture causes validation failure.
- A light or lens-choice lesson that implies exact phone camera behavior without a caveat causes validation failure or manual review failure.
- A forbidden upload, critique, backend, app runtime, real-photo sample, or professional-camera surface causes validation failure.
- A generated or annotated image above the configured asset-size limit causes validation failure.

## Compatibility and migration

Existing lesson IDs, curriculum order, licensing, generated-media labeling, and no-upload scope remain compatible.
The change extends the current content model instead of replacing it.

Existing validators may be strengthened or extended.
Any new completion validator should preserve current bootstrap validation behavior for lessons 001-003 and should not require operational translations, real-phone samples, app rendering, or upload workflows.

Existing asset paths for lessons 001-003 should remain stable unless a compatibility-preserving update is necessary.

## Observability

Validation output MUST identify failed lesson IDs, asset IDs, overlay IDs, prompt paths, or Markdown paths when available.
Manual review status MUST be visible through metadata or documented review records.
The asset manifest MUST remain inspectable for prompt traceability, source type, license notes, alt text, text equivalents, and review status.

## Security and privacy

The completed V1 lesson set MUST NOT collect, process, store, or request user photos.
The completed V1 lesson set MUST NOT introduce secrets, API keys, image-generation automation credentials, upload endpoints, face analysis, personalized critique, or public sharing workflows.
Generated examples MUST NOT imply real-person consent, real capture provenance, or real location evidence.

## Accessibility and UX

Learner-facing pages MUST use readable Markdown and direct image references.
Image alt text MUST communicate the educational point rather than only describing visible objects.
Annotated PNGs MUST have text equivalents in metadata or adjacent lesson text.
In-image labels SHOULD be short and large enough to remain useful on common mobile screens.
Lessons MUST NOT rely on color alone to communicate annotation meaning.

## Performance expectations

Generated and annotated image files MUST remain below the configured per-file asset-size limit.
Validation SHOULD run locally through `python scripts/validate_all.py` without requiring network access, image generation, external services, or secrets.
Repository size SHOULD remain reasonable by storing selected final assets, not unused variants.

## Edge cases

EC1. A lesson has strong text but no annotated PNG.
The lesson remains incomplete for V1 completion.

EC2. A generated image pair is attractive but changes multiple major variables.
The pair is rejected or regenerated unless reviewers determine the extra differences do not obscure the lesson.

EC3. A weak example failure mode is obvious.
The lesson may annotate only the improved image.

EC4. A weak example failure mode is subtle.
The lesson should include weak-image annotation or a comparison annotation.

EC5. A light lesson would be clearer as a three-state comparison.
The lesson may include a comparison panel or multiple examples if the manifest, alt text, and text equivalents remain complete.

EC6. A generated example teaches HDR, night mode, flare, portrait edge behavior, sensor noise, or optical bokeh.
The lesson is revised with caveats or deferred to a future real-phone sample proposal.

EC7. An annotation uses only color to communicate meaning.
The annotation or lesson text is revised to add shape, label, or text equivalent.

EC8. One maintainer performs both review gates.
This is allowed for V1 if the review record still distinguishes teaching review from accessibility/provenance review.

EC9. A lesson 001-003 consistency edit breaks an existing image link or removes a rubric.
Validation fails or review blocks the regression.

## Non-goals

- Building a mobile app, website, static site, backend, upload flow, or custom renderer.
- Adding user photo upload, AI critique, face analysis, public sharing, or personalized review.
- Storing real phone sample photos.
- Adding professional-camera modules or production workflow content.
- Teaching exact camera physics with generated images.
- Adding operational translations.
- Changing project licensing or governance.
- Automating image generation in CI or requiring external image-generation credentials.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | A reviewer can open `learn/004-leading-lines.md` through `learn/010-background-cleanup-lens-choice.md` and find the complete V1 learning loop in each page. |
| AC2 | A reviewer can inspect `content/lessons/004-*` through `content/lessons/010-*` and find aligned lesson, exercise, rubric, annotation, and metadata files. |
| AC3 | Each completed lesson 004-010 has weak and improved generated examples, unless a justified exception is recorded. |
| AC4 | Each completed lesson 004-010 has at least one annotated PNG linked from the learner page and metadata. |
| AC5 | Each generated example has a prompt file and asset manifest entry with the required metadata. |
| AC6 | Each annotated PNG has manifest metadata with alt text and text equivalent. |
| AC7 | Light and lens-choice lessons include caveats where generated examples could be mistaken for exact phone-device behavior. |
| AC8 | Validation rejects a completed V1 lesson shell that still contains placeholder copy. |
| AC9 | Validation rejects missing learner pages, missing assets, missing annotations, missing prompts, missing alt text, missing text equivalents, broken links, and oversized assets. |
| AC10 | Validation rejects forbidden upload, critique, app, backend, real-photo sample, face-analysis, and professional-camera surfaces for this slice. |
| AC11 | `python scripts/validate_all.py` passes after V1 lesson completion. |

## Open questions

None for spec review.

## Next artifacts

- `specs/complete-v1-learner-lessons.test.md`
- Architecture assessment record for whether content/asset validation changes need a full architecture artifact.
- Execution plan for topic-batched lesson completion.

## Follow-on artifacts

None yet

## Readiness

Ready for spec-review.
