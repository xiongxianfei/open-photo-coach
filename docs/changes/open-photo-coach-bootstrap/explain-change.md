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
