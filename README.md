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
