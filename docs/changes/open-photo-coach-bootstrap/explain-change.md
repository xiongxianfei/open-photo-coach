# Change Rationale: OpenPhotoCoach Bootstrap

## Summary

This change bootstraps OpenPhotoCoach as a phone-first, documentation-only photography learning repository.
It creates the repository identity, governing artifacts, content model, generated-asset metadata workflow, validation scripts, seed lessons, release-readiness documentation, and lifecycle review records needed before final verification and PR handoff.

The implementation follows the accepted proposal direction: choose the phone-first curriculum with generated examples, drills, rubrics, and review workflows instead of a plain Markdown guide, image gallery, app-first critique product, or professional-camera-first platform.

## Problem

Phone photographers need practical, structured lessons that connect visual concepts to phone actions, drills, self-review, and common mistakes.
The project also needs guardrails because generated teaching images can mislead if they are treated as real camera evidence, lose prompt traceability, lack alt text, or bypass review.

The first repository slice therefore had to create a maintainable educational content system without adding app, upload, critique, real-photo storage, professional-camera, or translation operations.

## Decision Trail

| Decision source | Decision | Implementation impact |
| --- | --- | --- |
| Vision | OpenPhotoCoach is phone-first and centered on photographic judgment. | README, VISION, curriculum, and release docs use phone-first language and keep generated assets subordinate to lessons. |
| Proposal option O-03 | Use a phone-first curriculum with generated examples, drills, rubrics, and review workflows. | Added structured lessons, prompts, generated assets, overlays, manifests, and validators. |
| Proposal O-00/O-01/O-02/O-04/O-05 | Reject template-only, Markdown-only, gallery-first, app-first critique, and professional-camera-first paths. | Bootstrap is content-first and documentation-only, with no app/backend/upload/social/gear surfaces. |
| Spec R1-R17 | Define repository identity, licenses, curriculum, asset metadata, accessibility, privacy, validation, review, and scope boundaries. | M1-M5 split the requirements into repository health, content model, generated-asset validation, seed lessons, and release readiness. |
| Architecture | Validation is the repository health boundary; generated assets are instructional and traceable; future device support is an extension point. | Added local validation scripts, CI workflow, device profiles, prompt references, and asset metadata. |
| Plan | Implement in five reviewable milestones. | M1-M5 commits isolate foundations, schema, validation, seed content, and final release readiness. |

## Requirement Map

| Requirement | Implemented by | Evidence |
| --- | --- | --- |
| R1, R2 | `README.md`, `VISION.md`, `docs/release-readiness.md`, `scripts/validate_repo_health.py` | `CMD1`, `CMD7`; final holistic code-review r1. |
| R3, R4 | `LICENSE`, `CONTENT_LICENSE.md`, asset license notes, README license section | `CMD1`, `CMD3`. |
| R5, R6 | `content/curriculum.yaml`, `content/lessons/*`, `scripts/validate_lessons.py` | `CMD2`, `CMD6`. |
| R7, R8, R9 | `assets/manifests/assets.yaml`, prompts, generated PNGs, `scripts/check_asset_manifest.py`, `scripts/optimize_images.py` | `CMD3`, `CMD5`, `CMD6`. |
| R10, R11 | forbidden-surface validation, asset fixtures, device-behavior deferral field | `CMD1`, `CMD2`, `CMD3`. |
| R12, R13 | `content/device-profiles.yaml`, `device_notes`, translation metadata | `CMD2`. |
| R14, R15 | `scripts/check_alt_text.py`, asset/lesson/repository fixtures | `CMD2`, `CMD3`, `CMD4`, `CMD5`, `CMD6`, `CMD7`. |
| R16, R17 | `CONTRIBUTING.md`, README, repository-health checks | `CMD1`. |

## Diff Rationale By Area

