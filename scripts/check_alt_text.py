#!/usr/bin/env python3
"""Validate educational alt text and overlay text equivalents."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


EDUCATIONAL_TERMS = (
    "subject",
    "frame",
    "composition",
    "light",
    "background",
    "focus",
    "exposure",
    "line",
    "space",
    "depth",
    "overlay",
)


def load_json_yaml(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: expected JSON-compatible YAML: {exc}") from exc


def fail(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def is_educational(text: str) -> bool:
    lowered = text.lower()
    return len(text.strip()) >= 24 and any(term in lowered for term in EDUCATIONAL_TERMS)


def validate_root(root: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = root / "assets/manifests/assets.yaml"
    if not manifest_path.is_file():
        fail(errors, "MISSING_MANIFEST", "assets/manifests/assets.yaml is required")
        return errors
    try:
        manifest = load_json_yaml(manifest_path)
    except ValueError as exc:
        fail(errors, "INVALID_MANIFEST", str(exc))
        return errors
    if not isinstance(manifest, dict):
        fail(errors, "MANIFEST_SHAPE", "asset manifest must be an object")
        return errors

    checked = 0
    for asset in manifest.get("assets", []):
        checked += 1
        asset_id = asset.get("id", "<missing>")
        if not is_educational(str(asset.get("alt_text", ""))):
            fail(errors, "ASSET_ALT_TEXT", f"asset {asset_id} needs educational alt text")
    for overlay in manifest.get("overlays", []):
        checked += 1
        overlay_id = overlay.get("id", "<missing>")
        if not is_educational(str(overlay.get("alt_text", ""))):
            fail(errors, "OVERLAY_ALT_TEXT", f"overlay {overlay_id} needs educational alt text")
        if not is_educational(str(overlay.get("text_equivalent", ""))):
            fail(errors, "OVERLAY_TEXT_EQUIVALENT", f"overlay {overlay_id} needs a text equivalent")
    if checked == 0:
        fail(errors, "NO_ALT_TEXT_TARGETS", "no assets or overlays were discovered for alt-text validation")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root to validate")
    args = parser.parse_args()
    errors = validate_root(Path(args.root).resolve())
    if errors:
        print("Alt-text validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Alt-text validation passed: educational alt text checks satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
