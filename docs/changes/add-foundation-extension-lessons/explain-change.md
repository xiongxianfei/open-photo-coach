# Explain Change: Add Foundation-Extension Lessons

## Status

draft

This is a durable change-rationale surface for the foundation-extension initiative.

It is not the final explain-change artifact.

The final explain-change stage should update this file after all implementation milestones and final holistic code-review are complete.

## M1 Rationale

M1 implements the validation and navigation foundation for V1.1 Foundation Extensions before lesson content is authored.

The change adds `scripts/check_foundation_extensions.py` so future lesson batches can be checked against the approved extension completion contract rather than relying on manual inspection alone.

The validator is fixture-backed and covers the first M1 proof obligations:

- missing learner pages;
- missing required lesson sections;
- shell copy;
- missing expected generated assets;
- missing prompt references;
- missing educational alt text;
- missing overlay text equivalents;
- missing Core Foundations and Foundation Extensions navigation split;
- forbidden upload, app, backend, critique, real-sample, professional-camera, translation, and use-case-guide surfaces.

`learn/README.md` now exposes the curriculum shape by splitting the learner path into Core Foundations and Foundation Extensions.

The extension lessons are listed as planned titles rather than links because their learner pages are created in later milestones and repository health validation rejects broken Markdown links.

`content/curriculum.yaml` now records a `v1_1_foundation_extensions` layer so the curriculum split is machine-readable.

`scripts/validate_all.py` now includes the foundation-extension validator as part of broad local validation.

Root `README.md` was already modified before this milestone and is unaffected by M1 implementation.

## M2 Rationale

M2 implements the first V1.1 content batch: lessons 011-013 for perspective, shot-size storytelling, and subject hierarchy.

The change adds learner-facing Markdown pages under `learn/` and matching content-model directories under `content/lessons/`.
Each learner page follows the required extension lesson loop: concept, weak example, improved example, visual explanation, phone action, practice drill, self-check rubric, diagnostic questions, reshoot guidance, common mistakes, related lessons, and when-to-break-the-rule guidance.

The three M2 topics are structural visual decisions, so each lesson includes a weak/improved generated educational example pair and a sparse annotated PNG.
The assets are deterministic educational diagrams rather than real phone samples.
This keeps the teaching variable visible and avoids implying exact phone optics, processing, or device behavior.

The new prompt files, asset manifest entries, alt text, overlay text equivalents, review statuses, provenance notes, and license notes keep the generated-asset workflow traceable.

`content/techniques.yaml` now includes the three new lesson techniques so the existing lesson schema validator can recognize the content-model files.

`learn/README.md` now links lessons 011-013 because those learner pages exist.
Lessons 014-017 remain listed as planned, unlinked extension lessons until their milestones create the pages.

## M3 Rationale

M3 implements the second V1.1 content batch: lessons 014-016 for timing, motion, and restrained editing.

These topics are more device- and practice-sensitive than the M2 structural composition topics.
The change therefore uses concrete text-based visual examples and practice drills instead of adding generated images.
This keeps the lessons focused on learner judgment and avoids making generated or synthetic media look like evidence of exact phone timing, motion blur, or editing behavior.

Lesson 014 teaches waiting for gesture, expression, alignment, light, movement, and burst review as real-world timing decisions.
Lesson 015 teaches freeze, blur, burst, pan, and avoidance choices while explicitly saying real phones vary and the lesson is not proof of exact shutter speed, stabilization, rolling shutter, sensor noise, night mode, HDR processing, or other device processing.
Lesson 016 teaches `Clarify, Don't Rescue` editing with crop, straighten, exposure, highlights, shadows, contrast, white balance, saturation restraint, sharpening restraint, and subject clarification while avoiding preset, retouching, beauty-filter, or app-specific tutorial drift.

`content/techniques.yaml` now includes the three new lesson techniques so the existing lesson schema validator can recognize the content-model files.

`learn/README.md` now links lessons 014-016 because those learner pages exist.
Lesson 017 remains listed as planned and unlinked until M4 creates the page.

## M4 Rationale

M4 implements the final V1.1 content lesson: lesson 017 for color, contrast, texture, and pattern.

This topic is a controlled visual-design comparison, so the change adds generated educational diagrams for a weak and improved frame plus one sparse annotated PNG.
The assets are deterministic teaching diagrams rather than real phone captures, learner photos, or device-behavior evidence.
The weak frame shows similar color, weak tonal contrast, busy texture, and competing pattern.
The improved frame shows stronger subject separation through color contrast, tonal contrast, calmer texture, and supporting pattern.

The lesson follows the extension lesson contract with concept, weak and improved examples, visual explanation, phone action, practice drill, self-check rubric, diagnostic questions, reshoot guidance, common mistakes, related lessons, and rule-breaking guidance.

The new prompt files, asset manifest entries, alt text, overlay text equivalent, review status, provenance notes, and license notes keep the generated-asset workflow auditable.

`content/techniques.yaml` now includes the lesson 017 technique so existing lesson schema validation recognizes the content-model files.

`learn/README.md` now links lesson 017 because the learner page exists.
That completes the V1.1 Foundation Extensions path from lessons 011 through 017.
