# Proposal: Complete V1 Learner Lessons

**Proposal path:** `docs/proposals/2026-07-09-complete-v1-learner-lessons.md`
**Date:** 2026-07-09
**Status:** accepted
**Decision type:** content expansion, learner experience, generated-asset workflow

## Status

accepted

This proposal records the accepted direction for completing the OpenPhotoCoach V1 learner lesson set.
It has incorporated first-pass review amendments and proposal-review approval.
It is ready for specification.
It is not ready for implementation planning, image generation work, branch work, or release.

## Problem

OpenPhotoCoach now has a bootstrapped repository, a phone-first vision, a V1 curriculum, and three complete starter lessons.
Lessons 4-10 exist as content-model shells, but they are not yet complete learner experiences.

The current learner path is therefore too short to prove the V1 promise.
A learner can practice clean lens/focus/exposure, rule of thirds, and center composition, but cannot yet move through the broader phone foundations curriculum covering leading lines, foreground depth, framing, negative space, light direction, golden hour versus harsh light, and background cleanup with lens choice.

The next problem is not app delivery.
The next problem is content depth and teaching clarity: each remaining V1 lesson should connect one visual concept to high-quality generated examples, readable annotated PNG explanations, concrete phone actions, practice drills, self-check rubrics, and common mistakes.

## Goals

| ID | Goal |
|---|---|
| G-01 | Complete learner-facing lessons 4-10 for the existing V1 curriculum. |
| G-02 | Use high-quality generated examples for controlled visual teaching comparisons. |
| G-03 | Add annotated PNG explanations that make the visual decision clear without relying on abstract diagrams. |
| G-04 | Pair every lesson with phone-first actions, practice drills, self-check rubrics, and common mistakes. |
| G-05 | Store prompts, generated asset metadata, overlay metadata, alt text, text equivalents, provenance notes, and review status with the lessons they serve. |
| G-06 | Keep generated examples clearly labeled as educational assets, not real phone captures. |
| G-07 | Preserve the no-upload, documentation-only first public experience. |
| G-08 | Keep lessons accessible through learner-facing Markdown, meaningful alt text, readable annotation labels, and text explanations. |
| G-09 | Keep professional-camera support and real-phone device-behavior samples out of this slice unless a lesson explicitly needs a caveat. |
| G-10 | Make the completed V1 lesson set suitable for later rendering by a static site or app without requiring that site or app now. |

## Non-goals

| ID | Non-goal |
|---|---|
| NG-01 | Build a mobile app, web app, static site, or custom lesson renderer. |
| NG-02 | Add user photo uploads, AI critique, face analysis, private photo storage, or public photo submissions. |
| NG-03 | Store real phone sample photos in this slice. |
| NG-04 | Teach exact camera physics such as HDR artifacts, sensor noise, portrait-mode edge errors, optical bokeh, night-mode limits, RAW recovery, or true lens flare behavior using generated images. |
| NG-05 | Add professional-camera, manual exposure, RAW, flash, or studio-lighting modules. |
| NG-06 | Turn OpenPhotoCoach into a generated-image gallery or inspiration feed. |
| NG-07 | Create operational translations. |
| NG-08 | Change project licensing, repository governance, or merge policy. |
| NG-09 | Replace the existing first three lessons unless small consistency edits are needed. |

## Vision fit

fits the current vision

The current `VISION.md` defines OpenPhotoCoach as a phone-first learning product centered on photographic judgment.
It commits to a repeatable loop of concept, examples, visual explanation, phone action, practice drill, self-check rubric, and common mistakes.

This proposal fits that vision by completing the V1 lesson set around visual judgment and phone-first practice.
It keeps generated images as instructional assets, uses annotations to make decisions legible, avoids upload-based critique, and does not shift the project toward gear, social, editing, or professional-production depth.

## Context

The accepted bootstrap proposal established OpenPhotoCoach as a documentation-only, phone-first learning repository.
It also established that generated teaching images can be stored directly in Git when they are metadata-backed, reviewed, labeled, accessible, and below the project-defined asset size limit.

The current V1 curriculum contains ten lessons:

| Lesson ID | Title | Current state |
|---|---|---|
| 001 | Clean Lens, Focus, and Exposure | Complete starter lesson. |
| 002 | Rule of Thirds | Complete starter lesson. |
| 003 | Center Composition and Symmetry | Complete starter lesson. |
| 004 | Leading Lines | Draft shell. |
| 005 | Foreground Depth | Draft shell. |
| 006 | Framing Within a Frame | Draft shell. |
| 007 | Negative Space | Draft shell. |
| 008 | Light Direction: Front, Side, Backlight | Draft shell. |
| 009 | Golden Hour vs. Harsh Light | Draft shell. |
| 010 | Background Cleanup and Lens Choice | Draft shell. |

