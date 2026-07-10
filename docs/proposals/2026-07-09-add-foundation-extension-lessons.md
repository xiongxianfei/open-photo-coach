# Proposal: Add Foundation-Extension Lessons

**Proposal path:** `docs/proposals/2026-07-09-add-foundation-extension-lessons.md`
**Date:** 2026-07-09
**Status:** accepted
**Decision type:** curriculum expansion, learner experience, documentation quality, generated-asset workflow

## Status

accepted

This proposal records the accepted direction for adding seven foundation-extension lessons to OpenPhotoCoach after the ten core phone-photography foundation lessons.

It has incorporated proposal-review amendments and owner acceptance.

It is ready for specification.

It is not ready for implementation planning, image-generation work, branch work, or release.

## Problem

OpenPhotoCoach now has a phone-first vision and a ten-lesson core foundation curriculum.

The current core set covers important foundations: phone readiness, focus, exposure, rule of thirds, center composition, symmetry, leading lines, foreground depth, framing, negative space, light direction, golden hour versus harsh light, background cleanup, and phone lens choice.

That is a strong V1 foundation, but it does not yet cover several recurring skills that determine whether learners can transfer composition and lighting ideas into everyday scenes.

The missing foundation areas are:

- camera position and perspective;
- shot sizes and visual storytelling;
- subject selection and visual hierarchy;
- timing, gesture, and the moment;
- motion choices;
- basic editing judgment;
- color, contrast, texture, and pattern.

Without these extensions, learners can understand several named composition techniques but may still struggle to decide what to photograph, where to stand, when to press the shutter, how many frames to capture, how to handle movement, and how to finish a photo with restrained editing.

The next problem is not website delivery, upload-based critique, or professional-camera depth.

The next problem is improving the quality, breadth, and depth of the learning documents while preserving the documentation-only, no-upload, phone-first curriculum model.

## Goals

| ID | Goal |
|---|---|
| G-01 | Add seven foundation-extension lessons that broaden the core curriculum without changing the phone-first product center. |
| G-02 | Teach practical decisions that are not fully covered by the first ten lessons: perspective, shot size, subject hierarchy, timing, motion, editing judgment, and visual design elements. |
| G-03 | Use the established OpenPhotoCoach lesson loop: concept, weak example, improved example, annotated explanation, phone action, practice drill, self-check rubric, and common mistakes. |
| G-04 | Add diagnostic questions, reshoot guidance, related-lesson links, and rule-breaking guidance so each extension lesson has more depth than a short tip. |
| G-05 | Use generated teaching examples where controlled comparisons clarify the concept. |
| G-06 | Add caveats or defer real-device claims where topics depend on real phone behavior, especially motion, editing artifacts, digital processing, and low-light behavior. |
| G-07 | Keep generated examples labeled as educational assets, with prompts, metadata, alt text, text equivalents, review status, and provenance notes. |
| G-08 | Preserve the no-upload, documentation-only learner experience. |
| G-09 | Keep the lessons useful directly from Markdown without requiring a website, app, account, upload flow, or custom renderer. |
| G-10 | Update curriculum navigation so learners can distinguish core foundations from foundation extensions. |

## Non-goals

| ID | Non-goal |
|---|---|
| NG-01 | Build a website, mobile app, static site, custom renderer, backend, account system, or learning dashboard. |
| NG-02 | Add user photo uploads, AI critique, face analysis, public submissions, private photo storage, or learner-photo review. |
| NG-03 | Create a real-phone sample library in this slice. |
| NG-04 | Teach exact device behavior such as HDR artifacts, portrait-mode edge failures, rolling shutter, sensor noise, night-mode stacking, lens flare physics, or RAW recovery using generated images. |
| NG-05 | Add professional-camera, manual exposure, RAW, flash, studio-lighting, lens-buying, or camera-system lessons. |
| NG-06 | Turn the curriculum into an editing app, preset library, style pack, social challenge feed, contest platform, or generated-image gallery. |
| NG-07 | Create operational translations. |
| NG-08 | Change project licensing, governance, repository policy, or contribution policy. |
| NG-09 | Replace the existing ten lessons, except for small navigation, style, or cross-link consistency edits. |
| NG-10 | Add genre-specific use-case guides such as portraits, food, travel, street, landscapes, night scenes, pets, products, or architecture in this proposal. |

