# OpenPhotoCoach Bootstrap Spec

## Status

approved

## Related proposal

- `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md`
- `docs/changes/open-photo-coach-bootstrap/reviews/proposal-review-r2.md`

## Goal and context

OpenPhotoCoach will bootstrap as a documentation-first, phone-first photography learning repository.
The first release will define a reusable educational content system for generated teaching images, phone practice drills, accessibility metadata, and reviewer-visible validation.

The system is not an app, upload service, social product, or professional-camera curriculum in this slice.

## Glossary

| Term | Meaning |
|---|---|
| Lesson | A structured unit teaching one photography concept with examples, phone action, drill, rubric, and common mistakes. |
| Generated teaching image | An AI-generated image used as labeled educational material. |
| Overlay | A visual annotation layer such as grid lines, leading lines, subject markers, or distraction markers. |
| Asset metadata | Structured data that records source type, prompt reference, license notes, review status, provenance notes, and alt text. |
| Device profile | A structured description of available controls for a device class such as phone or mirrorless camera. |

## Examples first

Example E1: rule-of-thirds lesson is complete
Given a contributor opens a rule-of-thirds lesson
When the lesson is reviewed
Then it includes a lesson ID, generated example references, prompt references, phone action, practice drill, self-check rubric, common mistakes, alt text, and review status.

Example E2: generated image is traceable
Given a generated image appears in a lesson
When the asset metadata is inspected
Then the metadata identifies it as generated, links to the prompt file, includes provenance notes, includes CC BY 4.0 license notes, and does not call it a real phone capture.

Example E3: user photos are absent
Given the first public release repository is inspected
When files and lesson references are checked
Then no user-upload feature, critique workflow, or real phone photo sample is present.

Example E4: V1 curriculum is visible
Given the curriculum index is inspected
When V1 lessons are listed
Then the scope covers composition plus essential phone light, focus, and exposure foundations.

## Requirements

| ID | Requirement |
|---|---|
| R1 | The repository MUST present OpenPhotoCoach as a phone-first photography learning project. |
| R2 | The first public release MUST be documentation-only and MUST NOT require a website, app, upload service, or backend. |
| R3 | The repository MUST license code under Apache-2.0. |
| R4 | The repository MUST license lesson text, prompts, generated examples, overlays, and future real photos under CC BY 4.0. |
| R5 | The V1 curriculum MUST cover composition plus essential phone light, focus, and exposure foundations. |
| R6 | Each lesson MUST include a stable lesson ID, title, level, category, technique, learning goal, phone action, practice drill, self-check rubric, common mistakes, and review status. |
| R7 | Each generated teaching image referenced by a lesson MUST have asset metadata with source type, file path, prompt reference, provenance notes, license notes, review status, and alt text. |
| R8 | Generated teaching images MUST be labeled as generated educational examples and MUST NOT be described as real smartphone captures. |
| R9 | Generated images MAY be stored directly in Git only when compressed and below repository size limits documented by the project. |
| R10 | The first repository slice MUST NOT include user photo uploads, personalized AI critique, face analysis, or real phone photo sample storage. |
| R11 | Lessons that depend on exact camera physics or device behavior MUST be deferred unless the project later adds an accepted real-sample policy. |
| R12 | The content model MUST separate reusable visual concepts from device-specific execution notes. |
| R13 | The content model MUST be translation-ready without requiring day-one translation operations. |
| R14 | Accessibility metadata MUST include alt text that communicates the educational purpose of image examples and overlays. |
| R15 | Validation MUST be able to detect missing lesson fields, duplicate lesson IDs, missing generated-asset metadata, missing alt text, broken prompt references, oversized generated assets, and missing license notes. |
| R16 | Contributor guidance MUST describe normal GitHub review before teaching-content pull requests are merged. |
| R17 | The bootstrap MUST NOT require brand or trademark review before the first documentation-only release. |

## Inputs and outputs

Inputs:

- Lesson markdown and structured lesson metadata.
- Curriculum and technique indexes.
- Device profile metadata.
- Prompt files for generated teaching images.
- Generated images, overlays, thumbnails, and asset manifests.
- Contributor pull requests and review comments.