| Area / files | Change | Reason | Source artifact | Test / evidence |
| --- | --- | --- | --- | --- |
| `README.md`, `VISION.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` | Replaced template identity with OpenPhotoCoach purpose, no-upload scope, generated-media boundaries, and security/privacy guidance. | Establish visible project identity and first-release boundaries. | Proposal G-01, G-09; Spec R1, R2, R10. | `python scripts/validate_repo_health.py`. |
| `LICENSE`, `CONTENT_LICENSE.md` | Added Apache-2.0 code license and CC BY 4.0 content license summary. | Match user licensing decisions and contributor expectations. | Proposal G-12; Spec R3, R4. | `CMD1`, final holistic review. |
| `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/*` | Added contribution guidance and templates for lessons, generated image quality, and bugs. | Make the bootstrap contributor-friendly without creating a special governance policy beyond normal GitHub review. | Proposal G-11; Spec R16. | `CMD1`. |
| `docs/proposals/*`, `specs/*`, `docs/architecture/*`, `docs/plans/*`, `docs/changes/*` | Added accepted lifecycle artifacts and review records. | Preserve decision trace from proposal through final holistic code review. | Workflow artifacts; plan milestones. | Review log and review records through final holistic code-review r1. |
| `content/curriculum.yaml`, `content/techniques.yaml`, `content/device-profiles.yaml` | Added V1 curriculum, technique index, and phone/future-device profiles. | Represent the accepted curriculum and keep visual concepts separate from device execution. | Spec R5, R12, R13; Architecture extension model. | `CMD2`. |
| `content/lessons/*` | Added ten lesson directories; first three are complete seed lessons and remaining V1 entries are schema-valid drafts. | Prove the lesson model without overbuilding the full curriculum. | Plan M2, M4; Spec R5, R6. | `CMD2`, `CMD6`. |
| `content/lessons/*/prompts/*` | Added prompt files for generated seed examples. | Keep generated assets traceable and reviewable. | Proposal G-05, G-06; Spec R7, R8. | `CMD3`, `CMD6`. |
| `assets/generated/*` | Added six high-quality generated educational PNG examples for the first three lessons. | Provide controlled teaching examples that are clear enough for learners while staying below the 10 MB direct-Git asset limit. | Proposal G-03; Spec R7-R9. | `CMD3`, `CMD5`, `CMD6`. |
| `assets/manifests/assets.yaml`, `assets/overlays/*` | Added source labels, prompt refs, provenance, license notes, review status, alt text, overlays, and text equivalents. | Make generated examples transparent, accessible, and auditable. | Spec R7, R8, R14. | `CMD3`, `CMD4`, `CMD6`. |
| `learn/*`, `assets/overlays/*-annotated.svg` | Added learner-facing annotated SVG diagrams with guide lines, subject markers, distraction markers, and phone-action cues for the first three lessons. | Make the generated examples easier to understand by showing exactly where to look and which visual decision to practice. | Vision learning loop; README learner workflow; Spec R6, R14. | `python scripts/validate_all.py`. |
| `scripts/validate_repo_health.py` | Added checks for required files, scope markers, licenses, forbidden first-release paths, obvious secrets, and local Markdown links. | Make repository-level scope and hygiene enforceable. | Spec R1, R2, R3, R4, R10, R16, R17. | `CMD1`, `CMD7`. |
| `scripts/validate_lessons.py` | Added schema, curriculum, technique, device-profile, translation, duplicate-ID, and device-behavior checks. | Enforce lesson contracts and future-device separation. | Spec R5, R6, R11, R12, R13, R15. | `CMD2`. |
| `scripts/check_asset_manifest.py` | Added generated-asset metadata, prompt, license, label, real-capture wording, forbidden path, and size checks with fixtures. | Enforce generated-media governance and asset traceability. | Spec R7, R8, R9, R10, R15. | `CMD3`. |
| `scripts/check_alt_text.py` | Added educational alt-text and overlay text-equivalent checks. | Make image-heavy lessons accessible enough to review. | Spec R14, R15. | `CMD4`. |
| `scripts/optimize_images.py` | Added check-only generated-image size validation. | Support direct Git storage without large raw asset creep. | Spec R9; Architecture deployment constraints. | `CMD5`. |
| `scripts/check_seed_lessons.py` | Added direct proof that the first three seed lessons are complete and asset-linked. | Broad schema validation was insufficient to prove completed lesson loops. | Plan M4; Test T12-T14. | `CMD6`. |
| `scripts/check_repo_health_fixtures.py` | Added regression fixtures for forbidden-path fixture filtering, secret scanning under `tests/`, and broken local Markdown links. | Resolve CR-M3-001 and prove M5 link validation. | Review resolution CR-M3-001; M5 proof need. | `CMD7`. |
| `scripts/validate_all.py`, `.github/workflows/validate-content.yml`, `docs/release-readiness.md` | Added aggregate validation command, CI wiring, and release boundary checklist. | Make final documentation-only readiness repeatable for reviewers. | Plan M5; Test T16. | `CMD7`. |
| `tests/fixtures/m3/asset-manifest/*` | Added valid and invalid manifest fixture repositories. | Prove negative generated-asset behavior without adding real photos or runtime features. | Test T5-T7, T10. | `CMD3`. |

