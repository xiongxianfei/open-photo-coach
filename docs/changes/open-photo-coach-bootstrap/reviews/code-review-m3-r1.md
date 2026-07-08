## Result

- Skill: code-review
- Status: completed
- Artifacts changed: `docs/changes/open-photo-coach-bootstrap/reviews/code-review-m3-r1.md`, `docs/changes/open-photo-coach-bootstrap/review-log.md`, `docs/changes/open-photo-coach-bootstrap/review-resolution.md`, `docs/plans/2026-07-08-open-photo-coach-bootstrap.md`, `docs/plan.md`, `docs/changes/open-photo-coach-bootstrap/change.yaml`
- Open blockers: CR-M3-001
- Next stage: review-resolution
- Review status: changes-requested
- Material findings: CR-M3-001
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/open-photo-coach-bootstrap/reviews/code-review-m3-r1.md`
- Review log: `docs/changes/open-photo-coach-bootstrap/review-log.md`
- Review resolution: `docs/changes/open-photo-coach-bootstrap/review-resolution.md`
- Reviewed milestone: M3
- Milestone closeout: resolution-needed
- Remaining implementation milestones: M3, M4, M5
- Required review-resolution: yes
- Finding IDs: CR-M3-001
- Verify readiness: not-claimed

## Review Inputs

- Diff/review surface: commit `3a3fca3` (`M3: add generated asset validation`)
- Tracked governing branch state: governing artifacts, M1/M2 reviews, M3 implementation, and validators are committed on `main`
- Governing artifacts: `specs/open-photo-coach-bootstrap.md`, `specs/open-photo-coach-bootstrap.test.md`, `docs/plans/2026-07-08-open-photo-coach-bootstrap.md`, `docs/architecture/system/architecture.md`
- Validation evidence: M3 validator set passed; temporary negative checks proved manifest, alt-text, image-size, and device-behavior failures

## Diff Summary

M3 adds generated-asset manifest structure, overlay metadata placeholder, generated asset storage placeholders, prompt placement, fixture-backed asset validation, alt-text validation, image-size check mode, device-behavior deferral validation, and a GitHub Actions validation workflow.
It also changes `scripts/validate_repo_health.py` to ignore `tests/` while traversing repository files.

## Findings

## Finding CR-M3-001

- Finding ID: CR-M3-001
- Severity: major
- Location: `scripts/validate_repo_health.py:56`
- Evidence: `iter_repo_files()` now sets `ignored_roots = {".git", ".agents", "tests"}`. That same iterator is used by both `validate_forbidden_surfaces()` and `validate_no_obvious_secrets()`. A temporary review fixture containing an `OPENAI` + `_API_KEY` assignment with an `sk-`-style value under `tests/fixtures/m3/secret-regression.txt` still allowed `python scripts/validate_repo_health.py` to exit 0.
- Required outcome: Repository-health validation must continue scanning committed test files for obvious committed API-key patterns while still allowing M3 forbidden-path fixtures to exist under `tests/`.
- Safe resolution path: Split file iteration or filtering so only forbidden-surface checks ignore test fixtures. Keep secret scanning over all tracked repository files except internal tool/git directories, add direct negative proof for a secret under `tests/`, then rerun the M3 validation set.
- needs-decision rationale: none

## Checklist Coverage

| Check | Verdict | Evidence |
| --- | --- | --- |
| Spec alignment | concern | M3 covers generated-asset metadata, labeling, prompt references, size threshold, no real-photo paths, alt text, and device-behavior deferral, but the repo-health change weakens the no-committed-secret security requirement from the approved spec. |
| Test coverage | concern | Fixture-backed asset validation covers M3 generated-media cases, but there is no direct regression proof that test fixtures remain covered by secret scanning. |
| Edge cases | pass | Missing prompt, real-capture wording, forbidden real-photo path, oversized generated asset, weak alt text, and non-deferred device-behavior cases are directly proved. |
| Error handling | pass | New validators return non-zero with stable failure codes for invalid manifests, missing files, weak alt text, missing directories, unsupported image types, and non-deferred device behavior. |
| Architecture boundaries | pass | The change remains documentation/content validation only and adds no app, backend, upload, critique, or real photo sample product surface. |
| Compatibility | pass | M3 extends the M2 content model and leaves generated seed assets to M4. |
| Security/privacy | block | `tests/` is excluded from `validate_no_obvious_secrets()`, so committed API-key patterns under test fixtures are not detected. |
| Derived artifact currency | pass | Plan and change metadata reflect M3 as review-requested before this review; this review updates them to resolution-needed. |
| Unrelated changes | pass | Diff is limited to M3 validators, fixtures, asset metadata, prompt placement, workflow, and lifecycle state. |
| Validation evidence | concern | The reported validation commands pass, but the temporary secret fixture proves the selected checks are insufficient after the `tests/` exclusion. |

## Direct-Proof Gaps

- Secret scanning does not currently have a direct negative proof for `tests/` files.

## Residual Risks

M3 remains open until CR-M3-001 is resolved and code-review reruns.
This review does not claim final verification, branch readiness, or PR readiness.