Outputs:

- Documentation-first lesson content.
- Reviewable metadata for generated assets.
- Validation results for schema, links, accessibility metadata, asset size, and licensing.
- Contributor-facing repository health files and guidance.

## State and invariants

- Every lesson ID is stable and unique.
- Every generated image used by a lesson has one metadata record.
- Every generated image reference has a prompt reference.
- Every published generated example has a human review status.
- Core learning remains no-upload.
- Professional-device content remains a future translation layer, not the first-slice center.

## Error and boundary behavior

- Missing required lesson fields cause validation failure.
- Duplicate lesson IDs cause validation failure.
- A generated image without prompt reference, provenance notes, license notes, review status, or alt text causes validation failure.
- A lesson that claims a generated example is a real phone capture causes validation failure.
- A real phone photo sample in the first release causes validation failure.
- User upload or AI critique files in the first release cause validation failure.
- Oversized generated image files cause validation failure.

## Compatibility and migration

There is no existing content model to migrate.
The bootstrap should preserve the current README vision front matter and root `VISION.md`.
Future website, app, real-phone sample, upload, AI critique, professional-camera, and translation work should extend the accepted content model rather than replace it without a new proposal or accepted spec change.

## Observability

Validation output must identify failed file paths and stable IDs when available.
Review status for generated assets must be visible in asset metadata.
The repository should expose enough metadata for maintainers to audit prompt traceability, source type, accessibility text, license notes, and publication readiness.

## Security and privacy

The first public release must not collect, store, or process user photos.
No API keys or image-generation secrets may be committed.
GitHub secrets may be used only by explicitly approved automation in later work.
Generated examples must not imply consent, identity, location, or real capture provenance that does not exist.

## Accessibility and UX

Image-heavy lessons must include useful text explanations and alt text.
Overlays must support learning and must not be the only way to understand the concept.
The documentation must remain usable on mobile-sized screens.

## Performance expectations

Repository clone size should remain small enough for normal Git use.
Individual generated image assets must stay below the size threshold defined by validation.
Documentation validation should be fast enough to run on ordinary pull requests without requiring image generation.

## Edge cases

EC1. A generated image is visually useful but has no prompt file.
The repository rejects it until prompt traceability is added.

EC2. A lesson teaches lens distortion using generated images only.
The lesson is deferred or revised because the topic depends on real device behavior.

EC3. A contributor adds translated text before translation operations exist.
The schema may hold translation-ready fields, but publication of translations remains out of scope.

EC4. A generated image is large but educationally strong.
The asset is optimized, replaced, or excluded from direct Git storage.

EC5. A future real photo is proposed.
It is rejected from the first release unless a later accepted policy changes the scope.

## Non-goals

- Building a production mobile app.
- Adding a static site framework in the first release.
- Adding user uploads, AI critique, face analysis, or personalized review.
- Storing real phone photo samples in the first repository slice.
- Teaching professional DSLR or mirrorless workflows in V1.
- Proving exact camera physics with generated images.
- Running day-one translation operations.
- Performing brand or trademark review for bootstrap.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | A reviewer can identify the project as documentation-only and phone-first from repository documentation. |
| AC2 | A reviewer can inspect a V1 curriculum index and find the accepted composition, light, focus, and exposure scope. |
| AC3 | A reviewer can inspect a complete lesson and find all fields required by R6. |
| AC4 | A reviewer can inspect every generated image used by a lesson and find metadata required by R7. |
| AC5 | Validation rejects a generated example that is labeled as a real phone capture. |
| AC6 | Validation rejects first-release user upload, AI critique, face analysis, and real phone sample storage surfaces. |
| AC7 | Validation rejects missing alt text, duplicate lesson IDs, broken prompt references, missing license notes, and oversized generated image assets. |
| AC8 | Contributor guidance says teaching-content pull requests use normal GitHub review before merge. |

## Open questions

None for spec review.

## Next artifacts

- `docs/architecture/content-and-asset-pipeline.md`
- `docs/plans/bootstrap-repo.md`
- `docs/test-specs/content-validation.md`

## Follow-on artifacts

None yet.

## Readiness

Ready for spec-review.