## Vision fit

fits the current vision

The current `VISION.md` defines OpenPhotoCoach as a phone-first photography learning product centered on visual judgment.

It commits to helping learners recognize what a photo is about, see why it works or fails, and make better choices in real scenes.

It also commits to a repeatable learning loop using examples, visual explanation, phone action, practice drills, self-check rubrics, and common mistakes.

This proposal fits the vision by extending the curriculum toward practical visual decisions that learners repeatedly face before, during, and after capture.

It preserves generated images as instructional assets, uses annotations and exercises to make concepts legible, avoids upload-based critique, and does not shift the project toward gear, social features, automated editing, or professional production training.

## Context

The current OpenPhotoCoach curriculum has ten core foundation lessons:

| Lesson ID | Title | Role |
|---|---|---|
| 001 | Clean Lens, Focus, and Exposure | Phone readiness and basic capture control. |
| 002 | Rule of Thirds | Basic subject and horizon placement. |
| 003 | Center Composition and Symmetry | Intentional centering, order, stillness, and balance. |
| 004 | Leading Lines | Eye movement through scene structure. |
| 005 | Foreground Depth | Foreground, midground, and background layering. |
| 006 | Framing Within a Frame | Environmental containment of attention. |
| 007 | Negative Space | Deliberate emptiness, scale, and mood. |
| 008 | Light Direction | Front, side, and backlight as subject-emphasis choices. |
| 009 | Golden Hour vs. Harsh Light | Soft-light preference and harsh-light adaptation. |
| 010 | Background Cleanup and Lens Choice | Background simplification through position and phone lens choice. |

Recent curriculum review concluded that these lessons form a strong V1 core but do not cover all key photography techniques.

The recommended next expansion was seven foundation-extension lessons:

```text
011 Perspective and Camera Position
012 Shot Sizes and Visual Storytelling
013 Subject Selection and Visual Hierarchy
014 Timing, Gesture, and the Moment
015 Motion: Freeze, Blur, Burst, and Pan
016 Editing Basics for Phone Photos
017 Color, Contrast, Texture, and Pattern
```

The existing proposal for completing V1 lessons established the preferred teaching loop and asset discipline.

The foundation-extension lessons should reuse that pattern rather than creating a separate curriculum style.

## Initial intent preservation

| Initial user goal | Proposal treatment | Where recorded |
|---|---|---|
| Generate a proposal. | in scope | Status, Readiness, Next Artifacts |
| Add seven foundation-extension lessons. | in scope | Problem, Goals, Recommended Direction |
| Follow best practices. | in scope | Goals, Scope Budget, Testing and Verification Strategy, Risks and Mitigations |
| Improve learning-document quality, breadth, and depth. | in scope | Problem, Goals, Recommended Direction |
| Keep focus on documents rather than website work. | in scope | Non-goals, Architecture Impact, Expected Behavior Changes |
| Preserve phone-first learning. | in scope | Vision Fit, Goals, Recommended Direction |
| Continue using generated teaching assets appropriately. | in scope | Goals, Architecture Impact, Risks and Mitigations |
| Avoid misleading real-device claims. | in scope | Non-goals, Recommended Direction, Risks and Mitigations |

## Scope budget

