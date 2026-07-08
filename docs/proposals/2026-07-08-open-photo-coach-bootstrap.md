# Proposal: Bootstrap OpenPhotoCoach

**Proposal path:** `docs/proposals/2026-07-08-open-photo-coach-bootstrap.md`
**Date:** 2026-07-08
**Status:** accepted
**Decision type:** bootstrap, product direction, content architecture, generated-asset workflow
**Recommended name:** OpenPhotoCoach

## Status

accepted

This proposal records the accepted direction for creating OpenPhotoCoach as a GitHub project.
It is ready for specification.
It is not yet ready for implementation planning, branch work, or release.

## Problem

Many phone users want to take better photos, but practical photography education is fragmented across short tips, social posts, gear-focused tutorials, and examples that are hard to reproduce.
Learners need a structured way to understand composition, light, focus, exposure, perspective, background control, and editing through phone-specific exercises.

OpenPhotoCoach should use GPT-generated images as controlled teaching examples, but generated images introduce risks if they are treated as real camera evidence, published without review, or presented without clear provenance.
The project therefore needs a GitHub structure that supports curriculum design, prompt versioning, generated image metadata, human review, accessibility, privacy, contributor workflow, and future professional-camera expansion.

## Goals

| ID | Goal |
|---|---|
| G-01 | Create a phone-first photography learning project named OpenPhotoCoach. |
| G-02 | Teach photography through structured lessons, controlled visual examples, and real-world phone practice drills. |
| G-03 | Use GPT-generated images to demonstrate composition and lighting concepts where controlled examples are more useful than opportunistic real photos. |
| G-04 | Pair every teaching example with phone-specific actions, self-check rubrics, and common mistakes. |
| G-05 | Store generated image prompts, asset metadata, review status, and provenance notes alongside lesson content. |
| G-06 | Label AI-generated teaching examples transparently and avoid presenting them as real phone samples or user-submitted photos. |
| G-07 | Keep the repository maintainable by separating content, prompts, assets, overlays, validation scripts, and future app code. |
| G-08 | Support accessible learning through alt text, text explanations, semantic overlays, and mobile-friendly page design. |
| G-09 | Establish privacy and consent boundaries before any user photo upload or critique feature is introduced. |
| G-10 | Design the content model so professional-camera modules can be added later without rewriting the core curriculum. |
| G-11 | Make the project contributor-friendly through README, license files, contribution guidance, issue templates, review checklists, and automated validation. |
| G-12 | Use Apache-2.0 for code and CC BY 4.0 for lesson text, prompts, generated examples, overlays, and any future real photos. |

## Non-goals

| ID | Non-goal |
|---|---|
| NG-01 | Build a full production mobile app in the first slice. |
| NG-02 | Provide professional DSLR or mirrorless camera modules in the first slice. |
| NG-03 | Publish generated images automatically without human review. |
| NG-04 | Claim GPT-generated images are real smartphone captures. |
| NG-05 | Use generated images to prove exact camera physics such as real sensor noise, lens flare behavior, rolling shutter, RAW recovery, or true optical bokeh. |
| NG-06 | Store large raw image collections directly in normal Git history. |
| NG-07 | Launch user photo upload, face analysis, or personalized AI critique in the bootstrap or first public release. |
| NG-08 | Store real phone photo samples in the first repository slice. |
| NG-09 | Support translations operationally from day one. |
| NG-10 | Perform brand or trademark review before bootstrap. |
| NG-11 | Generate the actual lesson image set as part of this proposal artifact. |

## Vision fit

fits the current vision

The current `VISION.md` defines OpenPhotoCoach as a phone-first photography learning product centered on photographic judgment.
It favors pre-capture learning, real phone practice, rubric-backed review, transparent generated-media use, no-upload core learning, and professional-device support only as a translation layer.
This proposal fits that direction by recommending a content-first GitHub bootstrap with controlled teaching images, real phone drills, metadata, review, accessibility, and privacy boundaries.

## Context