Recent learner-experience work showed that abstract SVG diagrams were less clear than annotations layered over the actual generated lesson images.
The current best practice is to use `imagegen` for the photographic scene and deterministic PNG overlays for teaching marks such as guide lines, subject boxes, distraction markers, and short labels.

## Initial intent preservation

| Initial user goal | Proposal treatment | Where recorded |
|---|---|---|
| Complete the V1 learner lesson set. | in scope | Goals, Recommended Direction |
| Expand lessons 4-10. | in scope | Problem, Context, Scope Budget |
| Use high-quality generated examples. | in scope | Goals, Architecture Impact, Risks and Mitigations |
| Add annotated PNG explanations. | in scope | Goals, Recommended Direction, Architecture Impact |
| Include phone actions. | in scope | Goals, Expected Behavior Changes |
| Include practice drills. | in scope | Goals, Expected Behavior Changes |
| Include self-check rubrics. | in scope | Goals, Expected Behavior Changes |
| Include common mistakes. | in scope | Goals, Expected Behavior Changes |
| Generate a proposal according to best practices. | in scope | Status, Readiness, Next Artifacts |

## Scope budget

| Work item | Treatment | Reason |
|---|---|---|
| Learner-facing Markdown pages for lessons 4-10 | core to this proposal | Learners need a clear path through the full V1 curriculum. |
| Content-model lesson files for lessons 4-10 | core to this proposal | The contributor-facing source should stay aligned with learner-facing pages. |
| High-quality generated before/after images | core to this proposal | Controlled visual comparison is the main teaching mechanism. |
| Annotated PNG explanations | core to this proposal | Reference lines and markers make the visual decision legible. |
| Prompt files and asset metadata | core to this proposal | Generated media needs traceability, review status, provenance, license notes, and alt text. |
| Rubrics, drills, phone actions, and common mistakes | core to this proposal | These turn examples into transferable practice. |
| Small consistency edits to lessons 1-3 | same-slice dependency | Existing starter lessons may need wording or style alignment with the completed V1 set. |
| Validation updates for completed V1 lesson coverage | first-slice candidate | Current validators may need stronger proof that lessons 4-10 are complete, not only schema-valid. |
| Static site or app rendering | separate implementation slice | Rendering can follow after the content set proves stable. |
| User photo upload or AI critique | out of scope | The current vision and bootstrap direction keep core learning no-upload. |
| Real phone sample library | separate proposal | Real samples require consent, storage, metadata, and privacy decisions. |
| Professional-camera modules | deferable follow-up | They should translate the same visual concepts later, not define V1 completion. |
| Translations | deferable follow-up | The schema remains translation-ready, but translations are not operational in this slice. |

## Options Considered

| Option | Description | Strengths | Weaknesses | Decision |
|---|---|---|---|---|
| O-00 | Stop after the first three lessons for now | Lowest effort; avoids more generated-asset review. | Leaves V1 incomplete and does not prove the broader curriculum loop. | Rejected because the next useful step is completing V1 learner value. |
| O-01 | Finish lessons 4-10 as text-only lessons | Faster than image generation; easier to review. | Undercuts the product's visual-coaching mechanism and is less useful for visual learners. | Rejected as too weak for OpenPhotoCoach. |
| O-02 | Generate image pairs for lessons 4-10 without annotations | Produces attractive examples quickly. | Learners may not know where to look or what changed; risks becoming a gallery. | Rejected because recent feedback showed annotation clarity matters. |
| O-03 | Complete lessons 4-10 with generated examples, annotated PNGs, phone actions, drills, rubrics, and mistakes | Best fit for the vision; completes the learner loop; proves the content model. | Requires careful prompts, asset metadata, image review, and validation. | Recommended. |
| O-04 | Build a static site before expanding lesson content | Could improve navigation and presentation. | Moves attention to rendering before the lesson set is complete. | Deferred until content is stronger. |
| O-05 | Add AI critique or upload-based practice before finishing V1 content | More personalized and interactive. | Adds privacy, consent, storage, safety, and accuracy risks too early. | Rejected for this slice. |

## Recommended Direction

Adopt Option O-03.
Complete lessons 4-10 as full learner-facing lessons using the same loop proven by the first three lessons:

```text
Concept -> Weak example -> Improved example -> Annotated explanation -> Phone action -> Practice drill -> Self-check rubric -> Common mistakes
```

