# Review Resolution: open-photo-coach-bootstrap

## Findings

| Finding ID | Status | Required outcome | Owner decision needed |
|---|---|---|---|
| PR-001 | resolved | Clarify whether reviewer-agreement merge policy is provisional bootstrap guidance or durable governance, and record the corresponding governance source or bootstrap exception. | no |
| PR-002 | resolved | Add or explicitly dismiss the do-nothing/status-quo option in Options Considered. | no |
| CR-M3-001 | open | Repository-health validation must scan committed test files for obvious API-key patterns while still allowing M3 forbidden-path fixtures under `tests/`. | no |

## Resolution Notes

- PR-001 resolved by revising the proposal to treat reviewer agreement as ordinary GitHub review practice, not a durable project governance policy.
- PR-002 resolved by adding `O-00 Do nothing / leave the repository as template only` to Options Considered and rejecting it because the user selected bootstrap and `VISION.md` exists.
- CR-M3-001 opened by code-review M3 r1. Safe resolution is to split forbidden-surface filtering from secret scanning, add direct negative proof for a secret-like value under `tests/`, and rerun the M3 validation set.
