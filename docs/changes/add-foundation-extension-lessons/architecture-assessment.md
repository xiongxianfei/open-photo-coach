# Architecture Assessment: Add Foundation-Extension Lessons

## Result

- Assessment: architecture-not-required
- Date: 2026-07-09
- Related spec: `specs/add-foundation-extension-lessons.md`
- Related proposal: `docs/proposals/2026-07-09-add-foundation-extension-lessons.md`
- Reviewer: workflow routing assessment

## Rationale

The accepted proposal and approved spec extend existing repository surfaces:

- learner-facing Markdown under `learn/`;
- content-model lesson files under `content/lessons/`;
- generated teaching images under `assets/generated/`;
- annotated PNGs under `assets/overlays/`;
- manifest metadata under `assets/manifests/assets.yaml`;
- local validation scripts under `scripts/`;
- learner curriculum navigation in `learn/README.md`.

The change does not introduce a new runtime component, backend, upload flow, authentication boundary, database, external service integration, deployment surface, app rendering architecture, or real-phone sample storage.

It preserves the existing content-and-asset pipeline established by the bootstrap and V1 lesson-completion work.

The plan and test spec still need to cover validation behavior, generated-asset metadata contracts, manual review records, accessibility text, and no-upload scope boundaries.

## Architecture Triggers Checked

| Trigger | Result | Notes |
|---|---|---|
| New runtime service | not triggered | Documentation-only curriculum expansion. |
| New persistence layer | not triggered | Assets and metadata remain repository files. |
| New external integration | not triggered | Image generation remains manual/project asset work, not CI automation or API integration. |
| New privacy/security boundary | not triggered | User uploads, critique, and learner-photo storage remain out of scope. |
| New data flow | not triggered | Existing teaching-need to prompt to generated image to annotation to metadata to validation flow remains valid. |
| Material validation extension | triggered but architecture-not-required | Validation changes are expected, but they remain local scripts enforcing existing content contracts. |

## Decision

Proceed to execution planning without a full architecture artifact.

If implementation later introduces a new runtime, storage surface, external image-generation automation, upload/critique workflow, real-phone sample library, or material asset-pipeline redesign, route back to architecture before implementation continues.