## Tests Added Or Changed

| Test / command | What it proves | Level |
| --- | --- | --- |
| T1/T2 via `CMD1` | Repository identity, documentation-only scope, licenses, contributor review language, forbidden path surfaces, secret patterns, and local links. | Smoke/unit. |
| T3/T4/T8/T9/T11 via `CMD2` | Curriculum scope, lesson fields, duplicate IDs, device profile separation, translation-ready metadata, and device-behavior deferral. | Unit. |
| T5/T6/T7/T10 via `CMD3`, `CMD4`, `CMD5` | Generated asset metadata, labels, alt text, prompt refs, license notes, real-capture rejection, real-photo path rejection, and size limits. | Unit/fixture. |
| T12/T13/T14 via `CMD6` | Seed lessons are complete, prompt-backed, overlay-linked, and accessible enough for review. | Integration/manual-supported. |
| T16 via `CMD7` | Full documentation-only release readiness across all validators. | Smoke/integration. |

The test level matches the bootstrap shape: most behavior is repository metadata and content validation, so fast local scripts and fixture repositories provide better proof than runtime or UI tests.

## Validation Evidence Available Before Final Verify

The following validation passed before this explain-change stage:

```sh
python -m py_compile scripts/validate_all.py scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/validate_lessons.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py scripts/check_seed_lessons.py
python scripts/validate_all.py
```

Reviewer-side direct checks also inspected:

- full diff from `4930a35..HEAD`;
- excluded first-release directory scan outside `tests/`;
- generated image file sizes;
- keyword matches for excluded surfaces and real-capture wording;
- review-resolution status for prior material findings.

Hosted CI status is not claimed by this artifact.
Final verification is not claimed by this artifact.

After PR review feedback that learners could not easily understand the generated pictures, the learner-facing pages were updated with annotated SVG diagrams and reference-line explanations. A later image-quality pass replaced the tiny placeholder PNGs with high-quality `imagegen` outputs and raised the generated-asset validation limit to 10 MB per file. The full local validation command passed again:

```sh
python scripts/validate_all.py
```

## Review Resolution Summary

Four material findings are recorded as resolved in [review-resolution.md](review-resolution.md):

| Finding | Disposition |
| --- | --- |
| PR-001 | Resolved by treating reviewer agreement as normal GitHub review practice, not durable governance. |
| PR-002 | Resolved by adding and rejecting the do-nothing/template-only option. |
| CR-M3-001 | Resolved by keeping forbidden-surface fixture filtering separate from secret scanning and adding direct fixture proof. |
| CR-M4-001 | Resolved by keeping M4-only CMD6 on T12/T13/T14 and not on T3/T5. |

The final holistic code review recorded `clean-with-notes` with no material findings.

## Alternatives Rejected

| Alternative | Why rejected |
| --- | --- |
| Leave the repository as a template. | It provides no path to the selected OpenPhotoCoach vision. |
| Markdown-only guide. | It is too shallow for traceable generated images, rubrics, and validation. |
| Generated-image gallery. | It overemphasizes outputs rather than visual judgment and practice. |
| App-first AI critique. | It introduces privacy, storage, cost, and accuracy risk before the content model is proven. |
| Professional-camera-first curriculum. | It dilutes the phone-first starting point. |
| Store real phone samples now. | The user excluded real pictures from the first repository slice. |
| Add translations operationally now. | The accepted policy is translation-ready schema only. |
| Use Git LFS or object storage now. | The accepted first slice stores generated assets directly in Git while enforcing the 10 MB per-file validation limit. |

## Scope Control

The final diff preserves these non-goals:

- no mobile app, static site framework, backend, upload service, or critique workflow;
- no user photo storage, real-phone sample library, face analysis, or public contribution workflow;
- no professional-camera module in V1;
- no day-one translation operations;
- no claim that generated examples are real phone captures or camera-physics proof;
- no API or image-generation automation requiring secrets.

## Risks And Follow-Ups

Remaining risks:

- Generated images still require human photography review before publication; this is represented by `needs-review` statuses.
- Later app/site work must consume the content model without weakening the no-upload boundary.
- Future real-phone samples require a separate consent, privacy, storage, and licensing policy.
- Hosted CI has not been claimed by this local explanation step.

Follow-up lifecycle stage:

- Ready for `verify`.
- This artifact does not claim final verification, branch readiness, PR readiness, or CI success.
