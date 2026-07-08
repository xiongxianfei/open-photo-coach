# OpenPhotoCoach Bootstrap Plan

## Status

- Status: done
- Plan lifecycle state: done
- Terminal disposition: pr-opened

## Purpose / big picture

This plan sequences the accepted OpenPhotoCoach bootstrap into reviewable implementation milestones.
It keeps repository health, content contracts, generated-asset traceability, validation, and seed lessons separated so each slice can be implemented and reviewed safely.

## Source artifacts

- Proposal: `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md`
- Spec: `specs/open-photo-coach-bootstrap.md`
- Architecture: `docs/architecture/system/architecture.md`
- Test spec: `specs/open-photo-coach-bootstrap.test.md`

## Context and orientation

The repository is currently a template plus accepted lifecycle artifacts.
The first public release is documentation-only.
There is no app, backend, upload surface, public site, real-phone sample library, or production image-generation automation.

Generated teaching images are allowed only as tracked educational assets with prompt and metadata traceability.
The plan assumes generated image files will be small, compressed, and stored directly in Git.

## Non-goals

- Build a production app, static site, backend, upload flow, or AI critique flow.
- Store real phone photos in the first repository slice.
- Add professional-camera lessons in V1.
- Generate the full image set before the content model and validation surfaces exist.
- Perform brand or trademark review.

## Requirements covered

| Requirement | Milestone |
|---|---|
| R1, R2, R3, R4, R16, R17 | M1 |
| R5, R6, R12, R13 | M2 |
| R7, R8, R9, R10, R11, R14, R15 | M3 |
| R5, R6, R7, R8, R14 | M4 |
| R1-R17 | M5 |

## Current Handoff Summary

- Current milestone: M5
- Current milestone state: closed
- Last reviewed milestone: M5
- Review status: final holistic code-review r1 clean-with-notes
- Remaining in-scope implementation milestones: none
- Next stage: none
- Final closeout readiness: complete
- Reason final closeout is or is not ready: PR handoff opened https://github.com/xiongxianfei/open-photo-coach/pull/1 and hosted validation passed.

## Milestones

### M1. Repository Health and Licensing

- Milestone state: closed
- Goal: Establish the documentation-only repository foundation, licenses, and contributor-facing guidance.
- Requirements: R1, R2, R3, R4, R16, R17
- Files/components likely touched:
  - `README.md`
  - `LICENSE`
  - `CONTENT_LICENSE.md`
  - `CONTRIBUTING.md`
  - `CODE_OF_CONDUCT.md`
  - `SECURITY.md`
  - `.github/ISSUE_TEMPLATE/`
- Dependencies:
  - Accepted proposal and approved spec.
- Tests to add/update:
  - Repository-health validation for required files and license markers.
- Implementation steps:
  - Replace remaining template README content with OpenPhotoCoach bootstrap content.
  - Add Apache-2.0 code license.
  - Add CC BY 4.0 content license summary.
  - Add contribution and security guidance that names normal GitHub review before merging teaching-content pull requests.
  - Add issue templates for lesson requests, generated-image quality issues, and bugs.
- Validation commands:
  - `python scripts/validate_repo_health.py`
- Expected observable result: A reviewer can identify the project, licensing, contribution path, and documentation-only first release from repository files.
- Commit message: `M1: establish repository health and licensing`
- Milestone closeout:
  - validation passed
  - progress updated
  - decision log updated if needed
  - validation notes updated
  - milestone committed
- Risks:
  - License wording may overpromise legal coverage.
- Rollback/recovery:
  - Revert repository health files and revise wording before reattempting.

### M2. Content Model and Curriculum Index

- Milestone state: closed
- Goal: Add the first content schema surfaces, curriculum index, technique index, device profiles, and V1 lesson shells.
- Requirements: R5, R6, R12, R13
- Files/components likely touched:
  - `content/curriculum.yaml`
  - `content/techniques.yaml`
  - `content/device-profiles.yaml`
  - `content/lessons/*/lesson.md`
  - `content/lessons/*/lesson.yaml`
  - `content/lessons/*/exercises.md`
  - `content/lessons/*/rubric.md`
  - `content/lessons/*/annotations.yaml`
- Dependencies:
  - M1 repository foundation.
- Tests to add/update:
  - Lesson schema validation.
  - Duplicate lesson ID validation.
