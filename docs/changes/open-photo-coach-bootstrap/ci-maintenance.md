# CI Maintenance: OpenPhotoCoach Bootstrap

## Result

- Skill: ci-maintenance
- Status: reviewed
- Workflow file: `.github/workflows/validate-content.yml`
- PR checks: repository health, repository-health fixtures, lesson validation, seed lesson validation, asset manifest validation, alt text validation, generated image size check, and aggregate bootstrap validation
- Boundary checks: the same validation set runs on pushes to `main`
- Risk coverage: documentation, repository validators, generated assets, fixtures, workflow files, and secrets-adjacent validation are covered by project-owned commands
- Open blockers: none
- Next stage: verify

## Workflow Review

The workflow uses project-owned validation commands from the approved test spec and plan.
It does not invent commands.

The workflow runs on `pull_request` and on pushes to `main`.
It sets least-privilege `permissions: contents: read`.
It does not use secrets, `pull_request_target`, deployment permissions, package permissions, OIDC, releases, or self-hosted runners.

No path filters are used, so documentation, content, asset, script, and workflow changes cannot skip required validation.
No dependency cache is configured because the bootstrap has no dependency manifest or stable lockfile cache key.
Trusted version tags are used for `actions/checkout@v4` and `actions/setup-python@v5`; this is acceptable here because the workflow is read-only and unprivileged.

## Risk Coverage

| Changed surface | CI coverage | Command source |
|---|---|---|
| Repository documentation and health files | Repository health and aggregate validation | Test spec CMD1, CMD7 |
| Lesson metadata and curriculum | Lesson and aggregate validation | Test spec CMD2, CMD7 |
| Generated asset metadata and fixtures | Asset manifest and aggregate validation | Test spec CMD3, CMD7 |
| Alt text and overlays | Alt-text and aggregate validation | Test spec CMD4, CMD7 |
| Generated images stored in Git | Image-size and aggregate validation | Test spec CMD5, CMD7 |
| Seed lessons | Seed lesson and aggregate validation | Test spec CMD6, CMD7 |
| Validation scripts | All validation commands run in CI | Test spec CMD1-CMD7 |
| Workflow file | Covered by review for triggers, permissions, secrets, and path-filter safety | ci-maintenance review |

## Findings

None.

## Tradeoffs

- The workflow repeats individual validation commands and then runs `scripts/validate_all.py`; this costs extra time but gives both per-step failure location and one reviewer-facing aggregate command.
- No cache is used because there are no third-party dependencies to install.
- Hosted CI pass status is not claimed until GitHub runs the workflow.
