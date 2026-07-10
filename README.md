# OpenPhotoCoach

<!-- vision:start -->
OpenPhotoCoach is a photography learning product that helps people become more intentional photographers with the camera they already carry. It teaches photographic judgment: recognizing what a photo is about, seeing why it works or fails, and making a better shooting choice in a real scene.

OpenPhotoCoach is different from preset packs, gear guides, social feeds, critique bots, and generic image generators because it uses controlled visual coaching: generated teaching images, real phone practice, annotations, overlays, exercises, and self-check rubrics that isolate one photography idea at a time. The tradeoff is deliberate: it favors pre-capture learning, explainable practice, and transfer to everyday shooting over broad creative generation, social engagement, automated editing, or professional production depth.

It is for casual and motivated photographers who use a phone as their main camera and want practical guidance they can apply immediately.

See [VISION.md](VISION.md) for goals, non-goals, and falsifiability.
<!-- vision:end -->

OpenPhotoCoach is a phone-first, documentation-only photography learning repository.
The first release teaches visual judgment through structured lessons, generated teaching images, phone practice drills, self-check rubrics, and reviewable metadata.

The repository does not include an app, website, upload service, backend, personalized AI critique, face analysis, or real phone photo sample storage in the first slice.
There are no user photo uploads in the first release.
Core learning stays no-upload: learners practice with their own phone, but this project does not collect or store their photos.

## Where to Start

| You are... | Start here | Why |
|---|---|---|
| Learning photography with a phone | [Learn OpenPhotoCoach](learn/README.md) | Follow the ten V1 lessons, compare images, practice, and self-review privately. |
| Adding or reviewing lesson content | [Contributing](CONTRIBUTING.md) and `content/` | Work with structured lesson source, prompts, rubrics, annotations, and metadata. |
| Checking repository structure | [Project Map](docs/project-map.md) | See the current repository layout, validation surfaces, CI, boundaries, and known gaps. |
| Checking release boundaries | [Release Readiness](docs/release-readiness.md) | Confirm the documentation-only, no-upload first-release scope. |

## Start Learning

Start here: [Learn OpenPhotoCoach](learn/README.md).

The `learn/` pages are the learner-facing interface.
They show clear lesson pages with example images, annotated diagrams, reference lines, what to notice, phone actions, practice drills, self-check rubrics, and common mistakes.

The `content/`, `assets/`, `scripts/`, `specs/`, and `docs/changes/` folders are mostly for contributors and maintainers.

## How to Use This Project

OpenPhotoCoach is a lesson library, not an app.
Start with a lesson under `learn/`, read the concept, compare the example images, follow the phone action, complete the drill, and use the rubric to review your own result privately.

The intended learning loop is:

```text
Concept -> bad and good examples -> visual explanation -> phone action -> practice drill -> self-check rubric -> common mistakes
```

## Curriculum Map

The V1 curriculum is a phone-first path from basic capture control to intentional composition and light judgment.

| Stage | Lessons | What the learner practices |
|---|---|---|
| Phone foundations | 001 | Clean the lens, tap to focus, and adjust exposure before judging composition. |
| Subject placement | 002-003 | Choose off-center balance, centered composition, or symmetry based on the subject. |
| Composition structure | 004-007 | Use lines, depth layers, frames, and negative space to guide attention. |
| Light judgment | 008-009 | Notice light direction and choose or adapt to softer or harsher light. |
| Scene cleanup and lens choice | 010 | Reduce background distractions and choose a phone lens or position that clarifies the subject. |

For a first pass, use the V1 phone foundations lessons:

- [Clean Lens, Focus, and Exposure](learn/001-clean-lens-focus-exposure.md)
- [Rule of Thirds](learn/002-rule-of-thirds.md)
- [Center Composition and Symmetry](learn/003-center-composition-symmetry.md)
- [Leading Lines](learn/004-leading-lines.md)
- [Foreground Depth](learn/005-foreground-depth.md)
- [Framing Within a Frame](learn/006-framing-within-a-frame.md)
- [Negative Space](learn/007-negative-space.md)
- [Light Direction](learn/008-light-direction.md)
- [Golden Hour vs. Harsh Light](learn/009-golden-hour-harsh-light.md)
- [Background Cleanup and Lens Choice](learn/010-background-cleanup-lens-choice.md)

