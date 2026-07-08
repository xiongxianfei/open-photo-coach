# OpenPhotoCoach Release Readiness

This repository is ready for documentation-only review when the full bootstrap validation command passes:

```sh
python scripts/validate_all.py
```

The first release contains repository guidance, content metadata, seed lessons, generated educational image placeholders, overlays, prompts, and validation scripts.

It does not contain a mobile app, website renderer, backend service, photo upload flow, personalized AI critique, face analysis, public user-photo workflow, real phone sample library, or professional-camera module.

## Release Boundary

- Core learning is no-upload.
- Learners practice with their own phone outside the repository.
- Generated examples are labeled educational assets and are not presented as real phone captures.
- Generated examples are used for visual-composition teaching, not as proof of exact device behavior.
- Future real phone samples require a separate consent and privacy model before they are added.
- Future application code requires a separate implementation slice.

## Review Expectations

Reviewers should check that the release still fits the OpenPhotoCoach vision:

- Phone-first lessons remain the accessible baseline.
- Every seed lesson connects a concept to a phone action, drill, rubric, and common mistakes.
- Generated assets have prompt references, source labels, provenance notes, license notes, review status, and educational alt text.
- Documentation does not introduce app, upload, critique, real-photo, site, or professional-camera surfaces as day-one behavior.

## Validation Set

`python scripts/validate_all.py` runs:

- repository health and local Markdown link checks;
- repository-health fixture checks;
- lesson schema and curriculum checks;
- seed lesson completeness checks;
- generated-asset manifest checks;
- educational alt-text checks;
- generated image size checks in read-only mode.
