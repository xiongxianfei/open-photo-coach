## Result

- Skill: proposal-review
- Review status: changes-requested
- Material findings: PR-001, PR-002
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/open-photo-coach-bootstrap/reviews/proposal-review-r1.md`
- Review log: `docs/changes/open-photo-coach-bootstrap/review-log.md`
- Review resolution: `docs/changes/open-photo-coach-bootstrap/review-resolution.md`
- Open blockers: PR-001 and PR-002 must be resolved before the proposal is ready to normalize to accepted.
- Immediate next stage: isolated stop

## Material Findings

## Finding PR-001

- Finding ID: PR-001
- Severity: high
- Location: `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md:95`, `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md:180`, `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md:412`
- Evidence: The proposal establishes contributor-visible merge governance: "Pull requests should merge only after reviewer agreement" and "Merge teaching-content pull requests only after reviewer agreement." The proposal-review standing gate says governance adoption and workflow-governance changes are blocked by missing standing artifacts unless the proposal identifies the bootstrap exception or creates/migrates the governance source.
- Required outcome: Either scope the reviewer-agreement rule as provisional contributor guidance for this bootstrap only, or add a same-slice governance artifact such as `CONSTITUTION.md` or a governance note and record the bootstrap exception explicitly in the proposal.
- Safe resolution path: Add a short proposal section or decision-log entry that names the governance source for PR merge policy. If the rule is provisional, state that final governance remains a follow-up and ensure the later artifact is listed in Next Artifacts. If the rule is intended as durable governance, add the governance artifact as a same-slice dependency before acceptance.
- needs-decision rationale: Owner or proposal author must decide whether PR review policy is provisional bootstrap guidance or durable governance.

## Finding PR-002

- Finding ID: PR-002
- Severity: medium
- Location: `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md:138`
- Evidence: The proposal compares Markdown-only guide, AI-generated gallery, structured curriculum, app-first critique, and professional-camera-first options. It does not include the do-nothing/status-quo option, while the proposal-review rule says not to ignore the `do nothing` option.
- Required outcome: Add an explicit do-nothing/status-quo option or explain why the option is not applicable for this project-bootstrap decision.
- Safe resolution path: Add `O-00 Do nothing / leave the repository as template only` to Options Considered, with strengths such as zero cost and weaknesses such as no path to the selected OpenPhotoCoach vision. Reject it with a decision rationale that the user has selected project bootstrap and the vision now exists.
- needs-decision rationale: none

## Review Dimensions

- Review dimensions:
  - Problem clarity: pass. The proposal explains the learner problem and generated-asset governance problem.
  - User value: pass. Learner and contributor behavior changes are concrete.
  - Option diversity: concern. Options are meaningfully different, but the do-nothing/status-quo baseline is missing.
  - Decision rationale: pass. O-03 follows from the vision and named tradeoffs.
  - Scope control: pass. Non-goals and scope budget clearly separate app, uploads, professional modules, translations, and trademark work.
  - Architecture awareness: pass. Repository structure, content model, asset flow, and device abstraction are visible at proposal depth.
  - Testability: pass. Validation areas cover schema, assets, prompts, accessibility, privacy, repository health, and security.
  - Risk honesty: pass. Generated-image accuracy, repository size, privacy, API keys, pedagogy, accessibility, and future expansion risks are named.
  - Rollout realism: concern. Rollout is plausible, but PR merge governance needs a standing governance source or explicit bootstrap treatment.
  - Readiness for spec: block. The proposal needs PR-001 and PR-002 resolved before it is ready to accept and use as spec input.

## Scope Preservation Review

- Scope-preservation result: pass with changes requested for governance handling. The proposal preserves the user's goals for OpenPhotoCoach, Apache-2.0, CC BY 4.0, documentation-only first release, generated-image Git storage, reviewer-gated PRs, expanded V1 curriculum, no user uploads, translation-ready schema, and no brand/trademark review. Deferred and out-of-scope items are classified in the scope budget.

## Recommended Proposal Edits

- Recommended edits:
  - For PR-001, add a governance decision that either makes the reviewer-agreement merge rule provisional for bootstrap or adds a governance artifact as a same-slice dependency.
  - For PR-001, if a governance artifact is added, include it in `Next Artifacts` and the scope budget.
  - For PR-002, add an `O-00 Do nothing / keep repository as template only` option to `Options Considered`, then reject it with concise rationale.
  - After resolving both findings, update `Readiness` to say the proposal is ready to accept or proceed to spec after review, not merely ready for proposal review.

## Recommendation

- Recommendation: changes-requested. The product direction is strong and fits `VISION.md`, but the proposal is not ready to accept until governance handling and the do-nothing option are resolved. No automatic downstream handoff; the immediate next stage is isolated proposal revision.