The selected project name is OpenPhotoCoach.
The intended audience is people who want to improve photography using a phone, with future expansion to more professional devices.
The project will use GPT-generated images as educational assets for teaching visual concepts such as rule of thirds, leading lines, foreground depth, symmetry, framing, negative space, light direction, background cleanup, perspective, and lens choice.
The first repository slice will store generated educational images directly in Git when they remain appropriately compressed and small enough for normal repository use.
It will not store real phone photos.

Current OpenAI image-generation documentation describes image and vision workflows where GPT Image models can use text and image inputs to generate or edit images, and where API workflows can be used for generation or editing.
This supports a repeatable generated-asset pipeline for teaching images, but it does not remove the need for review, labeling, and content governance.

OpenAI provenance guidance says images generated with ChatGPT, Codex, and the API include C2PA metadata and SynthID watermarks.
Those signals support provenance tracking, but the project should still store its own metadata because provenance signals do not establish accuracy, ownership, editing status, or educational context.

OpenAI terms prohibit representing AI output as human-generated when it was not.
OpenPhotoCoach should therefore label generated examples clearly and avoid suggesting that generated examples are real phone captures.

GitHub recommends community health files such as README, CODE_OF_CONDUCT, LICENSE, and CONTRIBUTING for public repositories.
OpenPhotoCoach should include these from the beginning because it is intended to be a community-oriented educational project.

GitHub recommends repositories remain small, ideally under 1 GB and strongly under 5 GB, and blocks files larger than 100 MiB in regular Git repositories.
OpenPhotoCoach should avoid committing unnecessary high-resolution image variants directly into normal Git history.

GitHub Actions supports secrets, but secrets are not automatically available in every workflow context.
OpenPhotoCoach should avoid committing API keys and should use GitHub secrets only for explicitly approved automation.

W3C WAI guidance recommends text alternatives for images based on the role the image plays.
Because OpenPhotoCoach is an image-heavy educational project, each example should include alt text that explains the learning point, not only the visible objects.

The bootstrap licensing decision is Apache-2.0 for code and CC BY 4.0 for lesson text, prompts, generated examples, overlays, and any future real photos.
The first public version is documentation-only.
Pull requests follow normal GitHub review practice: a reviewer agrees before merge.
This proposal does not create a separate project governance policy for merge rules.

## Initial intent preservation

| Initial user goal | Proposal treatment | Where recorded |
|---|---|---|
| Use the selected name OpenPhotoCoach. | in scope | Recommended direction, Decision log |
| Create a GitHub project. | in scope | Goals, Architecture impact, Rollout and rollback |
| Help users improve photography skills using a phone. | in scope | Problem, Goals, Expected behavior changes |
| Use GPT image-generation outputs as teaching images. | in scope | Goals, Recommended direction, Architecture impact, Risks and mitigations |
| Preserve future expansion to professional devices. | in scope | Goals, Architecture impact, Scope budget |
| Follow best practices for project creation. | in scope | Context, Testing and verification strategy, Risks and mitigations |
| Generate a proposal rather than implementation tasks. | in scope | Status, Readiness, Next artifacts |
| Use Apache-2.0 and CC BY 4.0 licensing. | in scope | Goals, Context, Decision Log |
| Keep first public version documentation-only. | in scope | Scope budget, Recommended Direction, Decision Log |
| Store generated images directly in Git. | in scope | Context, Architecture Impact, Decision Log |
| Do not store or upload user photos. | in scope | Non-goals, Scope budget, Risks and Mitigations |
| Make the first curriculum broader than composition-only. | in scope | Recommended Direction, Decision Log |
| Make translations schema-ready but not operational from day one. | in scope | Scope budget, Decision Log |
| Skip brand and trademark review for bootstrap. | in scope | Non-goals, Decision Log |

## Scope budget