- Implementation steps:
  - Define V1 curriculum entries for the ten accepted lessons.
  - Add phone and future-device profile structure.
  - Add translation-ready fields without operational translation content.
  - Add lesson shells with required metadata fields.
- Validation commands:
  - `python scripts/validate_lessons.py`
- Expected observable result: A reviewer can inspect curriculum and lesson metadata and find required fields and V1 scope.
- Commit message: `M2: add content model and curriculum index`
- Milestone closeout:
  - validation passed
  - progress updated
  - decision log updated if needed
  - validation notes updated
  - milestone committed
- Risks:
  - Schema may become too broad before seed content proves it.
- Rollback/recovery:
  - Narrow optional fields and keep only spec-required lesson metadata.

### M3. Generated Asset Metadata and Validation

- Milestone state: closed
- Goal: Add generated-asset manifests, prompt traceability, overlay metadata, and validation scripts.
- Requirements: R7, R8, R9, R10, R11, R14, R15
- Files/components likely touched:
  - `assets/generated/`
  - `assets/overlays/`
  - `assets/thumbnails/`
  - `assets/manifests/assets.yaml`
  - `content/lessons/*/prompts/`
  - `scripts/validate_lessons.py`
  - `scripts/check_alt_text.py`
  - `scripts/check_asset_manifest.py`
  - `scripts/optimize_images.py`
  - `.github/workflows/validate-content.yml`
- Dependencies:
  - M2 content model.
- Tests to add/update:
  - Generated-asset metadata validation.
  - Prompt-reference validation.
  - Alt-text validation.
  - Generated-image source-label validation.
  - Excluded-surface validation for uploads, AI critique, face analysis, and real phone samples.
  - File-size validation with an explicit threshold.
- Implementation steps:
  - Define asset manifest format.
  - Define prompt file placement and references.
  - Add scripts for lesson, asset, alt text, and size checks.
  - Add GitHub workflow entry point for validation.
  - Define generated-asset size threshold in validation configuration.
- Validation commands:
  - `python scripts/check_asset_manifest.py`
  - `python scripts/check_alt_text.py`
  - `python scripts/validate_lessons.py`
- Expected observable result: Invalid generated-asset references, missing alt text, broken prompts, forbidden surfaces, and oversized generated assets fail validation.
- Commit message: `M3: add generated asset validation`
- Milestone closeout:
  - validation passed
  - progress updated
  - decision log updated if needed
  - validation notes updated
  - milestone committed
- Risks:
  - Validation may rely on assumptions not represented in schema.
- Rollback/recovery:
  - Add fixtures and tighten validation to schema-owned fields only.

### M4. Seed Lessons and Generated Teaching Assets

- Milestone state: closed
- Goal: Add a small complete lesson set that proves the model without creating a full curriculum.
- Requirements: R5, R6, R7, R8, R14
- Files/components likely touched:
  - `content/lessons/001-clean-lens-focus-exposure/`
  - `content/lessons/002-rule-of-thirds/`
  - `content/lessons/003-center-composition-symmetry/`
  - `assets/generated/`
  - `assets/overlays/`
  - `assets/manifests/assets.yaml`
- Dependencies:
  - M2 content model.
  - M3 generated-asset validation.
- Tests to add/update:
  - Validation fixtures for complete lessons and rejected generated-image metadata.
- Implementation steps:
  - Add three complete starter lessons from the V1 curriculum.
  - Add generated-image prompts and placeholder or generated assets only after metadata is ready.
  - Add overlays and alt text for each image example.
  - Mark review status for each teaching asset.
- Validation commands:
  - `python scripts/check_seed_lessons.py`
  - `python scripts/validate_lessons.py`
  - `python scripts/check_asset_manifest.py`
  - `python scripts/check_alt_text.py`
  - `python scripts/optimize_images.py --check`
- Expected observable result: A reviewer can inspect complete lessons that satisfy the learning loop and generated-asset metadata contract.
- Commit message: `M4: add seed lessons and teaching assets`
- Milestone closeout:
  - validation passed
  - progress updated
  - decision log updated if needed
  - validation notes updated
  - milestone committed
- Risks:
  - Seed lessons may be visually incomplete if generated assets are delayed.
- Rollback/recovery:
  - Keep lesson shells and defer image files while retaining prompt and metadata validation.

### M5. Documentation Release Readiness

- Milestone state: closed
- Goal: Ensure the documentation-only repository is internally coherent and ready for final lifecycle closeout.
- Requirements: R1-R17
- Files/components likely touched:
  - `README.md`
  - `docs/`
  - `content/`
  - `assets/`
  - `scripts/`
  - `.github/`
