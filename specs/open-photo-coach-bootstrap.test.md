# OpenPhotoCoach Bootstrap Test Spec

## Status

active

## Related spec and plan

- Spec: `specs/open-photo-coach-bootstrap.md`
- Plan: `docs/plans/2026-07-08-open-photo-coach-bootstrap.md`
- Architecture/ADRs: `docs/architecture/system/architecture.md`; no ADRs

## Input artifact identities

| Input | Path | Status / Review state | Identity |
| --- | --- | --- | --- |
| Proposal | `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md` | accepted | owner accepted after proposal-review r2 |
| Proposal review | `docs/changes/open-photo-coach-bootstrap/reviews/proposal-review-r2.md` | approved | review status approved |
| Feature spec | `specs/open-photo-coach-bootstrap.md` | approved | spec-review r1 approved |
| Spec review | `docs/changes/open-photo-coach-bootstrap/reviews/spec-review-r1.md` | approved | review status approved |
| Architecture | `docs/architecture/system/architecture.md` | approved | architecture-review r1 approved |
| Architecture review | `docs/changes/open-photo-coach-bootstrap/reviews/architecture-review-r1.md` | approved | review status approved |
| Plan | `docs/plans/2026-07-08-open-photo-coach-bootstrap.md` | active | plan-review r1 approved |
| Plan review | `docs/changes/open-photo-coach-bootstrap/reviews/plan-review-r1.md` | approved | review status approved |

## Testing strategy

Unit-style validation tests will cover schema fields, duplicate IDs, asset metadata, prompt links, alt text, license notes, generated-source labeling, size limits, and excluded first-release surfaces.
Integration-style tests will run validators over small fixture repositories that represent valid and invalid bootstrap content.
Smoke checks will confirm required repository files and no out-of-scope app, upload, critique, real-photo, or site surfaces.
Manual checks will cover generated-image teaching quality, real-phone-capture wording, and documentation clarity.
Migration testing is not required because no prior content model exists.

## Requirement coverage map

| Requirement ID | Covered by | Level | Notes |
| --- | --- | --- | --- |
| R1 | T1, T16 | smoke, manual | Repository identity and README/vision coherence. |
| R2 | T1, T10 | smoke, unit | Documentation-only and excluded runtime surfaces. |
| R3 | T2 | unit | Apache-2.0 license surface. |
| R4 | T2, T6 | unit | CC BY 4.0 content and asset licensing. |
| R5 | T3, T12 | unit, integration | V1 curriculum scope and seed lesson coverage. |
| R6 | T4, T12 | unit, integration | Required lesson fields. |
| R7 | T5, T13 | unit, integration | Generated-asset metadata. |
| R8 | T6, T15 | unit, manual | Generated labeling and no real-capture wording. |
| R9 | T7 | unit | Direct Git storage threshold. |
| R10 | T10 | unit | No upload, critique, face analysis, or real photos. |
| R11 | T11, T15 | unit, manual | Device-physics topics deferred without real-sample policy. |
| R12 | T8 | unit | Visual concepts separated from device execution notes. |
| R13 | T9 | unit | Translation-ready schema without operational translations. |
| R14 | T6, T14 | unit, manual | Educational alt text and overlay explanation. |
| R15 | T4, T5, T6, T7, T10, T11 | unit | Validator failure coverage. |
| R16 | T1 | smoke | Contributor guidance includes normal GitHub review. |
| R17 | T1 | smoke | No brand/trademark review requirement in first release. |

## Example coverage map

| Example | Covered by | Notes |
| --- | --- | --- |
| E1 | T4, T12 | Complete lesson field validation and fixture. |
| E2 | T5, T6, T13 | Generated image metadata and labeling. |
| E3 | T10 | No user upload, critique, or real phone samples. |
| E4 | T3 | Curriculum index scope. |

## Edge case coverage

| Edge case | Covered by | Notes |
|---|---|---|
| EC1 | T5 | Missing prompt reference fails. |
| EC2 | T11 | Device-physics lesson without real-sample policy fails or is marked deferred. |
| EC3 | T9 | Translation-ready fields accepted; operational translation content rejected or ignored for release. |
| EC4 | T7 | Oversized generated asset fails size validation. |
| EC5 | T10 | Real phone sample storage fails first-release validation. |

## Validation commands

