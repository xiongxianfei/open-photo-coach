## Result

- Skill: code-review
- Status: completed
- Artifacts changed: `docs/changes/open-photo-coach-bootstrap/reviews/code-review-m4-r1.md`, `docs/changes/open-photo-coach-bootstrap/review-log.md`, `docs/changes/open-photo-coach-bootstrap/review-resolution.md`, `docs/plans/2026-07-08-open-photo-coach-bootstrap.md`, `docs/plan.md`, `docs/changes/open-photo-coach-bootstrap/change.yaml`
- Open blockers: CR-M4-001
- Next stage: review-resolution
- Review status: changes-requested
- Material findings: CR-M4-001
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/open-photo-coach-bootstrap/reviews/code-review-m4-r1.md`
- Review log: `docs/changes/open-photo-coach-bootstrap/review-log.md`
- Review resolution: `docs/changes/open-photo-coach-bootstrap/review-resolution.md`
- Reviewed milestone: M4
- Milestone closeout: resolution-needed
- Remaining implementation milestones: M4, M5
- Required review-resolution: yes
- Finding IDs: CR-M4-001
- Verify readiness: not-claimed

## Review Inputs

- Diff/review surface: commit `1c64cb9` (`M4: add seed lessons and teaching assets`)
- Tracked governing branch state: governing artifacts, M1-M3 reviews, M4 implementation, validators, and lifecycle records are committed on `main`
- Governing artifacts: `specs/open-photo-coach-bootstrap.md`, `specs/open-photo-coach-bootstrap.test.md`, `docs/plans/2026-07-08-open-photo-coach-bootstrap.md`, `docs/architecture/system/architecture.md`
- Validation evidence reviewed directly: `python scripts/check_seed_lessons.py`, `python scripts/validate_lessons.py`, `python scripts/check_asset_manifest.py`, `python scripts/check_alt_text.py`, and `python scripts/optimize_images.py --check` passed during review

## Diff Summary

M4 completes the first three starter lessons, adds six generated educational PNG placeholders, adds prompt files, adds overlay metadata, updates the asset manifest, adds `scripts/check_seed_lessons.py`, wires seed lesson validation into CI, and updates lifecycle artifacts.
The implementation keeps the first release documentation-only and no-upload.

## Findings

## Finding CR-M4-001

- Finding ID: CR-M4-001
- Severity: major
- Location: `specs/open-photo-coach-bootstrap.test.md:128`; `specs/open-photo-coach-bootstrap.test.md:154`
- Evidence: T3 is an M2 curriculum-scope test but now lists `Command IDs: CMD2, CMD6` and `Automation location: scripts/validate_lessons.py, scripts/check_seed_lessons.py`. T5 is an M3 generated-asset metadata test but now lists `Command IDs: CMD3, CMD6` and includes `scripts/check_seed_lessons.py`. CMD6 is explicitly an M4 command that fails if the first three seed lessons, prompt-backed assets, or overlays are incomplete, so it cannot be a valid proof requirement for M2 or M3.
- Required outcome: Keep CMD6 scoped to M4 seed lesson proof cases, and restore T3/T5 to their original milestone-appropriate command mappings.
- Safe resolution path: Edit `specs/open-photo-coach-bootstrap.test.md` so T3 uses only CMD2 and `scripts/validate_lessons.py`, T5 uses only CMD3 and `scripts/check_asset_manifest.py`, while T12/T13/T14 retain CMD6 where it belongs. Rerun the M4 validation set and update lifecycle evidence before code-review rerun.
- needs-decision rationale: none

## Checklist Coverage

| Check | Verdict | Evidence |
| --- | --- | --- |
| Spec alignment | pass | The seed lessons cover R5/R6 and the manifest metadata covers R7/R8/R14 without adding app, upload, critique, real-photo, or professional-camera surfaces. |
| Test coverage | concern | M4 has direct proof via CMD6, but the test spec incorrectly assigns CMD6 to M2/M3 test cases T3 and T5. |
| Edge cases | pass | Prompt-backed assets, overlay references, generated labels, educational alt text, and image-size thresholds are covered by the executed validators. |
| Error handling | pass | `scripts/check_seed_lessons.py` reports stable failure codes and non-zero exits for incomplete seed lessons, missing assets, missing prompts, missing overlays, and wrong review statuses. |
| Architecture boundaries | pass | The change remains content and validation only; no runtime app, upload service, backend, real-phone sample storage, or AI critique surface is introduced. |
| Compatibility | concern | The test spec command mapping now implies earlier milestones depend on a M4 seed validator, which breaks milestone sequencing semantics. |
| Security/privacy | pass | The review found no upload, user-photo, face-analysis, or secret-handling expansion in the M4 diff. |
| Derived artifact currency | block | `specs/open-photo-coach-bootstrap.test.md` is not synchronized with the milestone proof boundaries because CMD6 is attached to T3/T5. |
| Unrelated changes | pass | The diff is otherwise scoped to M4 seed lessons, generated teaching placeholders, overlays, validation, workflow, and lifecycle state. |
| Validation evidence | pass | The M4 validation commands passed during review, but the proof-map documentation needs correction before M4 can close. |

## Direct-Proof Gaps

- None for M4 seed lesson completeness after CMD6 is kept scoped to M4 cases.

## Residual Risks

M4 remains open until CR-M4-001 is resolved and code-review reruns.
This review does not claim final verification, branch readiness, or PR readiness.