- Dependencies:
  - M1 through M4.
- Tests to add/update:
  - End-to-end content validation command.
  - Link and repository health validation.
- Implementation steps:
  - Run the complete validation set.
  - Update documentation that describes the first-release scope and non-goals.
  - Confirm no app, upload, critique, real-photo, or site surfaces exist.
  - Confirm plan and lifecycle records are ready for explain-change and verify.
- Validation commands:
  - `python scripts/validate_all.py`
  - `python scripts/validate_repo_health.py`
  - `python scripts/check_repo_health_fixtures.py`
  - `python scripts/validate_lessons.py`
  - `python scripts/check_seed_lessons.py`
  - `python scripts/check_asset_manifest.py`
  - `python scripts/check_alt_text.py`
  - `python scripts/optimize_images.py --check`
- Expected observable result: The repository can be reviewed as a coherent documentation-only OpenPhotoCoach bootstrap.
- Commit message: `M5: prepare documentation release readiness`
- Milestone closeout:
  - validation passed
  - progress updated
  - decision log updated if needed
  - validation notes updated
  - milestone committed
  - code-review M5 r1 clean-with-notes
  - milestone closed
- Risks:
  - Final validation may expose cross-milestone inconsistencies.
- Rollback/recovery:
  - Reopen the affected milestone and rerun validation after correction.

## Validation plan

- `python scripts/validate_all.py`: aggregate documentation-release readiness command for all bootstrap validators.
- `python scripts/validate_repo_health.py`: required repository files, license surfaces, and excluded first-release surfaces.
- `python scripts/check_repo_health_fixtures.py`: repository-health fixture proof for forbidden path filtering, secret scanning, and broken local Markdown links.
- `python scripts/validate_lessons.py`: lesson schema, stable IDs, curriculum references, device profiles, and required lesson fields.
- `python scripts/check_seed_lessons.py`: seed lesson completeness and lesson-to-asset linkage.
- `python scripts/check_asset_manifest.py`: generated-asset source type, prompt references, license notes, provenance notes, review status, file paths, and file-size threshold.
- `python scripts/check_alt_text.py`: educational alt text for images and overlays.
- `python scripts/optimize_images.py --check`: generated image size checks in read-only mode.
- Manual review: confirm generated examples are labeled and not presented as real phone captures.

## Risks and recovery

- Risk: generated images stored directly in Git make the repository too large.
  - Recovery: reject large originals, optimize images, reduce lesson asset count, or defer assets.
- Risk: validation scripts diverge from schema expectations.
  - Recovery: add fixtures and make schemas the source for validation fields.
- Risk: documentation-only scope is accidentally expanded into app or upload work.
  - Recovery: remove out-of-scope surfaces and update validation to catch them.
- Risk: first lesson scope becomes too broad.
  - Recovery: keep only three complete seed lessons and leave remaining V1 entries as curriculum index records.

## Dependencies

- Proposal accepted and proposal-review r2 approved.
- Spec approved and spec-review r1 approved.
- Architecture approved and architecture-review r1 approved.
- Test specification authored and test-spec-review r1 approved.

## Progress

