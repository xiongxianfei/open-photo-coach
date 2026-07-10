# OpenPhotoCoach Project Map

## Map metadata

- Map status: current
- Scope: repository
- Baseline: `7935807+dirty`
- Last reviewed: 2026-07-09
- Coverage: `README.md`, `VISION.md`, `learn/`, `content/`, `assets/manifests/assets.yaml`, `scripts/validate_all.py`, `.github/workflows/validate-content.yml`, `docs/architecture/system/architecture.md`, `docs/release-readiness.md`, `docs/plan.md`, `specs/`
- Exclusions: full line-by-line audit of every lesson page, every prompt, every PNG binary, and every historical review artifact
- Parent map: not-applicable
- Known gaps: hosted CI was not executed during this map refresh; visual quality of PNG assets was not re-reviewed; inspected uncommitted paths are `README.md` and `docs/project-map.md`

## Purpose and scope

This map orients contributors and maintainers to the current OpenPhotoCoach repository.
It records observed current state only.
It does not approve future architecture, implementation readiness, review readiness, branch readiness, PR readiness, or release readiness.

## System overview

OpenPhotoCoach is currently a documentation-only photography learning repository.
The learner-facing surface is `learn/`, which lists ten V1 phone-foundation lessons and explains that learners practice with their own phones outside the repository.
Evidence: `learn/README.md`, `content/curriculum.yaml`.

The contributor-facing source model lives under `content/`.
It contains the curriculum index, technique index, device profiles, and one lesson directory per V1 lesson with lesson text, exercises, rubrics, annotations, metadata, and prompts.
Evidence: `content/curriculum.yaml`, `content/techniques.yaml`, `content/device-profiles.yaml`, `content/lessons/004-leading-lines/lesson.yaml`.

Generated teaching images and annotated PNGs are tracked repository assets.
The asset manifest records source type, file path, prompt reference, provenance notes, license notes, review status, alt text, labels, lesson references, and a 10 MB generated-asset limit.
Evidence: `assets/manifests/assets.yaml`.

Validation scripts are the enforcement boundary.
The aggregate command is `python scripts/validate_all.py`, which runs repository health, fixture, lesson, V1 completion, seed lesson, asset manifest, alt text, and generated image size checks.
Evidence: `scripts/validate_all.py`.

## Repository layout

| Path | Current responsibility | Evidence |
|---|---|---|
| `README.md` | Root user and contributor entry point. | `README.md` |
| `VISION.md` | Product thesis, audience, boundaries, and success signals. | `VISION.md` |
| `learn/` | Learner-facing Markdown lessons and learner index. | `learn/README.md` |
| `content/` | Structured lesson source, curriculum, technique, device profile, prompt, exercise, rubric, and annotation files. | `content/curriculum.yaml`, `content/device-profiles.yaml` |
| `assets/generated/` | Generated base teaching images. | `assets/manifests/assets.yaml` |
| `assets/overlays/` | Annotated PNG explanation assets and overlay placeholders. | `assets/manifests/assets.yaml` |
| `assets/manifests/` | Asset metadata and validation settings. | `assets/manifests/assets.yaml` |
| `scripts/` | Local validation scripts. | `scripts/validate_all.py` |
| `tests/fixtures/` | Validator fixture cases for repository health, assets, and V1 lesson completion. | `tests/fixtures/complete-v1-lessons/valid/expected.json` |
| `.github/` | Issue templates and content validation workflow. | `.github/workflows/validate-content.yml` |
| `docs/` | Architecture, plans, proposals, change records, release readiness, and project orientation. | `docs/architecture/system/architecture.md`, `docs/plan.md` |
| `specs/` | Feature requirements and test specifications. | `specs/open-photo-coach-bootstrap.md`, `specs/complete-v1-learner-lessons.md` |

## Runtime flow

No learner runtime service is present.
The first-release learner experience is static Markdown plus tracked image assets.
Evidence: `docs/architecture/system/architecture.md`, `docs/release-readiness.md`.

Observed authoring and validation flow:

```text
lesson source in content/
  -> learner-facing Markdown in learn/
  -> generated images and overlays in assets/
  -> asset metadata in assets/manifests/assets.yaml
  -> local validation through scripts/validate_all.py
  -> pull request validation through .github/workflows/validate-content.yml
```

This flow is statically traced from repository files.
It was not runtime-observed by this map refresh.

## Data flow

The repository data model is file-based.
The curriculum index lists ten V1 lessons, each with lesson ID, title, technique, category, and level.
Evidence: `content/curriculum.yaml`.

The technique index names the visual concept for each technique.
Evidence: `content/techniques.yaml`.

The device profile file defines `phone` as the primary profile and `future-dedicated-camera` as a non-primary future profile.
Evidence: `content/device-profiles.yaml`.

Asset metadata connects lesson references to generated images, prompt files, review status, generated labels, and alt text.
Evidence: `assets/manifests/assets.yaml`.

No database, user data store, upload storage, real-photo sample library, or external object store is observed.
Evidence: `docs/architecture/system/architecture.md`, `docs/release-readiness.md`.

## External boundaries

GitHub is an external boundary for pull requests, issue templates, and GitHub Actions validation.
Evidence: `.github/workflows/validate-content.yml`, `.github/ISSUE_TEMPLATE/`.