| Command ID | Command | Classification | Owner | Owning milestone | First required milestone | Failure behavior | Zero-test behavior | Evidence artifact | Safe mode / side-effect boundary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CMD1 | `python scripts/validate_repo_health.py` | planned-for-implementation | implementer | M1 | M1 code-review | Non-zero exit blocks milestone closeout. | Fails if no repository health checks are discovered. | terminal output and CI log | Local read-only filesystem checks. |
| CMD2 | `python scripts/validate_lessons.py` | planned-for-implementation | implementer | M2 | M2 code-review | Non-zero exit blocks milestone closeout. | Fails if no lesson fixtures or lessons are discovered after M2. | terminal output and CI log | Local read-only content checks. |
| CMD3 | `python scripts/check_asset_manifest.py` | planned-for-implementation | implementer | M3 | M3 code-review | Non-zero exit blocks milestone closeout. | Fails if no manifest checks are discovered after M3. | terminal output and CI log | Local read-only asset/metadata checks. |
| CMD4 | `python scripts/check_alt_text.py` | planned-for-implementation | implementer | M3 | M3 code-review | Non-zero exit blocks milestone closeout. | Fails if no alt-text checks are discovered after M3. | terminal output and CI log | Local read-only content checks. |
| CMD5 | `python scripts/optimize_images.py --check` | planned-for-implementation | implementer | M3 | M4 code-review | Non-zero exit blocks generated-asset closeout. | Passes with explicit no-image message before M4; fails after M4 if image checks are missing. | terminal output and CI log | Check mode only; no file writes. |
| CMD6 | `python scripts/check_seed_lessons.py` | planned-for-implementation | implementer | M4 | M4 code-review | Non-zero exit blocks seed lesson closeout. | Fails if the first three seed lessons, prompt-backed assets, or overlays are incomplete. | terminal output and CI log | Local read-only lesson and manifest checks. |
| CMD7 | `python scripts/validate_all.py` | planned-for-implementation | implementer | M5 | M5 code-review | Non-zero exit blocks documentation-release readiness. | Fails if any underlying bootstrap validator fails. | terminal output and CI log | Local read-only aggregate validation. |

## Milestone proof map

| Milestone | Required test IDs | Manual proof IDs | Command IDs | Evidence artifacts | Required before | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | T1, T2 | none | CMD1 | terminal output, changed files | M1 code-review | Establishes repo health and licensing. |
| M2 | T3, T4, T8, T9 | none | CMD2 | terminal output, fixtures | M2 code-review | Establishes content model. |
| M3 | T5, T6, T7, T10, T11 | none | CMD2, CMD3, CMD4 | terminal output, invalid fixtures | M3 code-review | Establishes validation boundary. |
| M4 | T12, T13, T14 | MQA1, MQA2 | CMD2, CMD3, CMD4, CMD5, CMD6 | terminal output, lesson files, asset metadata | M4 code-review | Proves seed lessons and generated assets. |
| M5 | T15, T16 | MQA1, MQA2, MQA3 | CMD1, CMD2, CMD3, CMD4, CMD5, CMD7 | terminal output, final diff inspection | M5 code-review | Proves first release coherence. |

## Test cases

### T1. Repository health and first-release scope

- Covers: R1, R2, R16, R17
- Level: smoke
- Command IDs: CMD1
- Fixture/setup: Repository after M1.
- Steps: Run repository health validation and inspect README/contributor guidance.
- Expected result: Required files exist, project is phone-first and documentation-only, normal GitHub review is described, and brand/trademark review is not required.
- Failure proves: Repository foundation does not match accepted bootstrap scope.
- Evidence artifact: terminal output and changed files.
- Automation location: `scripts/validate_repo_health.py`
- Required by milestone: M1

### T2. License surfaces

- Covers: R3, R4
- Level: unit
- Command IDs: CMD1
- Fixture/setup: Repository after M1.
- Steps: Validate `LICENSE`, `CONTENT_LICENSE.md`, and content/license references.
- Expected result: Code uses Apache-2.0 and content/assets use CC BY 4.0.
- Failure proves: Licensing contract is not visible or inconsistent.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_repo_health.py`
- Required by milestone: M1

### T3. V1 curriculum scope

- Covers: R5, E4
- Level: unit
- Command IDs: CMD2
- Fixture/setup: Curriculum index after M2.
- Steps: Validate V1 lesson entries.
- Expected result: Curriculum includes composition plus clean lens/focus/exposure, light direction, golden hour/harsh light, and background cleanup/lens choice foundations.
- Failure proves: V1 scope is missing accepted foundations.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_lessons.py`
- Required by milestone: M2

### T4. Lesson required fields