- 2026-07-08: Plan created from accepted proposal, approved spec, and approved architecture.
- 2026-07-08: Test specification reviewed and approved for implementation handoff.
- 2026-07-08: M1 implemented repository health, licensing, contribution guidance, issue templates, and repository-health validation.
- 2026-07-08: M1 code-review r1 recorded `clean-with-notes` with no material findings; M1 closed.
- 2026-07-08: M2 implemented curriculum, technique index, device profiles, ten lesson shells, and lesson validation.
- 2026-07-08: M2 code-review r1 recorded `clean-with-notes` with no material findings; M2 closed.
- 2026-07-08: M3 implemented generated-asset manifest schema, prompt placement, overlay metadata, fixture-backed asset validation, alt-text validation, image-size check mode, device-behavior deferral validation, and content validation workflow.
- 2026-07-08: M3 code-review r1 recorded `changes-requested` with finding CR-M3-001; M3 requires review-resolution.
- 2026-07-08: M3 review-resolution implemented CR-M3-001 by splitting forbidden-surface fixture filtering from secret scanning and adding direct fixture proof for a secret-like value under `tests/`; M3 returned to `review-requested`.
- 2026-07-08: M3 code-review r2 recorded `clean-with-notes`; CR-M3-001 resolved and M3 closed.
- 2026-07-08: M4 implemented three complete seed lessons, six generated educational PNG placeholders, prompt references, overlay metadata, and seed lesson validation.
- 2026-07-08: M4 code-review r1 recorded `changes-requested` with finding CR-M4-001; M4 requires review-resolution.
- 2026-07-08: M4 review-resolution implemented CR-M4-001 by restoring CMD6 to M4-only test cases and rerunning the M4 validation set.
- 2026-07-08: M4 code-review r2 recorded `clean-with-notes`; CR-M4-001 resolved and M4 closed.
- 2026-07-08: M5 implemented the aggregate `validate_all.py` command, local Markdown link validation, release readiness documentation, CI aggregate validation, and M5 proof-map updates.
- 2026-07-08: M5 code-review r1 recorded `clean-with-notes` with no material findings; M5 closed.
- 2026-07-08: Final holistic code-review r1 reviewed the complete bootstrap diff and recorded `clean-with-notes` with no material findings.
- 2026-07-08: Explain-change refreshed `docs/changes/open-photo-coach-bootstrap/explain-change.md` from the final reviewed diff and handed off to verify.
- 2026-07-08: CI-maintenance reviewed `.github/workflows/validate-content.yml` with no findings.
- 2026-07-08: Verify completed with local branch-ready evidence and handed off to PR.
- 2026-07-08: PR handoff opened https://github.com/xiongxianfei/open-photo-coach/pull/1, hosted validation passed, and completed the bootstrap workflow.

## Decision log

| Date | Decision | Reason | Alternatives rejected |
| --- | --- | --- | --- |
| 2026-07-08 | Split work into five milestones. | Repository health, schema, validation, seed content, and release readiness have different review surfaces and failure modes. | One large bootstrap milestone was rejected as too broad. |
| 2026-07-08 | Put validation before seed lessons. | Generated assets and lessons should be checked by contract before content expands. | Writing seed content first was rejected because it would rely on manual consistency. |
| 2026-07-08 | Keep M1 validation in one repository-health script. | M1 only covers repository identity, licensing, contribution guidance, and forbidden first-release surfaces. | Adding lesson or asset validators in M1 was rejected because those belong to later milestones. |
| 2026-07-08 | Use JSON-compatible YAML for M2 metadata. | It preserves the accepted `.yaml` surfaces without adding a YAML parser dependency in the bootstrap slice. | Adding PyYAML or a custom full YAML parser in M2 was rejected as unnecessary. |
| 2026-07-08 | Keep M3 asset validation fixture-backed. | Invalid generated-asset cases need durable proof without adding real photos, upload flows, or app code. | Relying only on the empty first manifest was rejected as too weak. |
| 2026-07-08 | Add a dedicated M4 seed lesson validator. | Broad schema validators could pass while seed lessons still contain shell copy, so M4 needs direct proof of complete lesson loops and asset links. | Relying only on M2/M3 validators for M4 completeness was rejected as too weak. |
| 2026-07-08 | Add a full M5 validation command. | Release readiness needs one command that proves repository health, fixtures, lessons, seed content, assets, alt text, and generated-image size checks together. | Relying on reviewers to manually chain validators was rejected as less repeatable. |

## Surprises and discoveries

- The template README and contributor files were generic enough that the repository-health validator caught missing scope markers before implementation.
- The M2 content model can stay dependency-free by treating initial `.yaml` files as JSON-compatible YAML.
- Repository-health forbidden-surface validation must ignore `tests/` fixtures because M3 deliberately includes forbidden-path fixtures for asset validation.
- Repository-health secret scanning must still cover `tests/`; CR-M3-001 added a fixture proof that a secret-like value under `tests/` fails validation.
- The first seed teaching images are controlled generated placeholders rather than real phone captures; labels and provenance notes make that boundary explicit.
- M5 can aggregate existing validators without adding runtime app, upload, critique, real-photo, or site surfaces.
- `py_compile` creates untracked `__pycache__` bytecode, so repository-health file iteration excludes generated Python cache directories while keeping tracked source and test files in scope.

## Validation notes