| Work item | Treatment | Reason |
|---|---|---|
| Learner-facing Markdown files for lessons 011-017 | core to this proposal | The requested change is a learning-document expansion. |
| Content-model files for lessons 011-017 | core to this proposal | The structured source should stay aligned with learner-facing lessons. |
| Curriculum navigation updates | core to this proposal | Learners need to understand core foundations versus foundation extensions. |
| Diagnostic questions and reshoot guidance | core to this proposal | These turn lessons from tips into coaching documents. |
| Self-check rubrics, practice drills, and common mistakes | core to this proposal | These preserve the OpenPhotoCoach learning loop. |
| Generated example prompts and selected assets | first-slice candidate | Some lessons benefit from controlled images, but not every topic needs the same asset weight. |
| Annotated PNG overlays | first-slice candidate | Useful where visual structure needs explicit marking. |
| Asset manifest and alt-text updates | same-slice dependency | Generated or annotated assets need traceability and accessibility. |
| README or `learn/README.md` curriculum map update | same-slice dependency | The expanded lesson set should remain navigable without a website. |
| Validation updates for lessons 011-017 | first-slice candidate | Validators may need to recognize the new lesson range and expected sections. |
| Real phone sample library | separate proposal | Real samples require consent, metadata, storage, and device-behavior review. |
| Website or app rendering | out of scope | The current direction is to improve learning documents first. |
| User upload or AI critique | out of scope | Uploads require privacy, consent, storage, safety, and accuracy decisions. |
| Professional-camera modules | deferable follow-up | They should translate the same visual concepts later, not define this slice. |
| Genre-specific use-case guides | deferable follow-up | These should follow after foundation extensions are stable. |
| Translations | deferable follow-up | The content model can remain translation-ready, but translations are not operational here. |

## Options Considered

| Option | Description | Strengths | Weaknesses | Decision |
|---|---|---|---|---|
| O-00 | Stop after the ten core lessons | Lowest effort; avoids more content and asset review. | Leaves important learner gaps around viewpoint, storytelling, subject choice, timing, motion, editing, and visual design. | Rejected because the curriculum remains incomplete for practical phone shooting. |
| O-01 | Add seven short text-only tip pages | Fast and lightweight. | Risks creating shallow advice and weakening the established coaching loop. | Rejected as too thin for foundation-extension lessons. |
| O-02 | Add genre-specific use-case guides next | Directly useful for portraits, food, travel, street, landscapes, and products. | Use-case guides combine concepts that learners may not yet understand; this can create brittle advice. | Deferred until foundation extensions are stable. |
| O-03 | Add seven full foundation-extension lessons using the established lesson loop, with selective generated examples and annotations | Best fit for the vision; improves breadth and depth while preserving the document-first curriculum. | Requires careful scope control, review, and validation. | Recommended. |
| O-04 | Add upload-based learner review before new documents | Could personalize learning and gather evidence of improvement. | Adds privacy, consent, storage, safety, and accuracy risks too early. | Rejected for this proposal. |
| O-05 | Build a website or app before expanding the documents | Could improve navigation and presentation. | Moves attention to rendering before the curriculum is deep enough. | Rejected for this proposal. |
| O-06 | Add professional-camera lessons next | Broadens audience and technical depth. | Shifts attention away from phone-first visual judgment and risks gear-first framing. | Deferred. |

## Recommended Direction

Adopt Option O-03.

Add seven foundation-extension lessons as a second layer after the ten core foundation lessons.

Lessons 011-017 should be treated as V1.1 Foundation Extensions.

Lessons 001-010 remain the V1 Core Foundations.

The new layer should broaden the curriculum while staying document-first, no-upload, and phone-first.

Each lesson should follow the established learning pattern:

```text
Concept -> Weak example -> Improved example -> Annotated explanation -> Phone action -> Practice drill -> Self-check rubric -> Common mistakes
```

Each lesson should also add depth through:

```text
Diagnostic questions -> Reshoot guidance -> Related lessons -> When to break the rule
```

The proposed lesson set is:

| Lesson ID | Proposed file | Lesson title | Primary teaching decision |
|---|---|---|---|
| 011 | `learn/011-perspective-camera-position.md` | Perspective and Camera Position | Move the phone higher, lower, closer, farther, left, or right to change visual relationships before changing settings or cropping. |
| 012 | `learn/012-shot-sizes-storytelling.md` | Shot Sizes and Visual Storytelling | Choose wide, medium, close-up, and detail shots based on what the viewer needs to understand or feel. |
| 013 | `learn/013-subject-selection-visual-hierarchy.md` | Subject Selection and Visual Hierarchy | Decide what the photo is about and arrange supporting elements so the main subject is clear. |
| 014 | `learn/014-timing-gesture-moment.md` | Timing, Gesture, and the Moment | Wait for gesture, expression, alignment, light, or movement to create a stronger frame. |
| 015 | `learn/015-motion-freeze-blur-burst-pan.md` | Motion: Freeze, Blur, Burst, and Pan | Decide whether to freeze movement, show movement, follow movement, or avoid blur. |
| 016 | `learn/016-editing-basics-phone-photos.md` | Editing Basics for Phone Photos: Clarify, Don't Rescue | Use simple edits to clarify the subject and mood without turning editing into the main value. |
| 017 | `learn/017-color-contrast-texture-pattern.md` | Color, Contrast, Texture, and Pattern | Use color, tonal contrast, repetition, texture, and pattern to strengthen subject separation and mood. |

### Lesson-specific guidance

| Lesson | Recommended teaching emphasis | Generated-asset guidance |
|---|---|---|
| 011 Perspective and Camera Position | Emphasize moving the phone, changing height, and changing distance before cropping. | Generated before/after examples are expected for low angle, high angle, and eye-level comparison. |
| 012 Shot Sizes and Visual Storytelling | Teach wide, medium, close-up, and detail frames as a sequence, not only as crops. | A generated controlled four-shot sequence is expected. |
| 013 Subject Selection and Visual Hierarchy | Teach subject clarity, supporting elements, competing elements, and visual priority. | Generated weak/improved examples are expected for cluttered versus clear hierarchy. |
| 014 Timing, Gesture, and the Moment | Teach waiting, anticipating, burst use, and watching edges and background alignment. | Generated examples are optional and selective; the lesson should state that real timing requires real practice. |
| 015 Motion | Teach phone-practical choices: hold steady, use burst, pan intentionally, avoid low-light motion blur when needed. | Generated examples are optional with caveats and may illustrate freeze versus blur conceptually; exact phone behavior should be deferred to real samples. |
| 016 Editing Basics: Clarify, Don't Rescue | Teach crop, straighten, exposure, highlights, shadows, contrast, white balance, and restraint. | Generated or synthetic before/after examples are optional with caveats; the lesson should not become a preset or editing-app guide. |
| 017 Color, Contrast, Texture, and Pattern | Teach visual design elements as tools for emphasis and mood. | Generated examples are expected for controlled comparisons of color contrast, tonal contrast, pattern, and texture. |

Every extension lesson should include concrete visual examples, but a visual example does not always need to be a generated image pair.

Acceptable example formats include generated weak/improved image pairs, generated sequences, annotated generated images, text-based scene comparisons, practice-driven comparisons the learner creates, or later real-phone samples when device behavior matters.

Generated pairs should have captions, meaningful alt text, text equivalents, and Markdown explanations.

Annotated PNGs should be used only where they clarify the primary visual decision.

Annotations are especially useful when the lesson depends on structure, direction, lines, layers, subject priority, or multiple competing points of attention.

Motion and editing lessons should teach practical visual judgment and phone-safe habits while clearly avoiding exact claims about phone processing.

Device-specific behavior for motion, low light, HDR, sharpening, color, noise, and computational processing should be handled later with real phone samples and documented metadata.

The root `README.md` should summarize the project and link to the learning path.

`learn/README.md` should be the canonical curriculum map, split into Core Foundations and Foundation Extensions.

Proposal closure should not require all seven lessons to be implemented.

The downstream spec, test plan, implementation validation, and release-readiness work should require all seven extension lessons before the foundation-extension implementation is considered complete.

Use-case guides should be a follow-up layer after lessons 011-017 stabilize.