| Work item | Treatment | Reason |
|---|---|---|
| Project vision alignment and bootstrap direction | core to this proposal | The proposal depends on the current `VISION.md` and records the first concrete direction beneath it. |
| Phone-first curriculum model | core to this proposal | The main user value is structured phone photography learning. |
| Lesson schema and content metadata | core to this proposal | Generated assets, rubrics, exercises, and device-specific instructions need a stable content model. |
| GPT-generated image workflow | core to this proposal | The project's distinctive teaching method depends on controlled generated examples. |
| Human review workflow for generated assets | core to this proposal | Generated examples can mislead unless reviewed for photography accuracy and artifact quality. |
| Accessibility model for image-heavy lessons | core to this proposal | Educational images need alt text, overlays, and textual explanations. |
| GitHub repository community files | same-slice dependency | Contributors need clear repository expectations from the start. |
| First lesson set for composition plus essential light, focus, and exposure | first-slice candidate | Seed lessons should produce visible phone-photography improvement without becoming a general photography encyclopedia. |
| Documentation-only public version | core to this proposal | The first public shape should prove content and workflow before adding an app. |
| Static documentation site or learning website | separate implementation slice | Useful later, but the first public version remains documentation-only. |
| AI critique from uploaded user photos | out of scope | The user direction excludes user photo upload from this proposal and first public release. |
| Professional-camera modules | deferable follow-up | The architecture should allow this, but the first slice remains phone-first. |
| Localization and translations | deferable follow-up | The schema should be translation-ready, but translations are not operational from day one. |
| Trademark and legal clearance for the project name | out of scope | The bootstrap direction does not require brand or trademark review. |
| Public launch and community growth strategy | separate implementation slice | Launch execution should follow after scope, content, and governance are reviewed. |

## Options Considered

| Option | Description | Strengths | Weaknesses | Decision |
|---|---|---|---|---|
| O-00 | Do nothing / leave the repository as template only | Zero cost and no bootstrap complexity. | Provides no path to the selected OpenPhotoCoach vision, no curriculum structure, no generated-asset workflow, and no contributor foundation. | Rejected because the user selected project bootstrap and the vision now exists. |
| O-01 | Markdown-only photography guide | Very simple, low-cost, easy to host on GitHub. | Risks becoming another static tips collection; weak practice loop; limited metadata for images and prompts. | Rejected as too shallow for the project ambition. |
| O-02 | AI-generated image gallery with captions | Fast to produce visually appealing examples. | Too focused on outputs; weak pedagogy; higher risk of misleading examples; poor contributor workflow. | Rejected as insufficiently structured. |
| O-03 | Phone-first curriculum with generated examples, drills, rubrics, and review workflows | Strong learning model; controlled examples; real-world practice; extensible content architecture. | Requires more structure, review discipline, and validation work. | Recommended. |
| O-04 | App-first AI photo critique tool | Compelling product experience and personalization. | Higher privacy, storage, safety, cost, and accuracy risk; less suitable as the initial GitHub bootstrap. | Deferred. |
| O-05 | Professional-camera education platform from day one | Broader market and deeper technical scope. | Dilutes the phone-first goal and increases complexity. | Deferred. |

## Recommended Direction

Adopt Option O-03: create OpenPhotoCoach as a phone-first, open-source photography learning project that combines structured lessons, GPT-generated teaching examples, real phone practice drills, self-check rubrics, and a reviewable content pipeline.

The repository should start as a content-first project, not an app-first product.
The first public version should be documentation-only.
The first slice should establish the content model, generated-image workflow, repository structure, validation checks, and a small set of complete lessons using generated teaching images stored directly in Git.
A website or app can render the content model later after the teaching system is stable.

The first curriculum should cover composition plus essential phone light, focus, and exposure foundations.
The V1 lesson set should include clean lens, focus, and exposure; rule of thirds; center composition and symmetry; leading lines; foreground depth; framing within a frame; negative space; light direction; golden hour versus harsh light; and background cleanup with lens choice.

The recommended learning pattern is:

```text
Concept -> Bad example -> Good example -> Visual explanation -> Phone action -> Practice drill -> Self-check rubric -> Common mistakes
```

The recommended generated-image principle is:

```text
Use generated images for controlled teaching comparisons.
Defer lessons that need real phone samples for exact device behavior or camera physics.
```

The recommended repository principle is:

```text
Version the educational system, not just the visible images.
Store prompts, metadata, review status, overlays, alt text, and lesson references together.
```