- 2026-07-08: `python scripts/validate_repo_health.py` failed before implementation as expected, detecting missing M1 files and template wording.
- 2026-07-08: `python -m py_compile scripts/validate_repo_health.py` passed.
- 2026-07-08: `python scripts/validate_repo_health.py` passed with `Repository health validation passed: M1 checks discovered and satisfied.`
- 2026-07-08: `python scripts/validate_lessons.py` failed before M2 content implementation as expected, detecting missing curriculum, techniques, device profiles, and lesson directory.
- 2026-07-08: `python -m py_compile scripts/validate_lessons.py` passed.
- 2026-07-08: `python scripts/validate_lessons.py` passed with `Lesson validation passed: M2 content model and curriculum checks satisfied.`
- 2026-07-08: `python scripts/validate_repo_health.py` passed after M2.
- 2026-07-08: `python scripts/check_asset_manifest.py` failed before M3 metadata implementation as expected, detecting missing manifest and fixtures.
- 2026-07-08: `python scripts/check_alt_text.py` failed before M3 metadata implementation as expected, detecting missing manifest.
- 2026-07-08: `python scripts/optimize_images.py --check` failed before M3 metadata implementation as expected, detecting missing generated asset directory.
- 2026-07-08: `python scripts/validate_lessons.py` failed before M3 lesson validation update as expected, detecting missing `device_behavior_dependency`.
- 2026-07-08: `python -m py_compile scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py scripts/validate_lessons.py scripts/validate_repo_health.py` passed.
- 2026-07-08: `python scripts/check_asset_manifest.py` passed.
- 2026-07-08: `python scripts/check_alt_text.py` passed.
- 2026-07-08: `python scripts/optimize_images.py --check` passed.
- 2026-07-08: `python scripts/validate_lessons.py` passed after M3.
- 2026-07-08: `python scripts/validate_repo_health.py` passed after M3.
- 2026-07-08: Temporary negative proof confirmed missing prompt, real-capture wording, forbidden real-photo path, oversized generated asset, weak alt text, and non-deferred device-behavior lessons fail validation.
- 2026-07-08: `python scripts/check_repo_health_fixtures.py` passed after CR-M3-001 resolution, proving forbidden-path fixtures under `tests/` are allowed while a secret-like value under `tests/` fails repository health with `SECRET_PATTERN`.
- 2026-07-08: `python scripts/validate_repo_health.py` passed after CR-M3-001 resolution.
- 2026-07-08: `python scripts/check_asset_manifest.py && python scripts/check_alt_text.py && python scripts/optimize_images.py --check && python scripts/validate_lessons.py` passed after CR-M3-001 resolution.
- 2026-07-08: `python -m py_compile scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py scripts/validate_lessons.py` passed after CR-M3-001 resolution.
- 2026-07-08: `python scripts/check_seed_lessons.py` failed before M4 implementation as expected, detecting shell lesson copy, missing overlays, missing generated assets, and draft review statuses.
- 2026-07-08: `python scripts/check_seed_lessons.py` passed after M4.
- 2026-07-08: `python scripts/validate_lessons.py` passed after M4.
- 2026-07-08: `python scripts/check_asset_manifest.py` passed after M4.
- 2026-07-08: `python scripts/check_alt_text.py` passed after M4.
- 2026-07-08: `python scripts/optimize_images.py --check` passed after M4.
- 2026-07-08: `python -m py_compile scripts/check_seed_lessons.py scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/validate_lessons.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py` passed after M4.
- 2026-07-08: `python scripts/check_seed_lessons.py && python scripts/validate_lessons.py && python scripts/check_asset_manifest.py && python scripts/check_alt_text.py && python scripts/optimize_images.py --check` passed after CR-M4-001 resolution.
- 2026-07-08: `python scripts/validate_all.py` failed before M5 implementation as expected because the aggregate validator did not exist.
- 2026-07-08: `python -m py_compile scripts/validate_all.py scripts/check_seed_lessons.py scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/validate_lessons.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py` passed after M5.
- 2026-07-08: `python scripts/validate_all.py` initially failed after `py_compile` because generated `__pycache__` bytecode was included in repository file iteration; M5 updated repository-health iteration to ignore generated Python cache directories.
- 2026-07-08: `python scripts/validate_all.py` passed after M5, including repository health, repository-health fixtures for forbidden paths, secret scanning, and broken links, lesson validation, seed lesson validation, asset manifest validation, alt-text validation, and generated image size checks.

## Outcome and retrospective

- Bootstrap workflow completed with PR https://github.com/xiongxianfei/open-photo-coach/pull/1.

## Readiness

- See `Current Handoff Summary`.
- PR handoff complete.