Each lesson should use high-quality generated image pairs for controlled comparison.
The generated images should contain no text, arrows, labels, watermarks, camera UI, or fake phone frame.
Teaching marks should be added as deterministic annotated PNG overlays after image generation.

The seven target lessons are:

| Lesson ID | Lesson | Primary teaching decision |
|---|---|---|
| 004 | Leading Lines | Move until scene lines guide attention to the subject. |
| 005 | Foreground Depth | Include a foreground layer without letting it block the subject. |
| 006 | Framing Within a Frame | Use doors, windows, branches, shelves, or shadows to contain attention. |
| 007 | Negative Space | Use empty space deliberately so the subject feels clearer, not lost. |
| 008 | Light Direction | Compare front, side, and backlight as subject-emphasis choices. |
| 009 | Golden Hour vs. Harsh Light | Choose softer light or adapt harsh light rather than treating time of day as magic. |
| 010 | Background Cleanup and Lens Choice | Move position or choose a phone lens to reduce background distraction. |

Light-related generated examples should teach broad visual judgment, not exact computational camera behavior.
Where a topic touches device-dependent behavior, the lesson should use a caveat and avoid claiming generated images prove real phone physics.
Lessons 008 and 009 may use generated examples to teach the visible effect of light direction and time of day, but claims about HDR, sensor noise, night mode, lens flare, portrait blur, exposure stacking, or other exact phone processing behavior should be deferred to a later real-phone sample proposal.

The initiative should remain one V1 completion proposal and one V1 completion spec, but execution and review should happen in topic batches:

| Batch | Lessons | Review focus |
|---|---|---|
| Batch A: composition structure | 004 Leading Lines, 005 Foreground Depth, 006 Framing Within a Frame, 007 Negative Space | Composition patterns, single-variable comparisons, annotation consistency. |
| Batch B: light judgment | 008 Light Direction, 009 Golden Hour vs. Harsh Light | Light-direction clarity and caveats around generated media and device behavior. |
| Batch C: cleanup and lens choice | 010 Background Cleanup and Lens Choice, plus lessons 1-3 consistency pass | Background distraction, lens-choice explanation, and V1-wide style consistency. |

Every completed lesson should include weak and improved generated base examples.
Each lesson should include at least one annotated PNG, usually the improved example.
Weak examples should be annotated only when the failure mode is subtle, when the learner needs diagnostic practice, or when comparing both states is central to the lesson.

Each weak/improved image pair should change one primary instructional variable.
Secondary differences are acceptable only when they do not obscure the lesson.

The downstream spec should define a complete lesson contract.
The proposal should close when scope and decisions are accepted; it should not remain open until all ten learner pages are implemented.

Suggested completion contract for the spec:

| Required element | Completion signal |
|---|---|
| Learner-facing Markdown page | Exists and follows the standard lesson structure. |
| Content-model lesson files | Exist and use the same stable lesson ID. |
| Weak generated example | Exists, or a justified exception is recorded. |
| Improved generated example | Exists. |
| Annotated PNG | At least one exists and is linked from the learner page. |
| Prompt files | Stored beside lesson content and referenced by asset metadata. |
| Asset manifest entries | Include source type, prompt reference, review status, label, license note, alt text, and lesson reference. |
| Phone action | Concrete and feasible on common phones. |
| Practice drill | Can be done without upload, account, paid gear, or app runtime. |
| Self-check rubric | Lets learners evaluate their private photo. |
| Common mistakes | Names likely errors and practical corrections. |
| Device-behavior caveat | Present when generated examples touch device-dependent behavior. |
| Scope compliance | No upload, backend, app runtime, real-photo sample library, or professional-camera module. |

The standard annotation style should use semantic marks:

| Annotation purpose | Visual convention | Text-equivalent requirement |
|---|---|---|
| Subject or focal area | Yellow box, outline, or marker with a short label | Explain why this is the intended focal point. |
| Guide lines or composition structure | Blue solid or dashed lines/arrows | Explain where the viewer's eye should travel. |
| Distractions or problems | Red circle, bracket, box, or warning marker | Name the distraction and why it competes with the subject. |
| Light direction | Labeled arrow for front light, side light, or backlight | Explain what the light does to texture, shadow, separation, or subject emphasis. |
| Foreground, midground, background | Numbered layer tags or simple layer labels | Explain the depth relationship. |
| Frame within frame | Boundary outline around the environmental frame | Explain how the frame contains attention. |
| Negative space | Subtle dashed region or bracket | Explain why the space supports the subject. |
| Crop or edge issue | Edge bracket or warning marker | Explain what should be removed or protected at the edge. |

Annotations should usually have one to three teaching marks.
They should use short labels, be mobile-readable, avoid color-only meaning, and place longer explanations in Markdown and manifest text equivalents.