The recommended contribution practice is:

```text
Use normal GitHub review before merging teaching-content pull requests.
```

## Expected Behavior Changes

For learners:

- Users can browse phone-first lessons organized by technique, level, and use case.
- Users can compare controlled good and bad examples for one photography concept at a time.
- Users can see overlays such as grid lines, leading lines, subject placement, foreground layers, or distraction markers.
- Users can complete real phone practice drills and evaluate their work with simple rubrics.
- Users can distinguish AI-generated teaching examples from real phone captures.

For contributors:

- Contributors can add lessons using a structured lesson schema.
- Contributors can propose generated images with prompt files, metadata, alt text, and review status.
- Maintainers can review generated examples before publication and use normal GitHub review before merging pull requests.
- Maintainers can detect missing metadata, missing alt text, large assets, broken links, and invalid lesson IDs through automated checks.

For future expansion:

- Device-specific instructions can be added for mirrorless, DSLR, compact camera, or manual-camera workflows without rewriting the visual concept lessons.
- Any separate future critique proposal can reuse the same rubric vocabulary and lesson taxonomy.

## Architecture Impact

### Repository structure

Recommended initial structure:

```text
open-photo-coach/
  README.md
  VISION.md
  LICENSE
  CONTENT_LICENSE.md
  CONTRIBUTING.md
  CODE_OF_CONDUCT.md
  SECURITY.md

  docs/
    proposals/
      2026-07-08-open-photo-coach-bootstrap.md
    project-map.md
    content-style-guide.md
    image-generation-guide.md
    review-checklist.md
    privacy-notes.md

  content/
    curriculum.yaml
    techniques.yaml
    device-profiles.yaml
    lessons/
      001-rule-of-thirds/
        lesson.md
        lesson.yaml
        exercises.md
        rubric.md
        annotations.yaml
        prompts/
          good-example.md
          bad-example.md
      002-leading-lines/
      003-foreground-depth/

  assets/
    generated/
    overlays/
    thumbnails/
    manifests/
      assets.yaml

  scripts/
    validate_lessons.py
    check_alt_text.py
    check_asset_manifest.py
    optimize_images.py

  .github/
    ISSUE_TEMPLATE/
      lesson-request.yml
      image-quality-issue.yml
      bug-report.yml
    workflows/
      validate-content.yml
```

### Content model

Each lesson should include:

- Stable lesson ID.
- Title.
- Level.
- Category and technique.
- Learning goal.
- Phone actions.
- Generated image references.
- Prompt file references for generated assets.
- Alt text.
- Annotation overlay references.
- Practice drill.
- Self-check rubric.
- Common mistakes.
- Review status.
- Device-specific execution notes.

### Generated-asset data flow

```text
Teaching need
  -> prompt draft
  -> generated image
  -> asset metadata
  -> human photography review
  -> accessibility review
  -> annotation overlay
  -> lesson reference
  -> site or documentation build
```

### Device abstraction

Use a device profile model so visual principles stay reusable.

```yaml
device_profiles:
  phone:
    controls:
      - tap_to_focus
      - exposure_slider
      - grid_lines
      - lens_selection
      - portrait_mode
      - night_mode
  mirrorless:
    controls:
      - aperture
      - shutter_speed
      - iso
      - focal_length
      - metering_mode
      - raw
      - white_balance
```

## Testing and Verification Strategy

| Verification area | Strategy |
|---|---|
| Lesson schema | Validate required fields, stable IDs, categories, level values, technique references, and device profiles. |
| Asset metadata | Check that every image has source type, file path, prompt reference when generated, review status, license notes, and alt text. |
| Prompt traceability | Check that generated images reference prompt files and intended teaching points. |
| Accessibility | Check for image alt text, avoid text embedded only inside images, and provide text equivalents for complex annotated examples. |
| Photography accuracy | Use human review for each generated teaching example, especially where composition, light, or camera behavior could be misunderstood. |
| Privacy | Verify that the first release has no user photo upload path and no real phone photo samples. |
| Repository health | Check generated image file sizes, broken links, Markdown formatting, duplicate lesson IDs, and missing licenses. |
| Security | Keep API keys out of the repository; use secrets only in explicitly approved workflows. |
| Future app behavior | Add component tests, visual regression checks, and content rendering tests if a web app is introduced. |