This proposal should not include portraits, food, travel, street, landscapes, architecture, pets, products, or night-scene guides.

### Foundation-extension completion contract

The downstream spec should refine a complete extension lesson contract.

At proposal level, a complete extension lesson should include:

| Required element | Purpose |
|---|---|
| Stable lesson ID and title | Keeps navigation and validation reliable. |
| Primary teaching decision | Prevents vague advice. |
| Concept explanation | Makes the idea understandable. |
| Weak and improved example | Preserves the coaching comparison. |
| Visual explanation | Shows what changed. |
| Phone action | Transfers the concept to real shooting. |
| Practice drill | Makes the learner act. |
| Self-check rubric | Supports no-upload evaluation. |
| Diagnostic questions | Helps learners identify problems. |
| Reshoot guidance | Tells learners what to change next. |
| Common mistakes | Teaches failure modes. |
| Related lessons | Connects the curriculum. |
| When to break the rule | Prevents rigid formulaic advice. |
| Generated-media label, if applicable | Keeps provenance honest. |
| Alt text and text equivalent | Keeps image-heavy lessons accessible. |
| Device-behavior caveat, if applicable | Prevents misleading phone-camera claims. |

## Expected Behavior Changes

For learners:

- Learners can continue beyond the ten core lessons into practical skills that connect composition to real shooting decisions.
- Learners can diagnose unclear subject, weak viewpoint, missing story context, poor timing, motion problems, excessive editing, or weak color/contrast choices.
- Learners can practice each extension skill with a phone without uploading photos or using a website.
- Learners can connect the extension lessons back to earlier lessons such as rule of thirds, leading lines, foreground depth, light direction, and background cleanup.

For contributors:

- Contributors can follow a more complete lesson pattern that includes diagnostics, reshoot guidance, related lessons, and rule-breaking guidance.
- Reviewers can distinguish visual-concept examples from device-behavior claims.
- Maintainers can validate the expanded lesson set as a curriculum layer rather than a loose list of tips.

For future product work:

- Later use-case guides can reference lessons 011-017 as reusable foundations.
- A later real-phone sample proposal can target the device-dependent parts of motion, editing, HDR, low light, and computational photography.
- A later website or app can render the content after the document curriculum is stronger.

## Architecture Impact

This proposal primarily affects content and asset architecture.

It should not introduce an app runtime, backend, upload flow, authentication, database, website, custom renderer, or external image-generation automation.

Expected touched areas:

```text
learn/
  011-perspective-camera-position.md
  012-shot-sizes-storytelling.md
  013-subject-selection-visual-hierarchy.md
  014-timing-gesture-moment.md
  015-motion-freeze-blur-burst-pan.md
  016-editing-basics-phone-photos.md
  017-color-contrast-texture-pattern.md

learn/README.md
  optional curriculum map update

content/lessons/
  011-perspective-camera-position/
  012-shot-sizes-storytelling/
  013-subject-selection-visual-hierarchy/
  014-timing-gesture-moment/
  015-motion-freeze-blur-burst-pan/
  016-editing-basics-phone-photos/
  017-color-contrast-texture-pattern/

assets/generated/
  optional lesson-specific selected examples

assets/overlays/
  optional deterministic annotations for selected examples

assets/manifests/assets.yaml
  entries for any generated or annotated assets

scripts/
  optional validation strengthening for lesson coverage and section completeness
```

The lesson-content flow should remain:

```text
Teaching gap
  -> lesson concept and primary decision
  -> weak/improved example plan
  -> selective generated image prompt, if useful
  -> image review, if generated
  -> annotation overlay, if useful
  -> learner-facing Markdown
  -> content-model lesson metadata
  -> alt text, text equivalent, review status, and manifest reference
  -> validation
```

## Testing and Verification Strategy

Likely verification should include:

| Area | Strategy |
|---|---|
| Lesson coverage | Check learner-facing files and content-model entries for lessons 011-017. |
| Required sections | Check each extension lesson has concept, weak example, improved example, explanation, phone action, drill, rubric, common mistakes, diagnostic questions, reshoot guidance, related lessons, and rule-breaking guidance. |
| Generated assets | Check every generated asset has prompt reference, generated educational label, provenance note, license note, alt text, text equivalent, review status, and lesson reference. |
| Annotation quality | Check annotated examples use sparse, readable teaching marks and include Markdown explanations. |
| Device-behavior boundaries | Check motion and editing lessons avoid unsupported claims about exact phone processing unless backed by real samples in a later proposal. |
| Accessibility | Check meaningful alt text, text equivalents, heading structure, and non-color-only annotations. |
| Link integrity | Check internal links from lessons 011-017 to earlier foundation lessons and README navigation. |
| Scope boundaries | Check no website, upload, AI critique, app runtime, backend, professional-camera module, or real-phone sample library is introduced. |
| Manual review | Review each lesson for teaching clarity, practical phone actions, transfer to real shooting, and consistency with the existing lesson style. |

The aggregate validation command should remain the broad smoke test if it exists:

```sh
python scripts/validate_all.py
```

## Rollout and Rollback

Rollout:

- Review the lesson set as a foundation-extension layer rather than as seven isolated articles.
- Start with text structure and learning goals before committing generated assets.
- Use generated examples only where they clarify the primary teaching decision.
- Add annotations after base examples are accepted for teaching clarity.
- Keep any generated examples in a review status until teaching clarity, artifact quality, labeling, and accessibility are checked.
- Update curriculum navigation only when the lesson set is internally consistent enough for learner use.

Rollback:

- Mark an individual lesson as draft if it does not yet meet the extension-lesson quality bar.
- Remove a lesson from `learn/README.md` navigation while preserving draft content if it needs more review.
- Replace or remove generated assets that are visually attractive but pedagogically unclear.
- Revert validation tightening if it blocks unrelated work before the completion contract is settled.
- Defer motion or editing examples to a real-phone sample proposal if generated examples prove too misleading.

## Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Curriculum sprawl | The project becomes a large collection of uneven tips. | Treat lessons 011-017 as a bounded foundation-extension layer with a shared completion contract. |
| Lessons become too abstract | Learners read concepts but do not know what to do with a phone. | Require concrete phone actions, practice drills, diagnostic questions, and reshoot guidance. |
| Generated examples misrepresent motion or editing behavior | Learners may misunderstand real phone limits. | Use generated images for conceptual comparison only; add caveats and defer exact device behavior to real samples. |
| Editing lesson drifts into presets or automation | The project shifts toward automated editing instead of visual judgment. | Frame editing as clarification through crop, straighten, light, color, and restraint. |
| Shot-size and storytelling lesson becomes too broad | The lesson may turn into general filmmaking or photo essay theory. | Keep the lesson focused on practical phone frames: wide, medium, close-up, detail, and sequence. |
| Timing lesson is hard to illustrate with generated images | Learners may not understand real-world anticipation. | Pair controlled examples with explicit real-world drills and burst-practice exercises. |
| Style drifts from the first ten lessons | The curriculum feels inconsistent. | Reuse the established lesson structure, annotation vocabulary, rubric style, and asset metadata. |
| Asset count grows too quickly | The repository becomes harder to review and clone. | Use selective generated assets and avoid committing unnecessary variants. |
| Accessibility is added after the fact | Image-heavy lessons become less usable. | Add alt text and text equivalents at the same time as images and overlays. |
| Foundation extensions delay use-case guides | Learners may want immediate genre-specific help. | Keep use-case guides as the next follow-up layer after foundation extensions. |

## Open Questions

None.

Proposal review resolved the prior open questions into recorded proposal decisions.

## Decision Log

