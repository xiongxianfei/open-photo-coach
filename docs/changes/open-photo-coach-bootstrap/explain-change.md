# Change Rationale: OpenPhotoCoach Bootstrap

## Scope

This change implements the accepted OpenPhotoCoach bootstrap in milestone-sized slices.
M1 establishes repository health and licensing for a phone-first, documentation-only photography learning project.

## M1 Rationale

M1 replaces generic repository-template surfaces with OpenPhotoCoach-specific repository health files.
The milestone covers R1, R2, R3, R4, R16, and R17:

- repository documentation presents OpenPhotoCoach as phone-first;
- first-release documentation says the project is documentation-only and no-upload;
- code licensing is Apache-2.0;
- educational content licensing is CC BY 4.0;
- contribution guidance names normal GitHub review before teaching-content pull requests merge;
- brand or trademark review is not a first-release gate.

## Validation

M1 uses `python scripts/validate_repo_health.py`.
The validator was added first and failed against the pre-implementation template state, proving it detects missing M1 files and template wording.
After the repository-health files were added, `python -m py_compile scripts/validate_repo_health.py` and `python scripts/validate_repo_health.py` passed.

## M1 Files

- `README.md` now presents OpenPhotoCoach as phone-first, documentation-only, no-upload, and generated-image-aware.
- `CONTENT_LICENSE.md` records CC BY 4.0 for lesson text, prompts, generated examples, overlays, and future real photos.
- `CONTRIBUTING.md` records normal GitHub review before teaching-content pull requests merge.
- `CODE_OF_CONDUCT.md` and `SECURITY.md` remove template placeholders and reflect privacy and generated-media expectations.
- `.github/ISSUE_TEMPLATE/` contains lesson request, generated image quality, and bug report templates.
- `scripts/validate_repo_health.py` validates required M1 files, license markers, README/contributor scope, forbidden first-release surfaces, and obvious committed API-key patterns.

## M2 Rationale

M2 adds the first content model surfaces without adding generated assets, real photos, app code, uploads, or site rendering.
The milestone covers R5, R6, R12, and R13:

- `content/curriculum.yaml` records the accepted ten-lesson V1 scope across composition plus essential phone light, focus, and exposure foundations.
- `content/techniques.yaml` separates reusable visual concepts from device execution.
- `content/device-profiles.yaml` records phone controls as the primary surface and a future dedicated-camera profile as an extension point.
- `content/lessons/*` contains lesson shells with required metadata, practice, rubric, common mistakes, device notes, and translation-ready metadata.
- `scripts/validate_lessons.py` validates the M2 schema, duplicate lesson IDs, V1 scope, device profile references, and translation-ready-but-not-operational boundary.

The `.yaml` files are JSON-compatible YAML so the validator can run without adding a Python YAML dependency in the bootstrap slice.

## M2 Validation

`python scripts/validate_lessons.py` was added before the M2 content files and failed against the missing content model.
After the content model was added, these checks passed:

- `python -m py_compile scripts/validate_lessons.py`
- `python scripts/validate_lessons.py`
- `python scripts/validate_repo_health.py`

## M3 Rationale

M3 adds generated-asset governance without adding seed generated teaching images yet.
The milestone covers R7, R8, R9, R10, R11, R14, and R15:

- `assets/manifests/assets.yaml` defines generated-asset settings, direct-Git size threshold, and overlay metadata.
- `assets/generated/`, `assets/overlays/`, and `assets/thumbnails/` establish tracked storage locations.
- `content/lessons/002-rule-of-thirds/prompts/README.md` documents prompt placement before concrete prompt files arrive in M4.
- `scripts/check_asset_manifest.py` validates generated source type, prompt references, provenance notes, CC BY 4.0 license notes, review status, labels, real-capture wording, forbidden storage paths, and file-size threshold.
- `scripts/check_alt_text.py` validates educational alt text and text equivalents for assets and overlays.
- `scripts/optimize_images.py --check` validates generated image file sizes in check-only mode.
- `scripts/validate_lessons.py` now rejects device-behavior-dependent lessons unless they are deferred.
- `.github/workflows/validate-content.yml` wires repository, lesson, asset, alt-text, and image-size validation into GitHub Actions without secrets.

M3 uses durable fixture cases under `tests/fixtures/m3/asset-manifest/` so invalid generated-asset cases are checked without adding real photos, upload flows, or app code.
Repository-health validation ignores `tests/` because forbidden-path fixtures intentionally include rejected paths; asset validation owns those fixture assertions.

## M3 Validation

The M3 validators were added before the manifest, directories, and updated lesson fields existed.
They failed as expected on missing M3 surfaces.
After implementation, these checks passed:

- `python -m py_compile scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py scripts/validate_lessons.py scripts/validate_repo_health.py`
- `python scripts/check_asset_manifest.py`
- `python scripts/check_alt_text.py`
- `python scripts/optimize_images.py --check`
- `python -m py_compile scripts/check_seed_lessons.py scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/validate_lessons.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py`
- `python scripts/validate_lessons.py`
- `python scripts/validate_repo_health.py`