Each lesson is meant to end with a real phone action.
Do not only read the lesson or study the generated example.
Take at least one original photo, make the suggested correction, then explain what changed in one sentence.

## How Learners Should Practice

1. Pick one lesson and one ordinary scene you can photograph now.
2. Look at the bad and good example pair.
3. Identify the main visual problem before touching the camera.
4. Apply the lesson's phone action, such as cleaning the lens, turning on grid lines, tapping to focus, changing exposure, moving position, or simplifying the background.
5. Take an original, corrected, and experimental version.
6. Use the lesson rubric to compare the images.
7. Retake once based on the rubric.

The goal is not to copy the generated image.
The goal is to transfer the visual decision to your own everyday scene.

## How to Read Generated Examples

Generated pictures are instructional assets.
They are not real smartphone captures, user submissions, or proof of exact camera behavior.

A useful generated example should make one visual decision obvious.
If a learner cannot explain what changed between the weak and improved image in one sentence, the example is not clear enough.

When reading generated examples, look for:

- the main subject;
- the one visual problem being isolated;
- the difference between the bad and good frame;
- the overlay or annotation that names what to notice;
- the phone action that would recreate the improvement in a real scene.

Use generated examples for controlled visual concepts such as subject placement, background cleanup, symmetry, negative space, leading lines, foreground depth, framing, and broad light direction.
Use future real phone samples, not generated images, for exact device behavior such as night mode, HDR artifacts, portrait-mode edge errors, lens flare, sensor noise, optical bokeh, or zoom quality.

## Generated Image Quality Checklist

A generated teaching image should pass these checks before it is treated as useful lesson material:

- It teaches one concept, not several at once.
- It has an unmistakable subject.
- The bad and good examples differ in the lesson variable only.
- The scene is ordinary enough for a phone user to recreate.
- The image is labeled as a generated educational example.
- The prompt, metadata, provenance note, license note, review status, and alt text are present.
- The image is supported by a text explanation and overlay when needed.
- The teaching point is clear within a few seconds.
- The image does not claim to be a real phone capture.
- The image is not used as evidence of exact camera physics.

Reject or regenerate examples that are beautiful but confusing, visually busy, inconsistent between the before and after pair, or dependent on details a beginner would not notice.

## First Release Scope

- Phone-first photography lessons for everyday scenes.
- Generated teaching images used as labeled educational examples.
- Prompt and metadata traceability for generated assets.
- Documentation and contributor guidance for normal GitHub review.
- Validation scripts for repository health, licensing, and future content checks.

## Out of Scope for the First Release

- User photo uploads.
- Personalized AI critique.
- Mobile app or web app behavior.
- Real phone sample storage.
- Professional-camera modules.
- Brand or trademark review as a release gate.

## Licensing

Code is licensed under Apache-2.0. See [LICENSE](LICENSE).

Lesson text, prompts, generated examples, overlays, and future real photos are licensed under CC BY 4.0. See [CONTENT_LICENSE.md](CONTENT_LICENSE.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance.
Teaching-content pull requests use normal GitHub review before merge.

## Repository Map

| Path | Audience | Purpose |
|---|---|---|
| `learn/` | Learners | Clean lesson pages with images and practice steps. |
| `content/` | Contributors | Structured lesson source, metadata, prompts, exercises, rubrics, and annotations. |
| `assets/` | Contributors | Generated teaching images, overlays, thumbnails, and manifests. |
| `scripts/` | Maintainers | Validation tools for lessons, assets, links, metadata, and repository health. |
| `docs/` | Maintainers | Vision support, proposals, architecture, plans, reviews, release readiness, and change records. |
| `specs/` | Maintainers | Requirements and test specification. |

For a fuller current-state orientation, see [docs/project-map.md](docs/project-map.md).

## Validation

Run the full bootstrap validation set with:

```sh
python scripts/validate_all.py
```

For the release boundary and review checklist, see [docs/release-readiness.md](docs/release-readiness.md).

Run only the repository-health checks with:

```sh
python scripts/validate_repo_health.py
```