Generated examples should become publishable only after two review gates:

| Gate | Reviewer focus | Required outcome |
|---|---|---|
| Photography and teaching review | Teaching clarity, single-variable comparison, distracting artifacts, and no false camera-physics claims. | Approve for instructional use, request regeneration, or mark unsuitable. |
| Accessibility and provenance review | Source type, prompt reference, metadata, alt text, text equivalent, generated label, license note, and annotation readability. | Approve for instructional use, request metadata/text fixes, or block publication. |

For V1, one maintainer may perform both reviews if necessary.
The review record should still keep the teaching review and accessibility/provenance review separate so the project can later require separate reviewers.

## Expected Behavior Changes

For learners:

- Learners can complete the full V1 phone foundations curriculum instead of stopping after three lessons.
- Learners can compare weak and improved examples for each remaining concept.
- Learners can use annotated PNGs to see the reference lines, subject markers, empty space, depth layers, light direction, or distractions that matter.
- Learners can leave each lesson with a concrete phone action and a short practice drill.
- Learners can self-check their own private photos without uploading them.

For contributors:

- Contributors can follow a stronger pattern for adding complete lessons.
- Reviewers can check prompt files, generated assets, annotated PNGs, metadata, alt text, rubrics, and learner-facing text together.
- Maintainers can validate that V1 lessons are complete enough for learner use, not only schema-valid.

For future product work:

- A later site or app can render a complete V1 lesson set.
- A later critique or upload proposal can reuse the same lesson taxonomy and rubric vocabulary if privacy requirements are resolved.

## Architecture Impact

This proposal primarily affects content and asset architecture.
It should not introduce an app runtime, backend, upload flow, authentication, database, or external image-generation automation.

Expected touched areas:

```text
learn/
  004-leading-lines.md
  005-foreground-depth.md
  006-framing-within-a-frame.md
  007-negative-space.md
  008-light-direction.md
  009-golden-hour-harsh-light.md
  010-background-cleanup-lens-choice.md

content/lessons/
  004-leading-lines/
  ...
  010-background-cleanup-lens-choice/

assets/generated/
  004-leading-lines/
  ...
  010-background-cleanup-lens-choice/

assets/overlays/
  004-leading-lines/
  ...
  010-background-cleanup-lens-choice/

assets/manifests/assets.yaml
scripts/
  optional validation strengthening for V1 lesson completeness
```

The generated-asset data flow should remain:

```text
Teaching need
  -> structured prompt
  -> high-quality generated base image
  -> human review
  -> deterministic annotated PNG
  -> asset metadata and alt text
  -> lesson reference
  -> validation
```

## Testing and Verification Strategy

Likely verification should include:

| Area | Strategy |
|---|---|
| Lesson completeness | Validate required files and fields for lessons 4-10, including concept, examples, visual explanation, phone action, drill, rubric, and common mistakes. |
| Generated assets | Check every generated image has prompt reference, provenance notes, generated educational label, license notes, review status, alt text, and lesson references. |
| Annotated PNGs | Check every completed lesson references an annotated PNG with manifest metadata, alt text, and text equivalent. |
| Accessibility | Check meaningful alt text and text explanations for image-heavy content. |
| Link integrity | Check learner-facing Markdown links to generated images, overlays, and related pages. |
| Repository size | Keep generated assets below the current project asset-size limit. |
| Scope boundaries | Check no upload, critique, real-photo sample, app, backend, or professional-camera surfaces are introduced. |
| Manual review | Review each generated image pair through separate photography/teaching and accessibility/provenance gates. |
| V1 completion | Require all ten learner pages and required assets before the implementation slice is considered complete, not before proposal closure. |

The existing aggregate validation command should remain the broad smoke test:

```sh
python scripts/validate_all.py
```

## Rollout and Rollback

Rollout:

- Draft and review one or a small group of lessons before expanding all seven if quality issues appear.
- Generate base images with stored prompts and negative constraints.
- Add annotations only after base images are accepted for lesson clarity.
- Update learner-facing pages, content-model files, asset manifest entries, and validation together.
- Keep all new generated examples marked `needs-review` until photography and accessibility review are complete.

Rollback:

- Remove or replace individual generated assets that are confusing, artifact-heavy, or too polished to feel reproducible.
- Revert an individual lesson to draft shell status if its image pair or annotation does not explain the concept.
- Remove a lesson from learner-facing navigation while keeping contributor-facing draft files if it is not ready.
- Roll back validation tightening if it blocks unrelated contributor work before the lesson completion spec is settled.

## Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Generated images look attractive but do not teach the intended visual decision. | Learners browse instead of improving. | Require one lesson variable per image pair and reviewer notes for the teaching point. |
| Annotations become visually noisy. | Learners cannot tell what matters. | Limit each annotated PNG to the most important 1-3 teaching marks and keep longer explanation in Markdown. |
| Light lessons imply exact phone camera behavior. | Learners may misunderstand computational photography or camera physics. | Teach broad visual judgment and include caveats where real device behavior matters. |
| Asset volume grows the repository too quickly. | Clones become slower and review becomes harder. | Use the current 10 MB per-file limit, avoid unnecessary variants, and keep only selected final assets. |
| Lesson 4-10 style drifts from lessons 1-3. | V1 feels inconsistent. | Use the established learner page structure and annotation conventions. |
| Prompts and assets drift apart. | Generated examples become hard to audit. | Store final prompts beside lesson content and reference them from the asset manifest. |
| Accessibility is added after the fact. | Image-heavy lessons become harder to use. | Require alt text and text equivalents when each image or overlay is added. |
| Review workload is high. | Lesson completion stalls. | Review in small batches by lesson category, starting with composition lessons before light lessons if needed. |

## Open Questions

| ID | Question | Why it matters | Suggested default |
|---|---|---|---|
| OQ-01 | Should lessons 4-10 be completed in one implementation slice or grouped by topic? | Affects review size and image-generation workload. | Resolved: keep one V1 completion initiative, but execute and review in topic batches: 004-007, 008-009, then 010 plus a consistency pass. |
| OQ-02 | Should every lesson include both weak and improved annotated images, or only one annotated image? | Affects asset count and learner clarity. | Resolved: require weak and improved base examples; require at least one annotated PNG, usually the improved image; annotate weak examples only when diagnosis needs it. |
| OQ-03 | What exact annotation style should be standardized? | Consistency affects readability and future contributor workflow. | Resolved: standardize semantic marks for subject, guides, distractions, light direction, depth layers, framing, negative space, and edge issues, with text equivalents and no color-only meaning. |
| OQ-04 | How much manual review is enough before marking generated examples publishable? | Review quality affects trust. | Resolved: require photography/teaching review and accessibility/provenance review before generated examples are approved for instructional use. |
| OQ-05 | Should validation require all ten V1 learner pages before this proposal closes? | Determines whether V1 completion is enforced by tooling. | Resolved: no for proposal closure; yes for V1 implementation completion through the downstream spec and test spec. |

## Decision Log

| Date | Decision | Reason | Alternatives rejected or deferred |
|---|---|---|---|
| 2026-07-09 | Propose completing lessons 4-10 before app or site work. | The project needs a complete learner curriculum before investing in rendering surfaces. | Static site and app-first work are deferred. |
| 2026-07-09 | Recommend high-quality generated examples with deterministic annotated PNG overlays. | Recent learner clarity work showed image-based annotations are clearer than abstract diagrams. | Text-only lessons and unannotated image pairs are rejected. |
| 2026-07-09 | Keep the slice documentation-only and no-upload. | This preserves the current vision and avoids privacy, consent, storage, and critique risks. | User photo upload and AI critique are rejected for this proposal. |
| 2026-07-09 | Treat light lessons as visual-judgment lessons, not camera-physics proof. | Generated images can teach broad light direction but not exact phone processing behavior. | Real device-behavior claims are rejected without real phone samples. |
| 2026-07-09 | Execute one V1 completion initiative in three topic batches. | This keeps the spec coherent while making review and image generation manageable. | Seven separate proposals and one large unreviewed implementation batch are rejected. |
| 2026-07-09 | Do not make proposal closure depend on implementation completion. | Proposal artifacts decide direction; the spec and test spec should define completion gates. | Requiring all ten learner pages before proposal closure is rejected. |

## Next Artifacts

| Artifact | Purpose |
|---|---|
| `specs/complete-v1-learner-lessons.md` | Define the observable completion contract for lessons 4-10. |
| `specs/complete-v1-learner-lessons.test.md` | Map lesson completion, asset metadata, annotation, accessibility, and scope-boundary requirements to tests. |
| Architecture note, if needed | Record any changes to content or asset flow if validation or annotation generation changes materially. |
| Execution plan | Sequence lesson completion and validation work after proposal and spec review. |

## Follow-on Artifacts

None yet

## Readiness

Accepted and ready for specification.

This proposal may now feed `specs/complete-v1-learner-lessons.md` and `specs/complete-v1-learner-lessons.test.md`.
It is not implementation-ready until a spec and test plan define the exact acceptance criteria for lessons 4-10.
