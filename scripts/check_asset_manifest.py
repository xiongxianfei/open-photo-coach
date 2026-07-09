#!/usr/bin/env python3
"""Validate generated-asset manifests and M3 fixture cases."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


DEFAULT_MAX_BYTES = 10_000_000
REQUIRED_ASSET_FIELDS = [
    "id",
    "source_type",
    "file_path",
    "prompt_reference",
    "provenance_notes",
    "license_notes",
    "review_status",
    "alt_text",
    "label",
    "lesson_refs",
]
REQUIRED_OVERLAY_FIELDS = [
    "id",
    "file_path",
    "lesson_refs",
    "alt_text",
    "text_equivalent",
    "review_status",
]
FORBIDDEN_PATH_PARTS = {
    "app",
    "apps",
    "backend",
    "server",
    "upload",
    "uploads",
    "critique",
    "face-analysis",
    "real-phone-samples",
}
REAL_CAPTURE_PHRASES = (
    "real smartphone capture",
    "real phone capture",
    "shot on iphone",
    "shot on android",
    "phone photo sample",
)


def load_json_yaml(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: expected JSON-compatible YAML: {exc}") from exc


def fail(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def rel(root: Path, path: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def contains_real_capture_claim(text: str) -> bool:
    lowered = text.lower()
    return any(phrase in lowered for phrase in REAL_CAPTURE_PHRASES)


def check_path_safety(errors: list[str], root: Path, path_value: str, code: str) -> None:
    path = Path(path_value)
    parts = set(path.parts)
    forbidden = sorted(parts.intersection(FORBIDDEN_PATH_PARTS))
    if forbidden:
        fail(errors, code, f"{path_value} contains forbidden first-release path part(s): {', '.join(forbidden)}")
    if path.is_absolute() or ".." in path.parts:
        fail(errors, "UNSAFE_PATH", f"{path_value} must be repository-relative")


def validate_manifest(root: Path, manifest_path: Path) -> list[str]:
    errors: list[str] = []
    if not manifest_path.is_file():
        fail(errors, "MISSING_MANIFEST", f"{rel(root, manifest_path)} is required")
        return errors

    try:
        manifest = load_json_yaml(manifest_path)
    except ValueError as exc:
        fail(errors, "INVALID_MANIFEST", str(exc))
        return errors

    if not isinstance(manifest, dict):
        fail(errors, "MANIFEST_SHAPE", f"{rel(root, manifest_path)} must be an object")
        return errors

    settings = manifest.get("settings")
    if not isinstance(settings, dict):
        fail(errors, "MANIFEST_SETTINGS", "asset manifest must define settings")
        settings = {}
    max_bytes = settings.get("max_generated_asset_bytes", DEFAULT_MAX_BYTES)
    if not isinstance(max_bytes, int) or max_bytes <= 0:
        fail(errors, "ASSET_SIZE_SETTING", "settings.max_generated_asset_bytes must be a positive integer")
        max_bytes = DEFAULT_MAX_BYTES

    assets = manifest.get("assets")
    if not isinstance(assets, list):
        fail(errors, "ASSETS_LIST", "asset manifest must define assets list")
        assets = []
    overlays = manifest.get("overlays")
    if not isinstance(overlays, list):
        fail(errors, "OVERLAYS_LIST", "asset manifest must define overlays list")
        overlays = []

    seen_ids: set[str] = set()
    for asset in assets:
        if not isinstance(asset, dict):
            fail(errors, "ASSET_SHAPE", "each asset entry must be an object")
            continue
        asset_id = asset.get("id", "<missing>")
        if asset_id in seen_ids:
            fail(errors, "DUPLICATE_ASSET_ID", f"duplicate asset id {asset_id}")
        seen_ids.add(asset_id)
        for field in REQUIRED_ASSET_FIELDS:
            if asset.get(field) in (None, "", []):
                fail(errors, "ASSET_FIELD", f"asset {asset_id} missing {field}")
        if asset.get("source_type") != "generated":
            fail(errors, "ASSET_SOURCE_TYPE", f"asset {asset_id} must use source_type generated in M3")
        label = str(asset.get("label", ""))
        if "generated educational" not in label.lower():
            fail(errors, "ASSET_LABEL", f"asset {asset_id} must be labeled as a generated educational example")
        joined_text = " ".join(str(asset.get(field, "")) for field in ("label", "alt_text", "provenance_notes"))
        if contains_real_capture_claim(joined_text):
            fail(errors, "REAL_CAPTURE_CLAIM", f"asset {asset_id} must not claim to be a real phone capture")
        if "CC BY 4.0" not in str(asset.get("license_notes", "")):
            fail(errors, "ASSET_LICENSE", f"asset {asset_id} must include CC BY 4.0 license notes")
        check_path_safety(errors, root, str(asset.get("file_path", "")), "ASSET_FORBIDDEN_PATH")
        check_path_safety(errors, root, str(asset.get("prompt_reference", "")), "PROMPT_FORBIDDEN_PATH")
        file_path = root / str(asset.get("file_path", ""))
        prompt_path = root / str(asset.get("prompt_reference", ""))
        if not file_path.is_file():
            fail(errors, "ASSET_FILE", f"asset {asset_id} file does not exist: {asset.get('file_path')}")
        elif file_path.stat().st_size > max_bytes:
            fail(errors, "ASSET_TOO_LARGE", f"asset {asset_id} exceeds {max_bytes} bytes")
        if not prompt_path.is_file():
            fail(errors, "PROMPT_REFERENCE", f"asset {asset_id} prompt does not exist: {asset.get('prompt_reference')}")

    for overlay in overlays:
        if not isinstance(overlay, dict):
            fail(errors, "OVERLAY_SHAPE", "each overlay entry must be an object")
            continue
        overlay_id = overlay.get("id", "<missing>")
        for field in REQUIRED_OVERLAY_FIELDS:
            if overlay.get(field) in (None, "", []):
                fail(errors, "OVERLAY_FIELD", f"overlay {overlay_id} missing {field}")
        check_path_safety(errors, root, str(overlay.get("file_path", "")), "OVERLAY_FORBIDDEN_PATH")
        overlay_path = root / str(overlay.get("file_path", ""))
        if not overlay_path.is_file():
            fail(errors, "OVERLAY_FILE", f"overlay {overlay_id} file does not exist: {overlay.get('file_path')}")

    return errors


def run_fixture_cases(repo_root: Path) -> list[str]:
    errors: list[str] = []
    cases_root = repo_root / "tests/fixtures/m3/asset-manifest"
    if not cases_root.is_dir():
        fail(errors, "FIXTURE_DIR", "tests/fixtures/m3/asset-manifest is required after M3")
        return errors
    for case_dir in sorted(path for path in cases_root.iterdir() if path.is_dir()):
        expected_path = case_dir / "expected.json"
        if not expected_path.is_file():
            fail(errors, "FIXTURE_EXPECTED", f"{rel(repo_root, expected_path)} is required")
            continue
        expected = load_json_yaml(expected_path)
        should_pass = bool(expected.get("should_pass"))
        case_errors = validate_manifest(case_dir, case_dir / "assets/manifests/assets.yaml")
        if should_pass and case_errors:
            fail(errors, "FIXTURE_UNEXPECTED_FAIL", f"{rel(repo_root, case_dir)} failed: {'; '.join(case_errors)}")
        if not should_pass and not case_errors:
            fail(errors, "FIXTURE_UNEXPECTED_PASS", f"{rel(repo_root, case_dir)} was expected to fail")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root to validate")
    parser.add_argument("--skip-fixtures", action="store_true", help="validate only the selected root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    errors = validate_manifest(root, root / "assets/manifests/assets.yaml")
    if not args.skip_fixtures and root == Path.cwd().resolve():
        errors.extend(run_fixture_cases(root))

    if errors:
        print("Asset manifest validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Asset manifest validation passed: generated-asset metadata checks satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