## Rollout and Rollback

### Rollout

- Start with a private or draft repository state that establishes repository health files, content schema, image workflow, and validation scripts.
- Seed a small number of complete lessons before expanding the curriculum.
- Publish generated examples only after human review, labeling, metadata, and alt text are complete.
- Release the first public version as documentation-only before adding a website, app, user photo upload, or AI critique.
- Add a website or app once the content model proves stable.
- Add professional-device modules after phone-first lessons have a repeatable structure.

### Rollback

- Deprecate or remove lessons that contain misleading examples, weak pedagogy, or unresolved licensing concerns.
- Replace generated images that contain visual artifacts, inaccurate teaching signals, or inappropriate content.
- Disable automated generation workflows if cost, quality, or safety controls are insufficient.
- Revert public site builds to the last validated content release if broken assets or schema errors reach the rendered experience.

## Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Generated images imply false camera behavior. | Learners may misunderstand what phones can actually do. | Use generated images for controlled concept comparisons; defer exact camera-physics lessons until real sample policy changes. |
| Generated images contain artifacts. | Poor credibility and confusing instruction. | Human-review every image; use review statuses; regenerate or reject flawed assets. |
| AI-generated examples are mistaken for real captures. | Trust and provenance problems. | Label generated examples clearly; store source type and provenance notes; avoid captions that imply real capture. |
| Prompt history is lost. | Images become hard to reproduce or audit. | Store prompt files and asset metadata with each generated image. |
| Repository becomes too large. | Slow clones and poor contributor experience. | Store generated assets directly in Git only when compressed and size-checked; reject large originals. |
| User photo uploads expose private information. | Privacy and consent harm. | Keep user photo upload out of scope for bootstrap and the first public release. |
| API keys leak through automation. | Security and cost exposure. | Use environment variables and GitHub secrets; avoid generation on untrusted pull requests. |
| Lessons are visually attractive but pedagogically weak. | Users browse but do not improve. | Require drills, rubrics, and real-world phone actions for each lesson. |
| Contributors submit inconsistent lessons. | Maintenance overhead and quality drift. | Provide content style guide, schemas, issue templates, pull request checklist, and validation workflows. |
| Accessibility is treated as an afterthought. | Image-heavy lessons become less usable. | Require alt text, text explanations, and semantic overlays from the first slice. |
| Future professional-device expansion conflicts with phone-first design. | Expensive rewrite later. | Separate visual principles from device-specific execution in the schema. |
| Name availability or trademark conflict appears later. | Renaming cost. | Accept that bootstrap proceeds without brand or trademark review. |

## Open Questions

None for proposal review.

The previous open questions are resolved as follows:

| ID | Decision |
|---|---|
| OQ-01 | Use Apache-2.0 for code. |
| OQ-02 | Use CC BY 4.0 for lesson text, prompts, generated examples, overlays, and any future real photos. |
| OQ-03 | Make the first public version documentation-only. |
| OQ-04 | Defer static site or app framework selection until a later implementation slice. |
| OQ-05 | Store generated images directly in Git with compression and size checks. |
| OQ-06 | Use normal GitHub review before merging pull requests. |
| OQ-07 | Start with composition plus essential phone light, focus, and exposure foundations. |
| OQ-08 | Exclude user photo upload and AI critique from bootstrap and the first public release. |
| OQ-09 | Make the schema translation-ready, but do not support translations operationally from day one. |
| OQ-10 | Do not require brand or trademark review for bootstrap. |

## Decision Log

