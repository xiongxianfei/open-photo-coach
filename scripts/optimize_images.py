#!/usr/bin/env python3
"""Check generated image file sizes for direct Git storage."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


DEFAULT_MAX_BYTES = 10_000_000
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}


def load_json_yaml(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: expected JSON-compatible YAML: {exc}") from exc


def max_bytes(root: Path) -> int:
    manifest_path = root / "assets/manifests/assets.yaml"
    if not manifest_path.is_file():
        return DEFAULT_MAX_BYTES
    manifest = load_json_yaml(manifest_path)
    settings = manifest.get("settings", {}) if isinstance(manifest, dict) else {}
    value = settings.get("max_generated_asset_bytes", DEFAULT_MAX_BYTES)
    return value if isinstance(value, int) and value > 0 else DEFAULT_MAX_BYTES


def check(root: Path) -> list[str]:
    errors: list[str] = []
    limit = max_bytes(root)
    generated_dir = root / "assets/generated"
    if not generated_dir.is_dir():
        errors.append("MISSING_GENERATED_DIR: assets/generated is required")
        return errors
    checked = 0
    for path in sorted(generated_dir.rglob("*")):
        if not path.is_file() or path.name == ".gitkeep":
            continue
        if path.suffix.lower() not in IMAGE_SUFFIXES:
            errors.append(f"UNSUPPORTED_IMAGE_TYPE: {path.relative_to(root)} must use png, jpg, jpeg, or webp")
            continue
        checked += 1
        if path.stat().st_size > limit:
            errors.append(f"IMAGE_TOO_LARGE: {path.relative_to(root)} exceeds {limit} bytes")
    if checked == 0:
        print("No generated image files found; image size check is satisfied before M4 seed assets.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root to validate")
    parser.add_argument("--check", action="store_true", help="check only; do not write optimized files")
    args = parser.parse_args()
    if not args.check:
        print("Only --check mode is supported in the bootstrap slice.")
        return 2
    errors = check(Path(args.root).resolve())
    if errors:
        print("Image optimization check failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Image optimization check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
