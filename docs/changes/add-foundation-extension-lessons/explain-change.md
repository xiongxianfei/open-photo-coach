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