- Covers: R6, R15, E1
- Level: unit
- Command IDs: CMD2
- Fixture/setup: Valid and invalid lesson fixtures.
- Steps: Run lesson validation against complete and incomplete lessons.
- Expected result: Complete lessons pass; missing required fields and duplicate IDs fail.
- Failure proves: Lesson schema contract is unenforced.
- Evidence artifact: terminal output and fixtures.
- Automation location: `scripts/validate_lessons.py`
- Required by milestone: M2

### T5. Generated asset metadata traceability

- Covers: R7, R15, E2, EC1
- Level: unit
- Command IDs: CMD3
- Fixture/setup: Valid and invalid asset manifest fixtures.
- Steps: Validate generated image metadata and prompt references.
- Expected result: Missing source type, file path, prompt reference, provenance notes, license notes, review status, or alt text fails.
- Failure proves: Generated assets are not auditable.
- Evidence artifact: terminal output and fixtures.
- Automation location: `scripts/check_asset_manifest.py`
- Required by milestone: M3

### T6. Generated labeling and alt text

- Covers: R4, R8, R14, R15, E2
- Level: unit
- Command IDs: CMD3, CMD4
- Fixture/setup: Asset and lesson fixtures with valid and invalid labels/alt text.
- Steps: Run asset and alt-text validation.
- Expected result: Generated examples are labeled as generated educational examples, do not claim real phone capture, and include educational alt text.
- Failure proves: Generated-media transparency or accessibility contract is violated.
- Evidence artifact: terminal output.
- Automation location: `scripts/check_asset_manifest.py`, `scripts/check_alt_text.py`
- Required by milestone: M3

### T7. Generated asset size threshold

- Covers: R9, R15, EC4
- Level: unit
- Command IDs: CMD3, CMD5
- Fixture/setup: Asset fixtures below and above the configured size threshold.
- Steps: Run asset manifest validation and image check mode.
- Expected result: Oversized generated assets fail before direct Git storage is considered release-ready.
- Failure proves: Repository size risk is not controlled.
- Evidence artifact: terminal output.
- Automation location: `scripts/check_asset_manifest.py`, `scripts/optimize_images.py --check`
- Required by milestone: M3

### T8. Device profile separation

- Covers: R12
- Level: unit
- Command IDs: CMD2
- Fixture/setup: Device profile and lesson metadata fixtures.
- Steps: Validate reusable concept references and device-specific execution notes.
- Expected result: Lessons keep visual concepts reusable and device execution notes separate.
- Failure proves: Future device expansion would require rewriting concept lessons.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_lessons.py`
- Required by milestone: M2

### T9. Translation-ready but not operational

- Covers: R13, EC3
- Level: unit
- Command IDs: CMD2
- Fixture/setup: Lesson metadata with translation-ready fields and no published translation set.
- Steps: Validate schema fields and release scope.
- Expected result: Translation-ready fields pass; day-one operational translation content is not required.
- Failure proves: Translation scope is either missing or accidentally operationalized.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_lessons.py`
- Required by milestone: M2

### T10. Excluded first-release surfaces