Temporary negative proof also confirmed that asset-manifest fixtures reject invalid cases, oversized generated files fail image-size checks, weak alt text fails, and device-behavior lessons must be deferred.

## M3 Review-Resolution Rationale

Code-review M3 r1 found that repository-health validation ignored all files under `tests/`, which allowed forbidden-path fixtures but also removed secret scanning from test files.
The resolution separates those concerns:

- `scripts/validate_repo_health.py` now lets each check choose its ignored roots.
- Forbidden-surface validation ignores `tests/` because M3 intentionally stores rejected path fixtures there.
- Secret scanning uses the default repository file surface and therefore includes committed test files while still excluding internal `.git` and `.agents` directories.
- `scripts/check_repo_health_fixtures.py` copies the repository into temporary workspaces and proves both sides directly: forbidden-path fixtures under `tests/` do not fail repository health, and a constructed secret-like value under `tests/` does fail with `SECRET_PATTERN`.
- `.github/workflows/validate-content.yml` runs the repository-health fixture proof in CI alongside the regular repository health check.

The review evidence note was also rewritten to avoid storing a literal fake key assignment in tracked documentation, so the broader scanner can run over docs without tripping on its own regression description.

## M3 Review-Resolution Validation

After the CR-M3-001 fix, these checks passed:

- `python scripts/check_repo_health_fixtures.py`
- `python scripts/validate_repo_health.py`
- `python scripts/check_asset_manifest.py && python scripts/check_alt_text.py && python scripts/optimize_images.py --check && python scripts/validate_lessons.py`
- `python -m py_compile scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py scripts/validate_lessons.py`

## M4 Rationale

M4 turns the first three lesson shells into complete starter lessons that exercise the content model:

- `001-clean-lens-focus-exposure` teaches lens cleaning, tap focus, and exposure adjustment as a pre-composition quality check.
- `002-rule-of-thirds` teaches off-center subject placement only when the surrounding frame space has a purpose.
- `003-center-composition-symmetry` teaches deliberate center placement and balanced frame edges.

Each seed lesson now includes concept explanation, good/bad example discussion, phone action, practice drill, self-check rubric, common mistakes, annotations, prompts, and `needs-review` status.
The generated teaching assets are small controlled PNG placeholders with prompt references, CC BY 4.0 license notes, provenance notes, educational alt text, and generated-example labels.
They are intentionally not presented as real phone captures or device-physics evidence.

M4 also adds `scripts/check_seed_lessons.py` because broad schema validation could pass while a seed lesson still contained shell copy.
The seed validator directly checks that the first three lessons have completed lesson sections, supporting exercise/rubric copy, overlay references, at least two generated assets per lesson, prompt-backed image files, and review statuses ready for M4 review.

## M4 Validation

`python scripts/check_seed_lessons.py` was added first and failed against the existing shell state, proving it detects incomplete seed lessons and missing generated assets.
After the lessons, prompts, overlays, manifest entries, and generated PNG placeholders were added, these checks passed:

- `python scripts/check_seed_lessons.py`
- `python scripts/validate_lessons.py`
- `python scripts/check_asset_manifest.py`
- `python scripts/check_alt_text.py`
- `python scripts/optimize_images.py --check`

## M4 Review-Resolution Rationale

Code-review M4 r1 found that `specs/open-photo-coach-bootstrap.test.md` attached the new M4-only CMD6 seed lesson validator to T3 and T5, which are M2/M3 proof rows.
The resolution restores the milestone boundary:

- T3 uses only CMD2 and `scripts/validate_lessons.py`.
- T5 uses only CMD3 and `scripts/check_asset_manifest.py`.
- T12, T13, and T14 retain CMD6 because they are the M4 seed lesson proof cases.

After the mapping fix, the M4 validation set passed again.

## M5 Rationale

M5 prepares the documentation-only bootstrap for review as one coherent release slice.
It does not add an app, website renderer, upload flow, critique feature, real-photo storage, or professional-device module.

The milestone adds:

- `scripts/validate_all.py`, an aggregate read-only validation command for repository health, repository-health fixtures, lessons, seed lessons, asset metadata, alt text, and generated image sizes;
- local Markdown link validation inside `scripts/validate_repo_health.py`;
- a repository-health fixture proving broken local Markdown links fail validation;
- `docs/release-readiness.md`, which records the documentation-only release boundary and reviewer expectations;
- README and CI references to the full validation command;
- M5 proof-map updates that add CMD7 without changing T3, T5, or M4-only CMD6 ownership;
- a generated-cache exclusion in repository-health file iteration so local `py_compile` output does not affect source validation.

## M5 Validation

`python scripts/validate_all.py` failed before implementation because the aggregate command did not exist.
After M5 implementation, these checks passed:

- `python -m py_compile scripts/validate_all.py scripts/check_seed_lessons.py scripts/check_repo_health_fixtures.py scripts/validate_repo_health.py scripts/validate_lessons.py scripts/check_asset_manifest.py scripts/check_alt_text.py scripts/optimize_images.py`
- `python scripts/validate_all.py`
