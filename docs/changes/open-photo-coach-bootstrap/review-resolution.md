# Review Resolution: open-photo-coach-bootstrap

## Summary

- Closeout status: closed
- Material findings resolved: 4
- Findings requiring owner decision: 0
- Open findings: 0

## Findings

| Finding ID | Status | Required outcome | Owner decision needed |
|---|---|---|---|
| PR-001 | resolved | Clarify whether reviewer-agreement merge policy is provisional bootstrap guidance or durable governance, and record the corresponding governance source or bootstrap exception. | no |
| PR-002 | resolved | Add or explicitly dismiss the do-nothing/status-quo option in Options Considered. | no |
| CR-M3-001 | resolved | Repository-health validation must scan committed test files for obvious API-key patterns while still allowing M3 forbidden-path fixtures under `tests/`. | no |
| CR-M4-001 | resolved | Keep M4-only seed lesson validation mapped only to M4 test cases, not M2/M3 proof rows. | no |

## Resolution Notes

- PR-001 resolved by revising the proposal to treat reviewer agreement as ordinary GitHub review practice, not a durable project governance policy.
- PR-002 resolved by adding `O-00 Do nothing / leave the repository as template only` to Options Considered and rejecting it because the user selected bootstrap and `VISION.md` exists.
- CR-M3-001 resolved by splitting repository file iteration so forbidden-surface validation ignores `tests/` fixtures while secret scanning still scans the default repository surface. Added `scripts/check_repo_health_fixtures.py` to prove forbidden-path fixtures under `tests/` are allowed and a secret-like value under `tests/` still fails with `SECRET_PATTERN`. Code-review M3 r2 recorded `clean-with-notes`.
- CR-M4-001 resolved by restoring T3 to CMD2 and `scripts/validate_lessons.py`, restoring T5 to CMD3 and `scripts/check_asset_manifest.py`, and leaving CMD6 only on M4 seed cases T12/T13/T14. Code-review M4 r2 recorded `clean-with-notes`.

## Shared Validation Evidence

| Scope | Evidence |
|---|---|
| CR-M3-001 | `python scripts/check_repo_health_fixtures.py` passed and directly proved forbidden-path fixtures under `tests/` are allowed while a secret-like value under `tests/` fails. |
| CR-M4-001 | `python scripts/check_seed_lessons.py && python scripts/validate_lessons.py && python scripts/check_asset_manifest.py && python scripts/check_alt_text.py && python scripts/optimize_images.py --check` passed after CMD6 was restored to M4-only test cases. |
| Final smoke | `python scripts/validate_all.py` passed after final holistic code-review and explain-change. |

## Closeout Checklist

- All material findings have final disposition `resolved`.
- No finding has `needs-decision`.
- Follow-up review rounds are recorded for CR-M3-001 and CR-M4-001.
- `review-log.md` records later clean review rounds for resolved material findings.
