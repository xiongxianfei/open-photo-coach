# Proposal Review R1: Add Foundation-Extension Lessons

## Result

- Skill: proposal-review
- Review status: changes-requested
- Material findings: PR-FEL-001
- Recording status: recorded
- Recording blocker: none
- Review record: `docs/changes/add-foundation-extension-lessons/reviews/proposal-review-r1.md`
- Review log: `docs/changes/add-foundation-extension-lessons/review-log.md`
- Review resolution: `docs/changes/add-foundation-extension-lessons/review-resolution.md`
- Open blockers: PR-FEL-001
- Immediate next stage: isolated stop; proposal amendment and owner acceptance are needed before spec authoring relies on this direction.

## Material Findings

## Finding PR-FEL-001

- Finding ID: PR-FEL-001
- Severity: major
- Location: `docs/proposals/2026-07-09-add-foundation-extension-lessons.md:348` and `docs/proposals/2026-07-09-add-foundation-extension-lessons.md:385`
- Evidence: The proposal still lists OQ-01 through OQ-07 as open questions, and its readiness section says it is not specification-ready until proposal review confirms the seven-lesson scope, curriculum layer label, generated-asset expectations, device-behavior caveats, navigation approach, and validation direction. The review has confirmed those decisions, but the tracked proposal has not recorded them as proposal decisions.
- Required outcome: Revise the proposal so the confirmed open-question resolutions are recorded as explicit decisions, and update readiness to state that the amended proposal is ready for acceptance review rather than still waiting for proposal-review confirmation.
- Safe resolution path: Add a proposal-level decision section or decision-log entries that record: lessons 011-017 are V1.1 Foundation Extensions; every lesson needs concrete visual examples; generated examples are expected for 011, 012, 013, and 017 and optional or caveated for 014, 015, and 016; annotated PNGs are used only where they clarify the primary visual decision; motion and editing teach conceptual judgment with device-behavior caveats and defer exact phone behavior to a real-phone sample proposal; root `README.md` stays project-oriented while `learn/README.md` is the curriculum map; proposal closure does not require implementation of all seven lessons; use-case guides are deferred. Then adjust readiness to acceptance-review wording.
- needs-decision rationale: none

## Review Dimensions

| Dimension | Result | Notes |
|---|---|---|
| Problem clarity | pass | The proposal frames a real learner gap: the core lessons teach named composition and lighting ideas, but do not fully teach viewpoint, storytelling, subject hierarchy, timing, motion, editing judgment, or design elements. |
| User value | pass | Learner value is concrete: better decisions about what to photograph, where to stand, when to shoot, how to handle motion, and how to finish a photo with restraint. |
| Option diversity | pass | Options include stopping after core lessons, short text-only tips, use-case guides, full foundation-extension lessons, upload-based review, website/app work, and professional-camera lessons. |
| Decision rationale | concern | Option O-03 is the right recommendation, but the open-question decisions need to be recorded directly before the proposal can be accepted or used by spec. |
| Scope control | pass | Non-goals clearly exclude website/app work, uploads, AI critique, real-phone sample library, professional-camera modules, translations, governance changes, and use-case guides. |
| Architecture awareness | pass | The proposal identifies content, lesson-model, navigation, generated-asset, overlay, manifest, and validation surfaces without introducing a runtime system. |
| Testability | pass | The proposal names lesson coverage, required sections, asset metadata, annotation quality, accessibility, links, scope boundaries, and manual review. |
| Risk honesty | pass | Risks include curriculum sprawl, abstraction, generated-media ambiguity, editing drift, motion illustration limits, asset growth, accessibility, and style drift. |
| Rollout realism | pass | Rollout starts with lesson structure and learning goals before assets; rollback can demote individual lessons or remove unclear assets. |
| Readiness for spec | concern | The proposal is close, but the tracked artifact still says proposal review must confirm decisions that are now known. |

## Scope Preservation Review

- Scope-preservation result: pass.
- The initial goals are visible and classified: add seven extension lessons, improve document quality and depth, stay document-first, preserve phone-first learning, use generated teaching assets appropriately, and avoid misleading real-device claims.
- Deferred and out-of-scope work has explicit routing: real-phone samples require a separate proposal; use-case guides and professional-camera modules are follow-ups; website/app work and upload/critique are out of scope.

## Vision Fit Review

- Vision-fit result: pass.
- The proposal uses the required `fits the current vision` value.
- The direction aligns with `VISION.md`: phone-first visual judgment, generated images as instructional assets, no-upload core learning, clear caveats for device-dependent topics, and no drift toward gear, social, automated editing, or professional-production depth.

## Standing Artifact Gate Review

- Standing-gate result: pass.
- Root `VISION.md` exists.
- This is not a bootstrap, governance, source-of-truth, or release-policy proposal.

## Recommended Proposal Edits

- Record OQ-01 through OQ-07 as settled decisions rather than unresolved open questions.
- Add a proposal-level foundation-extension completion contract for the downstream spec to refine: stable lesson ID and title, primary teaching decision, concept explanation, weak and improved example, visual explanation, phone action, practice drill, self-check rubric, diagnostic questions, reshoot guidance, common mistakes, related lessons, when to break the rule, generated-media label if applicable, alt text and text equivalent, and device-behavior caveat if applicable.
- Make generated-asset expectations concrete by lesson: `011` expected, `012` expected, `013` expected, `014` optional/selective, `015` optional with caveat, `016` optional with caveat, `017` expected.
- Tighten lesson 016 framing to protect scope, for example `Editing Basics for Phone Photos: Clarify, Don't Rescue`.
- Update readiness to: ready for acceptance review; ready to feed `docs/specs/add-foundation-extension-lessons.md` and `docs/specs/add-foundation-extension-lessons.test.md` after owner acceptance; not implementation-ready until the downstream spec and test plan define completion, validation, generated-asset, accessibility, and scope-boundary checks.

## Recommendation

- Recommendation: changes requested.
- Reason: the proposal direction is strong and vision-aligned, but the tracked artifact still leaves proposal-review decisions open and therefore should not be accepted or used by spec until those decisions are recorded.
- Next step: amend the proposal to resolve PR-FEL-001, then rerun proposal-review or owner acceptance review.
- Immediate next stage: isolated stop; no automatic handoff to spec from this review.
