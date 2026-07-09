# OpenPhotoCoach Bootstrap Architecture

## Status

- approved

## Related artifacts

- Proposal: `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md`
- Spec: `specs/open-photo-coach-bootstrap.md`
- Plan: None yet
- ADRs: None

## Introduction and Goals

This architecture defines the documentation-first repository shape for OpenPhotoCoach.
It makes the content model, generated-asset flow, validation boundary, privacy boundary, and future extension points visible before execution planning.

The primary stakeholders are learners, contributors, maintainers, and future implementers of validation or rendering tools.

## Architecture Constraints

- The first public release is documentation-only.
- The first repository slice stores generated teaching images directly in Git only when compressed and size-checked.
- The first repository slice stores no real phone photos and has no user upload, AI critique, face analysis, app, backend, or public site.
- Code is licensed Apache-2.0.
- Lesson text, prompts, generated examples, overlays, and future real photos are licensed CC BY 4.0.
- Generated teaching images are instructional assets and cannot be represented as real phone captures.
- The content model is phone-first and translation-ready, but translations are not operational from day one.

## Context and Scope

OpenPhotoCoach is a repository-centered educational content system.
Contributors author lessons, prompts, generated assets, overlays, and metadata.
Maintainers review teaching accuracy, accessibility metadata, licensing, and validation results.
Learners consume documentation-first lessons and practice with their own phones outside the repository.

The repository does not interact with user photos, production services, external storage, or image-generation APIs in the first release.

See [diagrams/context.mmd](diagrams/context.mmd) for the C4 system context view.

## Solution Strategy

The architecture is content-first.
Lessons are the primary user-facing unit, while prompts, generated images, overlays, and asset metadata are supporting evidence that make each lesson reviewable.

Validation is a repository health boundary rather than a runtime service.
It checks lesson completeness, generated-asset traceability, accessibility metadata, licensing, asset size, and excluded first-release surfaces.

The key tradeoff is accepting a richer repository structure than a plain Markdown guide in exchange for better reviewability, traceability, and future extension.

## Building Block View

See [diagrams/container.mmd](diagrams/container.mmd) for the C4 container view.

The main repository containers are:

| Container | Responsibility |
|---|---|
| Repository health files | README, licenses, contribution guidance, security guidance, and community expectations. |
| Governance artifacts | Vision, proposal, spec, review records, architecture, future plans, and test specs. |
| Content model | Curriculum index, technique index, device profiles, and lesson directories. |
| Generated assets | Generated teaching images, overlays, thumbnails, prompts, and asset manifests. |
| Validation scripts | Checks for schema, duplicate IDs, generated-asset metadata, alt text, prompt references, license notes, file size, and excluded first-release surfaces. |
| GitHub workflow config | Pull request validation for repository health and content checks. |

Lesson directories own the learner-facing contract.
Generated assets never stand alone as the product; they are referenced by lessons through metadata and prompts.

## Runtime View

Primary authoring flow:

```text
Teaching need
  -> lesson draft
  -> prompt draft
  -> generated image
  -> asset metadata
  -> overlay and alt text
  -> validation
  -> human review
  -> documentation release
```

Failure flow:

```text
Contributor opens PR
  -> validation detects missing metadata, oversized asset, broken prompt link, or forbidden upload/photo surface
  -> PR remains unmergeable until content or metadata is corrected
```

No runtime learner service exists in this slice.

## Deployment View

The first public release is the Git repository itself.
Generated teaching images are stored directly in Git only after compression and size checks.
No site build, app package, backend deployment, CDN, object storage, or Git LFS path is part of the first release.

Future site or app rendering can consume the same content model after a separate accepted slice.

## Crosscutting Concepts

Validation:
Validation scripts are the enforcement boundary for required fields, stable IDs, prompt traceability, generated-source labeling, alt text, license notes, asset size, and excluded first-release surfaces.

Privacy:
The repository has no upload path and stores no real phone photos in the first release.
Future user-photo or critique work requires a new accepted policy.

Accessibility:
Image-heavy lessons carry text explanations and educational alt text.
Overlays support learning but cannot be the only representation of the concept.

Generated-media governance:
Every generated image used by a lesson has metadata and prompt traceability.
Generated examples are labeled as educational examples and cannot be represented as real smartphone captures.

Extension:
Device profiles separate visual concepts from device-specific execution notes so professional-camera support can later translate the same lessons into additional controls.

## Architecture Decisions

No ADRs are required for this initial package.
The accepted proposal already records the durable bootstrap decisions, and no competing architecture alternatives remain open.

## Quality Requirements

| Quality | Scenario | Measure |
|---|---|---|
| Reviewability | A reviewer opens a lesson PR | Lesson, prompt, generated asset metadata, alt text, review status, and validation output are inspectable as repository text or tracked assets. |
| Traceability | A generated teaching image appears in a lesson | The image has one metadata record linking source type, prompt file, license notes, provenance notes, review status, and alt text. |
| Privacy | A first-release PR adds upload or real-photo storage paths | Validation rejects the PR or maintainers reject it against the spec. |
| Accessibility | A lesson includes an image or overlay | The lesson includes educational alt text and a text explanation of the visual point. |
| Repository health | A generated image is added | Validation enforces the project-defined size threshold before direct Git storage. |

## Risks and Technical Debt

- Generated assets stored directly in Git can grow the repository if size checks are weak.
- Generated examples can mislead learners if review status and labeling are bypassed.
- Documentation-only release avoids app complexity but delays interactive learning affordances.
- The generated-asset size threshold must be defined in the plan or test spec before implementation.
- Future real-phone samples will require a new storage, privacy, consent, and licensing policy.

## Glossary

| Term | Meaning |
|---|---|
| Content model | The repository contract for curriculum, lessons, prompts, assets, overlays, and metadata. |
| Validation boundary | The scripts and CI checks that prevent invalid content from becoming release-ready. |
| First-release surface | The documentation-only repository contents included before any app, site, upload, or real-photo sample work. |

## Next artifacts

- Architecture review.
- Execution plan after architecture review.

## Follow-on artifacts

- None yet.

## Readiness

Ready for architecture-review.