| Date | Decision | Reason | Alternatives rejected or deferred |
|---|---|---|---|
| 2026-07-08 | Use OpenPhotoCoach as the project name. | User selected it as suitable, and it clearly communicates an open learning coach for photography. | FrameDrills, PocketPhotoLab, and other names are not selected. |
| 2026-07-08 | Treat this as a post-vision bootstrap proposal. | Root `VISION.md` now exists and frames the project as phone-first visual-judgment coaching. | The older no-vision bootstrap exception is no longer applicable. |
| 2026-07-08 | Recommend a phone-first structured curriculum. | The target learner uses a phone, and the project should solve practical skill improvement rather than general inspiration. | App-first critique and professional-camera-first approaches are deferred. |
| 2026-07-08 | Use generated images as controlled teaching examples. | Generated images are useful for demonstrating one visual variable at a time. | Treating generated examples as real phone evidence is rejected. |
| 2026-07-08 | Require prompt, metadata, label, alt text, and review status for generated assets. | Reproducibility, transparency, accessibility, and quality control are essential for trust. | Untracked image generation is rejected. |
| 2026-07-08 | Defer public user-photo upload and AI critique. | Uploads introduce privacy, consent, storage, safety, and accuracy concerns. | Basic lesson browsing and practice drills remain in scope. |
| 2026-07-08 | Use Apache-2.0 for code and CC BY 4.0 for educational content and assets. | This keeps licensing simple for bootstrap. | Further license comparison is deferred. |
| 2026-07-08 | Make the first public version documentation-only. | The content model should prove itself before an app or site framework is chosen. | Minimal website and app-first approaches are deferred. |
| 2026-07-08 | Store generated images directly in Git. | The first slice will use generated assets only and can enforce compression and size checks. | Git LFS, object storage, releases, and CDN storage are deferred. |
| 2026-07-08 | Treat pull-request review as normal GitHub practice rather than separate project governance. | The project needs human review for teaching assets, but does not need a new governance policy during bootstrap. | Automatic publication is rejected. |
| 2026-07-08 | Start with composition plus essential phone light, focus, and exposure foundations. | This gives learners visible improvement without turning V1 into a general photography encyclopedia. | Composition-only is rejected as too narrow; advanced device behavior and deep editing are deferred. |
| 2026-07-08 | Keep translations schema-ready but not operational from day one. | Future localization remains possible without increasing bootstrap work. | Day-one translation operations are deferred. |
| 2026-07-08 | Skip brand and trademark review for bootstrap. | The user accepted the name direction and does not want to spend proposal time on clearance. | Formal brand/trademark review is out of scope. |

## Next Artifacts

| Artifact | Purpose |
|---|---|
| `docs/specs/content-model.md` | Specify lesson schema, asset schema, review statuses, device profiles, and validation rules. |
| `docs/architecture/content-and-asset-pipeline.md` | Define content flow, generated-image workflow, storage strategy, overlays, metadata, and site build boundaries. |
| `docs/guides/image-generation-and-review.md` | Define prompt style, generated-image labeling, human review checklist, and regeneration criteria. |
| `docs/guides/privacy-and-user-photos.md` | Record the no-upload first-release policy and define what would be required before any future user-photo feature. |
| `docs/test-specs/content-validation.md` | Define validation checks for schema, links, alt text, assets, licenses, and metadata. |
| `docs/plans/bootstrap-repo.md` | Convert accepted direction into implementation work after proposal review, specification, architecture, and test specification. |

## Follow-on Artifacts

None yet.

## Readiness

Ready for specification.

This proposal is accepted.
The prior open questions are resolved as proposal decisions, and proposal-review r2 approved the direction.
It is not implementation-ready until downstream specification, architecture, test specification, and implementation planning are complete.

## Source Notes for Implementation

The proposal uses the following external references for implementation-sensitive constraints and practices:

- OpenAI Images and Vision documentation: https://platform.openai.com/docs/guides/images
- OpenAI C2PA and SynthID guidance: https://help.openai.com/en/articles/8912793-c2pa-and-synthid-in-openai-generated-images
- OpenAI Terms of Use: https://openai.com/policies/row-terms-of-use/
- GitHub community profile documentation: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories
- GitHub large files documentation: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- GitHub Actions secrets documentation: https://docs.github.com/actions/security-guides/using-secrets-in-github-actions
- W3C WAI Images Tutorial: https://www.w3.org/WAI/tutorials/images/