No external image-generation API integration is configured in the repository.
Generated images are stored as checked-in assets and prompts are stored as lesson source files.
Evidence: `docs/architecture/system/architecture.md`, `assets/manifests/assets.yaml`.

No app, backend, upload service, CDN, object storage, or deployment platform is observed.
Evidence: `docs/architecture/system/architecture.md`, `docs/release-readiness.md`.

## Test map

Configured local aggregate command:

```sh
python scripts/validate_all.py
```

Configured checks inside the aggregate command:

| Check | Script | Evidence |
|---|---|---|
| Repository health | `scripts/validate_repo_health.py` | `scripts/validate_all.py` |
| Repository health fixtures | `scripts/check_repo_health_fixtures.py` | `scripts/validate_all.py` |
| Lesson schema and curriculum | `scripts/validate_lessons.py` | `scripts/validate_all.py` |
| V1 learner lesson completion | `scripts/check_v1_lessons.py` | `scripts/validate_all.py` |
| Seed lessons | `scripts/check_seed_lessons.py` | `scripts/validate_all.py` |
| Asset manifest | `scripts/check_asset_manifest.py` | `scripts/validate_all.py` |
| Alt text | `scripts/check_alt_text.py` | `scripts/validate_all.py` |
| Generated image sizes | `scripts/optimize_images.py --check` | `scripts/validate_all.py` |

Executed during this map refresh:

| Command | Result |
|---|---|
| `git status --short --branch` | exit 0 |
| `git log --oneline -5` | exit 0 |
| `rg --files` | exit 0 |
| `git rev-parse --short HEAD` | exit 0 |
| `python scripts/validate_all.py` | exit 0 |

The full local validation suite passed during this map refresh.

## CI and release map

GitHub Actions runs the content validation workflow on pull requests and pushes to `main`.
The workflow checks repository health, repository-health fixtures, lessons, seed lessons, asset manifest, alt text, generated image size, and the aggregate validation command.
Evidence: `.github/workflows/validate-content.yml`.

Release readiness is documentation-only.
The release boundary excludes a mobile app, website renderer, backend service, photo upload flow, personalized AI critique, face analysis, public user-photo workflow, real phone sample library, and professional-camera module.
Evidence: `docs/release-readiness.md`.

## Architecture rules observed

The first release is documentation-only.
Evidence: `docs/architecture/system/architecture.md`, `docs/release-readiness.md`.

Generated teaching images must be labeled educational assets and must not be represented as real phone captures.
Evidence: `docs/architecture/system/architecture.md`, `assets/manifests/assets.yaml`.

The content model is phone-first and translation-ready, but translations are not operational from day one.
Evidence: `docs/architecture/system/architecture.md`, `content/device-profiles.yaml`.

Validation is the repository health boundary rather than a runtime service.
Evidence: `docs/architecture/system/architecture.md`, `scripts/validate_all.py`.

## Risk areas

Generated assets are stored directly in Git.
The manifest currently sets a 10 MB generated-asset limit, but repository growth remains a maintenance risk as the asset library expands.
Evidence: `assets/manifests/assets.yaml`, `docs/architecture/system/architecture.md`.

Most generated examples and overlays have `needs-review` status.
That is compatible with current traceability, but publication approval requires future review discipline.
Evidence: `assets/manifests/assets.yaml`.

There is no rendered website or app.
Markdown is usable, but learners must navigate repository files directly.
Evidence: `docs/architecture/system/architecture.md`, `learn/README.md`.

## Open questions

- Should the next learner-facing surface remain plain Markdown, or should the project add a documentation site renderer?
- What process moves generated assets from `needs-review` to approved instructional use?
- Should future learner support documents live under `learn/` before adding new lesson topics?
- When real phone samples are eventually introduced, what consent, metadata, storage, and privacy model will govern them?

## Area maps

Not observed in the mapped scope.
No area maps exist yet, and the root map is still short enough to own the repository-level orientation.

## Evidence trail

| Evidence | Type | Result |
|---|---|---|
| `README.md` | source | Root project entry point inspected. |
| `learn/README.md` | source | Learner-facing lesson index inspected. |
| `content/curriculum.yaml` | source | Ten-lesson V1 curriculum inspected. |
| `content/techniques.yaml` | source | Technique index inspected. |
| `content/device-profiles.yaml` | source | Phone and future-device profiles inspected. |
| `content/lessons/004-leading-lines/lesson.yaml` | source | Representative lesson metadata inspected. |
| `assets/manifests/assets.yaml` | source | Generated asset metadata and size settings inspected. |
| `scripts/validate_all.py` | source | Aggregate local validation command inspected. |
| `.github/workflows/validate-content.yml` | source | CI workflow inspected. |
| `docs/architecture/system/architecture.md` | source | Documentation-only architecture boundary inspected. |
| `docs/release-readiness.md` | source | Release boundary inspected. |
| `git status --short --branch` | executed command | exit 0. |
| `git log --oneline -5` | executed command | exit 0. |
| `rg --files` | executed command | exit 0. |
| `git rev-parse --short HEAD` | executed command | exit 0. |
| `python scripts/validate_all.py` | executed command | exit 0. |