| Date | Decision | Reason | Alternatives rejected or deferred |
|---|---|---|---|
| 2026-07-09 | Propose seven foundation-extension lessons after the ten core foundation lessons. | The current curriculum is strong but does not yet cover viewpoint, storytelling, subject hierarchy, timing, motion, editing, or visual design elements. | Stopping after the ten core lessons is rejected as incomplete for practical phone shooting. |
| 2026-07-09 | Keep the extension slice documentation-only and no-upload. | The project direction prioritizes learning-document quality before website, app, upload, or critique features. | Website, app, user upload, and AI critique work are rejected for this proposal. |
| 2026-07-09 | Use the established OpenPhotoCoach learning loop for all seven lessons. | Consistency helps learners and contributors understand what counts as a complete lesson. | Short text-only tip pages are rejected as too shallow. |
| 2026-07-09 | Use generated assets selectively rather than automatically. | Some extension topics benefit from controlled visual comparisons, while motion and editing can imply real-device behavior if handled poorly. | Generated-image-only treatment for every topic is rejected. |
| 2026-07-09 | Defer real-phone sample library and use-case guides. | Both are valuable but require separate scope, review, and content decisions. | Real samples and genre guides are deferred follow-ups. |
| 2026-07-09 | Treat lessons 011-017 as V1.1 Foundation Extensions while lessons 001-010 remain V1 Core Foundations. | This keeps the original V1 core coherent while making the next curriculum layer visible and navigable. | Calling the lessons V2 is deferred for larger product shifts; merging them into V1 core is rejected because it blurs the core/extension distinction. |
| 2026-07-09 | Require concrete visual examples in every extension lesson, with generated examples expected for 011, 012, 013, and 017 and optional or caveated for 014, 015, and 016. | This preserves visual coaching while controlling asset volume and avoiding misleading generated-media claims for timing, motion, and editing. | Requiring generated images for every lesson is rejected; text-only lessons are rejected as too weak. |
| 2026-07-09 | Use annotated PNGs only where they clarify the primary visual decision. | Captions, alt text, text equivalents, and Markdown explanations can be enough when the comparison is obvious. | Automatically annotating every generated pair is rejected as unnecessary and potentially noisy. |
| 2026-07-09 | Teach motion and editing as conceptual judgment with explicit device-behavior caveats. | Generated examples are coaching aids, not evidence of exact phone behavior. | Exact phone-processing claims are deferred to a real-phone sample proposal. |
| 2026-07-09 | Keep root `README.md` project-oriented and make `learn/README.md` the canonical curriculum map. | Learners need a clear curriculum split without making the project README compete as a full lesson index. | Duplicating full curriculum maps in both files is rejected. |
| 2026-07-09 | Proposal closure does not require implementing all seven lessons. | Proposal acceptance settles direction; the downstream spec, test plan, implementation validation, and release readiness should enforce completion. | Keeping the proposal open until implementation is rejected as a workflow mismatch. |

## Next Artifacts

| Artifact | Purpose |
|---|---|
| Proposal review | Challenge scope, lesson list, options, risks, and readiness before specification. |
| `docs/specs/add-foundation-extension-lessons.md` | Define the observable completion contract for lessons 011-017. |
| `docs/specs/add-foundation-extension-lessons.test.md` | Map lesson coverage, required sections, asset metadata, accessibility, links, and scope boundaries to tests. |
| `docs/guides/content-style-guide.md` update, if needed | Record diagnostic questions, reshoot guidance, related lessons, and rule-breaking guidance as standard lesson-depth elements. |
| `docs/guides/image-generation-and-review.md` update, if needed | Clarify selective generated-image use for extension topics, especially motion and editing caveats. |
| Execution plan | Sequence lesson authoring, review, and validation after proposal and spec review. |

## Follow-on Artifacts

None yet.

## Readiness

Accepted and ready for specification.

This proposal can feed `docs/specs/add-foundation-extension-lessons.md` and `docs/specs/add-foundation-extension-lessons.test.md`.

It is not ready for implementation planning, image-generation work, branch work, or release.

It is not implementation-ready until the downstream spec and test plan define the exact completion contract, validation checks, generated-asset expectations, accessibility requirements, and scope-boundary tests for lessons 011-017.
