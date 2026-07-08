# Review Resolution: open-photo-coach-bootstrap

## Findings

| Finding ID | Status | Required outcome | Owner decision needed |
|---|---|---|---|
| PR-001 | resolved | Clarify whether reviewer-agreement merge policy is provisional bootstrap guidance or durable governance, and record the corresponding governance source or bootstrap exception. | no |
| PR-002 | resolved | Add or explicitly dismiss the do-nothing/status-quo option in Options Considered. | no |
| CR-M3-001 | resolved | Repository-health validation must scan committed test files for obvious API-key patterns while still allowing M3 forbidden-path fixtures under `tests/`. | no |
| CR-M4-001 | open | Keep M4-only seed lesson validation mapped only to M4 test cases, not M2/M3 proof rows. | no |

## Resolution Notes

- PR-001 resolved by revising the proposal to treat reviewer agreement as ordinary GitHub review practice, not a durable project governance policy.
- PR-002 resolved by adding `O-00 Do nothing / leave the repository as template only` to Options Considered and rejecting it because the user selected bootstrap and `VISION.md` exists.
- CR-M3-001 resolved by splitting repository file iteration so forbidden-surface validation ignores `tests/` fixtures while secret scanning still scans the default repository surface. Added `scripts/check_repo_health_fixtures.py` to prove forbidden-path fixtures under `tests/` are allowed and a secret-like value under `tests/` still fails with `SECRET_PATTERN`. Code-review M3 r2 recorded `clean-with-notes`.
- CR-M4-001 opened by code-review M4 r1. Safe resolution is to restore T3 to CMD2 only, restore T5 to CMD3 only, keep CMD6 on M4 seed cases, and rerun the M4 validation set.