- Covers: R2, R10, R15, E3, EC5
- Level: unit
- Command IDs: CMD1, CMD3
- Fixture/setup: Repository and asset fixtures containing forbidden upload, critique, face analysis, app, site, backend, or real-photo sample paths.
- Steps: Run repository health and asset validation.
- Expected result: Forbidden first-release surfaces fail validation.
- Failure proves: No-upload documentation-only boundary is unenforced.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_repo_health.py`, `scripts/check_asset_manifest.py`
- Required by milestone: M3

### T11. Device-physics lesson deferral

- Covers: R11, R15, EC2
- Level: unit
- Command IDs: CMD2
- Fixture/setup: Lesson fixture tagged as exact camera physics without accepted real-sample policy.
- Steps: Run lesson validation.
- Expected result: Lesson fails or must be marked deferred until a real-sample policy exists.
- Failure proves: Generated images could be used as camera-physics evidence.
- Evidence artifact: terminal output.
- Automation location: `scripts/validate_lessons.py`
- Required by milestone: M3

### T12. Complete seed lesson fixture

- Covers: R5, R6, E1
- Level: integration
- Command IDs: CMD2, CMD6
- Fixture/setup: Seed lessons after M4.
- Steps: Run lesson validation over real seed lesson directories.
- Expected result: Seed lessons pass schema and curriculum checks.
- Failure proves: Content model does not work for real lessons.
- Evidence artifact: terminal output and lesson files.
- Automation location: `scripts/validate_lessons.py`, `scripts/check_seed_lessons.py`
- Required by milestone: M4

### T13. Seed generated assets integrate with lessons

- Covers: R7, R8, E2
- Level: integration
- Command IDs: CMD3, CMD6
- Fixture/setup: Seed lesson generated assets and manifest after M4.
- Steps: Validate all lesson asset references against the manifest.
- Expected result: Every referenced generated image has prompt traceability, labels, license notes, provenance notes, review status, and alt text.
- Failure proves: Real lesson assets are not traceable.
- Evidence artifact: terminal output and asset manifest.
- Automation location: `scripts/check_asset_manifest.py`, `scripts/check_seed_lessons.py`
- Required by milestone: M4

### T14. Manual accessibility and overlay review

- Covers: R14, EC1
- Level: manual
- Command IDs: CMD4, CMD6
- Fixture/setup: Seed lessons and overlays after M4.
- Steps: Reviewer checks that alt text explains the learning point and overlays are supplemented by text.
- Expected result: Lessons can be understood without relying only on image pixels or color.
- Failure proves: Accessibility is decorative rather than educational.
- Evidence artifact: review notes in pull request.
- Automation location: `scripts/check_alt_text.py`, `scripts/check_seed_lessons.py`, manual
- Required by milestone: M4

### T15. Manual generated-media teaching review

- Covers: R8, R11
- Level: manual
- Command IDs: none
- Fixture/setup: Seed generated assets after M4 and final release review after M5.
- Steps: Reviewer checks that generated examples are educational, labeled, not real-capture claims, and not used for device-physics proof.
- Expected result: Generated assets support visual concepts without misleading camera behavior claims.
- Failure proves: Generated-media governance is insufficient.
- Evidence artifact: review notes in pull request.
- Automation location: manual
- Required by milestone: M4, M5

### T16. Final documentation-only release smoke

- Covers: R1-R17
- Level: smoke
- Command IDs: CMD1, CMD2, CMD3, CMD4, CMD5, CMD7
- Fixture/setup: Repository after M5.
- Steps: Run all validation commands and manually inspect first-release scope.
- Expected result: All validators pass and repository has no app, upload, critique, real-photo sample, or site surface.
- Failure proves: First-release repository is not coherent or scope-safe.
- Evidence artifact: terminal output and final review notes.
- Automation location: validation commands, `scripts/validate_all.py`, and manual review
- Required by milestone: M5

## Fixtures and data

- Valid lesson fixture with every R6 field.
- Invalid lesson fixtures for missing fields, duplicate ID, missing curriculum reference, and device-physics misuse.
- Valid asset manifest fixture with generated source type, prompt reference, license notes, provenance notes, review status, and alt text.
- Invalid asset manifest fixtures for missing prompt reference, missing alt text, real-capture claim, real-photo sample path, and oversized generated asset.
- Repository health fixture or test setup containing forbidden app/upload/critique/site paths.

## Mocking/stubbing policy

No network, image-generation API, upload service, or external storage will be called by tests.
Generated images may be represented by tiny fixture files for validation tests.
Manual visual review uses tracked seed assets only after M4.

## Migration or compatibility tests

No migration tests are required because there is no prior content model.
Compatibility checks focus on preserving `VISION.md`, README vision front matter, documentation-only scope, and future extension boundaries.

## Observability verification

Validation commands must print failed file paths and stable IDs when available.
Asset review status must be visible in `assets/manifests/assets.yaml`.

## Security/privacy verification

T10 verifies no first-release upload, critique, face analysis, app, backend, site, or real-photo sample surfaces.
Repository health checks also verify no API keys or generated-image secrets are committed when detectable by simple pattern checks.

## Performance checks

T7 verifies generated image size thresholds.
CMD5 runs in check mode and has no write, network, or publication side effects.

## Manual QA checklist

- MQA1: Confirm generated examples are labeled as generated educational examples.
- MQA2: Confirm generated examples are not presented as real phone captures or camera-physics evidence.
- MQA3: Confirm final README and lesson docs describe documentation-only, phone-first scope.

## What not to test and why

- Do not test mobile app behavior; no app exists in scope.
- Do not test website rendering; first public release is documentation-only.
- Do not test user upload or AI critique flows; they are explicitly out of scope.
- Do not test real phone sample ingestion; real phone samples are excluded from the first repository slice.
- Do not test external image-generation APIs; generation automation is not part of the first release.

## Uncovered gaps

None.

## Next artifacts

- `code-review M5`

## Follow-on artifacts

None yet.

## Readiness

Approved by test-spec-review r1 and updated through M5 implementation handoff.
