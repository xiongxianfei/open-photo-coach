#!/usr/bin/env python3
"""Validate M4 seed lessons and generated teaching assets."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SEED_LESSONS = [
    "001-clean-lens-focus-exposure",
    "002-rule-of-thirds",
    "003-center-composition-symmetry",
]


def load_json_yaml(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: expected JSON-compatible YAML: {exc}") from exc


def fail(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def validate_lesson_copy(errors: list[str], lesson_id: str) -> None:
    lesson_dir = ROOT / "content/lessons" / lesson_id
    lesson_md = lesson_dir / "lesson.md"
    lesson_yaml = lesson_dir / "lesson.yaml"
    exercises_md = lesson_dir / "exercises.md"
    rubric_md = lesson_dir / "rubric.md"
    annotations_yaml = lesson_dir / "annotations.yaml"

    for path in (lesson_md, lesson_yaml, exercises_md, rubric_md, annotations_yaml):
        if not path.is_file():
            fail(errors, "SEED_FILE", f"{path.relative_to(ROOT)} is required for M4 seed lessons")
            return

    lesson_text = lesson_md.read_text(encoding="utf-8")
    if "Concept shell" in lesson_text or "arrive in later milestones" in lesson_text:
        fail(errors, "SEED_LESSON_COPY", f"{lesson_md.relative_to(ROOT)} still contains shell copy")
    required_sections = [
        "## Concept",
        "## Good and Bad Examples",
        "## Phone Action",
        "## Practice Drill",
        "## Self-Check Rubric",
        "## Common Mistakes",
    ]
    for section in required_sections:
        if section not in lesson_text:
            fail(errors, "SEED_LESSON_SECTION", f"{lesson_md.relative_to(ROOT)} missing {section}")

    lesson = load_json_yaml(lesson_yaml)
    if lesson.get("review_status") != "needs-review":
        fail(errors, "SEED_LESSON_REVIEW", f"{lesson_yaml.relative_to(ROOT)} must be needs-review for M4 review")

    annotations = load_json_yaml(annotations_yaml)
    overlays = annotations.get("overlays") if isinstance(annotations, dict) else None
    if not isinstance(overlays, list) or not overlays:
        fail(errors, "SEED_ANNOTATIONS", f"{annotations_yaml.relative_to(ROOT)} must reference at least one overlay")

    for path in (exercises_md, rubric_md):
        text = path.read_text(encoding="utf-8")
        if len(text.splitlines()) < 8:
            fail(errors, "SEED_SUPPORTING_COPY", f"{path.relative_to(ROOT)} is too thin for a complete seed lesson")


def validate_manifest_links(errors: list[str]) -> None:
    manifest_path = ROOT / "assets/manifests/assets.yaml"
    if not manifest_path.is_file():
        fail(errors, "SEED_MANIFEST", "assets/manifests/assets.yaml is required")
        return
    manifest = load_json_yaml(manifest_path)
    assets = manifest.get("assets") if isinstance(manifest, dict) else None
    overlays = manifest.get("overlays") if isinstance(manifest, dict) else None
    if not isinstance(assets, list):
        fail(errors, "SEED_ASSETS", "asset manifest must define assets")
        assets = []
    if not isinstance(overlays, list):
        fail(errors, "SEED_OVERLAYS", "asset manifest must define overlays")
        overlays = []

    for lesson_id in SEED_LESSONS:
        lesson_assets = [
            asset for asset in assets
            if lesson_id in asset.get("lesson_refs", [])
        ]
        if len(lesson_assets) < 2:
            fail(errors, "SEED_ASSET_COUNT", f"{lesson_id} must reference at least two generated example assets")
        for asset in lesson_assets:
            asset_id = asset.get("id", "<missing>")
            if asset.get("review_status") != "needs-review":
                fail(errors, "SEED_ASSET_REVIEW", f"asset {asset_id} must be needs-review for M4 review")
            prompt = ROOT / str(asset.get("prompt_reference", ""))
            file_path = ROOT / str(asset.get("file_path", ""))
            if not prompt.is_file():
                fail(errors, "SEED_PROMPT", f"asset {asset_id} prompt is missing")
            if not file_path.is_file():
                fail(errors, "SEED_IMAGE", f"asset {asset_id} file is missing")

        lesson_overlays = [
            overlay for overlay in overlays
            if lesson_id in overlay.get("lesson_refs", [])
        ]
        if not lesson_overlays:
            fail(errors, "SEED_OVERLAY_COUNT", f"{lesson_id} must reference at least one overlay")
        for overlay in lesson_overlays:
            overlay_id = overlay.get("id", "<missing>")
            if overlay.get("review_status") != "needs-review":
                fail(errors, "SEED_OVERLAY_REVIEW", f"overlay {overlay_id} must be needs-review for M4 review")


def main() -> int:
    errors: list[str] = []
    for lesson_id in SEED_LESSONS:
        validate_lesson_copy(errors, lesson_id)
    validate_manifest_links(errors)

    if errors:
        print("Seed lesson validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Seed lesson validation passed: M4 starter lessons and generated assets are complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
