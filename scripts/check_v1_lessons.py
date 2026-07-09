#!/usr/bin/env python3
"""Validate the V1 learner-lesson completion contract."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any


TARGET_LESSONS = [
    "004-leading-lines",
    "005-foreground-depth",
    "006-framing-within-a-frame",
    "007-negative-space",
    "008-light-direction",
    "009-golden-hour-harsh-light",
    "010-background-cleanup-lens-choice",
]

REQUIRED_CONTENT_FILES = [
    "lesson.md",
    "lesson.yaml",
    "exercises.md",
    "rubric.md",
    "annotations.yaml",
]

REQUIRED_LEARN_SECTIONS = [
    "## Concept",
    "## Weak Example",
    "## Improved Example",
    "## Annotated Explanation",
    "## Phone Action",
    "## Practice Drill",
    "## Self-Check Rubric",
    "## Common Mistakes",
]

PROMPT_MARKERS = [
    "purpose",
    "lesson id",
    "asset target",
    "prompt text",
    "negative constraints",
    "review notes",
    "status",
]

SHELL_MARKERS = [
    "concept shell",
    "arrive in later milestones",
    "deferred until generated asset work",
    "placeholder",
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
    "professional-camera",
    "professional-cameras",
}

DEVICE_BEHAVIOR_TERMS = (
    "hdr",
    "sensor noise",
    "night mode",
    "night-mode",
    "lens flare",
    "portrait blur",
    "exposure stacking",
    "optical bokeh",
    "exact lens behavior",
)

DEVICE_CAVEAT_PHRASES = (
    "not proof of exact phone",
    "not proof of real phone",
    "not evidence of exact phone",
    "generated examples teach broad visual judgment",
    "not real phone camera behavior",
    "not exact camera physics",
)

MARKDOWN_LINK_RE = re.compile(r"!\[[^\]]+\]\(([^)]+)\)|(?<!!)\[[^\]]+\]\(([^)]+)\)")


def load_json_yaml(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: expected JSON-compatible YAML: {exc}") from exc


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def fail(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def rel(root: Path, path: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def contains_shell_copy(text: str) -> bool:
    lowered = text.lower()
    return any(marker in lowered for marker in SHELL_MARKERS)


def contains_device_behavior_claim(text: str) -> bool:
    lowered = text.lower()
    return any(term in lowered for term in DEVICE_BEHAVIOR_TERMS)


def contains_device_caveat(text: str) -> bool:
    lowered = text.lower()
    return any(phrase in lowered for phrase in DEVICE_CAVEAT_PHRASES)


def prompt_has_required_markers(path: Path) -> list[str]:
    text = read_text(path).lower()
    return [marker for marker in PROMPT_MARKERS if marker not in text]


def validate_markdown_links(errors: list[str], root: Path, markdown_path: Path) -> None:
    text = read_text(markdown_path)
    for match in MARKDOWN_LINK_RE.finditer(text):
        target = (match.group(1) or match.group(2) or "").strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target = target.split("#", 1)[0]
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        target_path = (markdown_path.parent / target).resolve()
        try:
            target_path.relative_to(root)
        except ValueError:
            fail(errors, "V1_BROKEN_LINK", f"{rel(root, markdown_path)} links outside repository: {target}")
            continue
        if not target_path.exists():
            fail(errors, "V1_BROKEN_LINK", f"{rel(root, markdown_path)} links to missing path: {target}")


def load_manifest(errors: list[str], root: Path) -> dict[str, Any]:
    manifest_path = root / "assets/manifests/assets.yaml"
    if not manifest_path.is_file():
        fail(errors, "V1_MANIFEST", "assets/manifests/assets.yaml is required")
        return {}
    try:
        manifest = load_json_yaml(manifest_path)
    except ValueError as exc:
        fail(errors, "V1_MANIFEST", str(exc))
        return {}
    if not isinstance(manifest, dict):
        fail(errors, "V1_MANIFEST", "assets/manifests/assets.yaml must be an object")
        return {}
    return manifest


def manifest_assets_for(manifest: dict[str, Any], lesson_id: str) -> list[dict[str, Any]]:
    return [
        asset
        for asset in manifest.get("assets", [])
        if isinstance(asset, dict) and lesson_id in asset.get("lesson_refs", [])
    ]


def manifest_overlays_for(manifest: dict[str, Any], lesson_id: str) -> list[dict[str, Any]]:
    return [
        overlay
        for overlay in manifest.get("overlays", [])
        if isinstance(overlay, dict) and lesson_id in overlay.get("lesson_refs", [])
    ]


def is_weak_asset(asset: dict[str, Any]) -> bool:
    text = " ".join(str(asset.get(field, "")) for field in ("id", "file_path", "prompt_reference", "alt_text")).lower()
    return any(marker in text for marker in ("weak", "bad", "before"))


def is_improved_asset(asset: dict[str, Any]) -> bool:
    text = " ".join(str(asset.get(field, "")) for field in ("id", "file_path", "prompt_reference", "alt_text")).lower()
    return any(marker in text for marker in ("improved", "good", "after"))


def asset_approved(asset: dict[str, Any]) -> bool:
    return str(asset.get("review_status", "")).lower() in {
        "approved",
        "approved_for_instructional_use",
    }


def overlay_approved(overlay: dict[str, Any]) -> bool:
    return str(overlay.get("review_status", "")).lower() in {
        "approved",
        "approved_for_instructional_use",
    }


def has_review_gate(record: dict[str, Any], key: str) -> bool:
    value = record.get(key)
    if isinstance(value, dict):
        return str(value.get("status", "")).lower() in {"passed", "approved"}
    return str(value).lower() in {"passed", "approved"}


def has_dual_review(record: dict[str, Any]) -> bool:
    return (
        has_review_gate(record, "teaching_review")
        and has_review_gate(record, "accessibility_provenance_review")
    ) or bool(record.get("same_maintainer_dual_review"))


def completed_candidate(root: Path, lesson_id: str, lesson: dict[str, Any], manifest: dict[str, Any]) -> bool:
    if (root / "learn" / f"{lesson_id}.md").is_file():
        return True
    if str(lesson.get("review_status", "")).lower() in {"needs-review", "approved"}:
        return True
    if manifest_assets_for(manifest, lesson_id) or manifest_overlays_for(manifest, lesson_id):
        return True
    annotations_path = root / "content/lessons" / lesson_id / "annotations.yaml"
    if annotations_path.is_file():
        try:
            annotations = load_json_yaml(annotations_path)
        except ValueError:
            return True
        overlays = annotations.get("overlays") if isinstance(annotations, dict) else None
        return bool(overlays)
    return False


def validate_forbidden_surfaces(errors: list[str], root: Path) -> None:
    ignored_roots = {".git", ".agents", "__pycache__"}
    for path in root.rglob("*"):
        rel_path = path.relative_to(root)
        if any(part in ignored_roots for part in rel_path.parts):
            continue
        if rel_path.parts[:2] in {
            ("docs", "proposals"),
            ("docs", "architecture"),
            ("docs", "plans"),
            ("docs", "changes"),
            ("tests", "fixtures"),
        }:
            continue
        forbidden = sorted(set(rel_path.parts).intersection(FORBIDDEN_PATH_PARTS))
        if forbidden:
            fail(errors, "V1_FORBIDDEN_SURFACE", f"{rel_path} contains forbidden first-release path part(s): {', '.join(forbidden)}")


def validate_lesson_structure(errors: list[str], root: Path, lesson_id: str) -> dict[str, Any] | None:
    lesson_dir = root / "content/lessons" / lesson_id
    if not lesson_dir.is_dir():
        fail(errors, "V1_LESSON_DIR", f"content/lessons/{lesson_id} is required")
        return None
    for filename in REQUIRED_CONTENT_FILES:
        path = lesson_dir / filename
        if not path.is_file():
            fail(errors, "V1_CONTENT_FILE", f"{rel(root, path)} is required")

    lesson_yaml = lesson_dir / "lesson.yaml"
    if not lesson_yaml.is_file():
        return None
    try:
        lesson = load_json_yaml(lesson_yaml)
    except ValueError as exc:
        fail(errors, "V1_LESSON_YAML", str(exc))
        return None
    if not isinstance(lesson, dict):
        fail(errors, "V1_LESSON_YAML", f"{rel(root, lesson_yaml)} must be an object")
        return None
    if lesson.get("id") != lesson_id:
        fail(errors, "V1_LESSON_ID", f"{rel(root, lesson_yaml)} must use id {lesson_id}")
    return lesson


def validate_completed_lesson(
    errors: list[str],
    root: Path,
    lesson_id: str,
    lesson: dict[str, Any],
    manifest: dict[str, Any],
) -> None:
    lesson_dir = root / "content/lessons" / lesson_id
    learn_page = root / "learn" / f"{lesson_id}.md"
    if not learn_page.is_file():
        fail(errors, "V1_LEARN_PAGE", f"learn/{lesson_id}.md is required for completed V1 lessons")
        learn_text = ""
    else:
        learn_text = read_text(learn_page)
        if contains_shell_copy(learn_text):
            fail(errors, "V1_SHELL_COPY", f"{rel(root, learn_page)} still contains shell copy")
        for section in REQUIRED_LEARN_SECTIONS:
            if section not in learn_text:
                fail(errors, "V1_LEARN_SECTION", f"{rel(root, learn_page)} missing {section}")
        validate_markdown_links(errors, root, learn_page)

    for filename in ("lesson.md", "exercises.md", "rubric.md"):
        path = lesson_dir / filename
        if path.is_file() and contains_shell_copy(read_text(path)):
            fail(errors, "V1_SHELL_COPY", f"{rel(root, path)} still contains shell copy")

    assets = manifest_assets_for(manifest, lesson_id)
    settings = manifest.get("settings", {}) if isinstance(manifest, dict) else {}
    max_bytes = settings.get("max_generated_asset_bytes", 10_000_000)
    if not isinstance(max_bytes, int) or max_bytes <= 0:
        max_bytes = 10_000_000
    has_exception = isinstance(lesson.get("generated_asset_exception"), dict) and bool(
        lesson.get("generated_asset_exception", {}).get("justification")
    )
    if not has_exception:
        if len(assets) < 2:
            fail(errors, "V1_GENERATED_PAIR", f"{lesson_id} needs weak and improved generated assets")
        if not any(is_weak_asset(asset) for asset in assets):
            fail(errors, "V1_GENERATED_WEAK", f"{lesson_id} needs a weak/before generated asset")
        if not any(is_improved_asset(asset) for asset in assets):
            fail(errors, "V1_GENERATED_IMPROVED", f"{lesson_id} needs an improved/after generated asset")

    for asset in assets:
        asset_id = str(asset.get("id", "<missing>"))
        prompt_path = root / str(asset.get("prompt_reference", ""))
        file_path = root / str(asset.get("file_path", ""))
        if not file_path.is_file():
            fail(errors, "V1_ASSET_FILE", f"asset {asset_id} file is missing: {asset.get('file_path')}")
        elif file_path.stat().st_size > max_bytes:
            fail(errors, "V1_ASSET_TOO_LARGE", f"asset {asset_id} exceeds {max_bytes} bytes")
        if not prompt_path.is_file():
            fail(errors, "V1_PROMPT_REFERENCE", f"asset {asset_id} prompt is missing: {asset.get('prompt_reference')}")
        else:
            missing_markers = prompt_has_required_markers(prompt_path)
            if missing_markers:
                fail(errors, "V1_PROMPT_FIELDS", f"{rel(root, prompt_path)} missing prompt field marker(s): {', '.join(missing_markers)}")
        if asset_approved(asset) and not has_dual_review(asset):
            fail(errors, "V1_REVIEW_GATE", f"asset {asset_id} is approved without both review gates")

    overlays = manifest_overlays_for(manifest, lesson_id)
    png_overlays = [
        overlay for overlay in overlays
        if str(overlay.get("file_path", "")).lower().endswith(".png")
    ]
    if not png_overlays:
        fail(errors, "V1_ANNOTATED_PNG", f"{lesson_id} needs at least one annotated PNG overlay")
    for overlay in overlays:
        overlay_id = str(overlay.get("id", "<missing>"))
        if not overlay.get("text_equivalent"):
            fail(errors, "V1_OVERLAY_TEXT", f"overlay {overlay_id} needs text_equivalent")
        overlay_path = root / str(overlay.get("file_path", ""))
        if not overlay_path.is_file():
            fail(errors, "V1_OVERLAY_FILE", f"overlay {overlay_id} file is missing: {overlay.get('file_path')}")
        elif overlay_path.stat().st_size > max_bytes:
            fail(errors, "V1_ASSET_TOO_LARGE", f"overlay {overlay_id} exceeds {max_bytes} bytes")
        if overlay_approved(overlay) and not has_dual_review(overlay):
            fail(errors, "V1_REVIEW_GATE", f"overlay {overlay_id} is approved without both review gates")

    annotations_path = lesson_dir / "annotations.yaml"
    if annotations_path.is_file():
        try:
            annotations = load_json_yaml(annotations_path)
        except ValueError as exc:
            fail(errors, "V1_ANNOTATIONS", str(exc))
            annotations = {}
        refs = annotations.get("overlays") if isinstance(annotations, dict) else None
        if not isinstance(refs, list) or not refs:
            fail(errors, "V1_ANNOTATION_REFS", f"{rel(root, annotations_path)} must reference overlays")

    combined_text = "\n".join(
        read_text(path)
        for path in (learn_page, lesson_dir / "lesson.md")
        if path.is_file()
    )
    if lesson_id in {"008-light-direction", "009-golden-hour-harsh-light", "010-background-cleanup-lens-choice"}:
        if contains_device_behavior_claim(combined_text) and not contains_device_caveat(combined_text):
            fail(errors, "V1_DEVICE_CAVEAT", f"{lesson_id} needs a generated-image device-behavior caveat")


def validate_root(root: Path, *, strict: bool = False, target_lessons: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    manifest = load_manifest(errors, root)
    validate_forbidden_surfaces(errors, root)

    lesson_ids = target_lessons or TARGET_LESSONS
    discovered = 0
    completed = 0
    for lesson_id in lesson_ids:
        lesson = validate_lesson_structure(errors, root, lesson_id)
        if not lesson:
            continue
        discovered += 1
        if strict or completed_candidate(root, lesson_id, lesson, manifest):
            completed += 1
            validate_completed_lesson(errors, root, lesson_id, lesson, manifest)

    if discovered == 0:
        fail(errors, "V1_NO_TARGET_LESSONS", "no lessons 004-010 discovered after M1")
    if strict and completed == 0:
        fail(errors, "V1_NO_COMPLETED_LESSONS", "strict V1 validation discovered no completed lessons")
    return errors


def run_fixture_cases(repo_root: Path) -> list[str]:
    errors: list[str] = []
    cases_root = repo_root / "tests/fixtures/complete-v1-lessons"
    if not cases_root.is_dir():
        fail(errors, "V1_FIXTURE_DIR", "tests/fixtures/complete-v1-lessons is required")
        return errors

    for case_dir in sorted(path for path in cases_root.iterdir() if path.is_dir()):
        expected_path = case_dir / "expected.json"
        if not expected_path.is_file():
            fail(errors, "V1_FIXTURE_EXPECTED", f"{rel(repo_root, expected_path)} is required")
            continue
        try:
            expected = load_json_yaml(expected_path)
        except ValueError as exc:
            fail(errors, "V1_FIXTURE_EXPECTED", str(exc))
            continue
        should_pass = bool(expected.get("should_pass"))
        expected_codes = set(expected.get("expected_codes", []))
        target_lessons = expected.get("target_lessons")
        if target_lessons is not None and not (
            isinstance(target_lessons, list)
            and all(isinstance(lesson_id, str) for lesson_id in target_lessons)
        ):
            fail(errors, "V1_FIXTURE_EXPECTED", f"{rel(repo_root, expected_path)} target_lessons must be a list of strings")
            continue
        validation_root = case_dir
        temp_dir: tempfile.TemporaryDirectory[str] | None = None
        base_case = expected.get("base_case")
        if base_case:
            base_dir = cases_root / str(base_case)
            if not base_dir.is_dir():
                fail(errors, "V1_FIXTURE_BASE", f"{rel(repo_root, expected_path)} references missing base_case {base_case}")
                continue
            temp_dir = tempfile.TemporaryDirectory()
            validation_root = Path(temp_dir.name) / case_dir.name
            shutil.copytree(base_dir, validation_root)
            apply_fixture_mutations(errors, repo_root, validation_root, expected)

        case_errors = validate_root(validation_root, strict=True, target_lessons=target_lessons)
        if temp_dir is not None:
            temp_dir.cleanup()
        case_codes = {error.split(":", 1)[0] for error in case_errors}
        if should_pass and case_errors:
            fail(errors, "V1_FIXTURE_UNEXPECTED_FAIL", f"{rel(repo_root, case_dir)} failed: {'; '.join(case_errors)}")
        if not should_pass and not case_errors:
            fail(errors, "V1_FIXTURE_UNEXPECTED_PASS", f"{rel(repo_root, case_dir)} was expected to fail")
        if expected_codes and not expected_codes.issubset(case_codes):
            missing = ", ".join(sorted(expected_codes - case_codes))
            fail(errors, "V1_FIXTURE_CODE", f"{rel(repo_root, case_dir)} missing expected code(s): {missing}")
    return errors


def apply_fixture_mutations(errors: list[str], repo_root: Path, root: Path, expected: dict[str, Any]) -> None:
    for path_value in expected.get("remove_paths", []):
        path = root / str(path_value)
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()

    for item in expected.get("replace_text", []):
        if not isinstance(item, dict):
            fail(errors, "V1_FIXTURE_MUTATION", "replace_text entries must be objects")
            continue
        path = root / str(item.get("path", ""))
        if not path.is_file():
            fail(errors, "V1_FIXTURE_MUTATION", f"{rel(repo_root, path)} is missing for replace_text")
            continue
        text = path.read_text(encoding="utf-8")
        old = str(item.get("old", ""))
        new = str(item.get("new", ""))
        path.write_text(text.replace(old, new), encoding="utf-8")

    for path_value, text in expected.get("write_text", {}).items():
        path = root / str(path_value)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(str(text), encoding="utf-8")

    manifest_path = root / "assets/manifests/assets.yaml"
    manifest_changed = False
    manifest: dict[str, Any] = {}
    if manifest_path.is_file():
        loaded = load_json_yaml(manifest_path)
        manifest = loaded if isinstance(loaded, dict) else {}

    remove_assets = set(expected.get("remove_manifest_asset_ids", []))
    if remove_assets:
        manifest["assets"] = [
            asset for asset in manifest.get("assets", [])
            if not isinstance(asset, dict) or asset.get("id") not in remove_assets
        ]
        manifest_changed = True

    remove_overlays = set(expected.get("remove_manifest_overlay_ids", []))
    if remove_overlays:
        manifest["overlays"] = [
            overlay for overlay in manifest.get("overlays", [])
            if not isinstance(overlay, dict) or overlay.get("id") not in remove_overlays
        ]
        manifest_changed = True

    for patch in expected.get("set_manifest_asset_fields", []):
        if not isinstance(patch, dict):
            fail(errors, "V1_FIXTURE_MUTATION", "set_manifest_asset_fields entries must be objects")
            continue
        asset_id = patch.get("id")
        fields = patch.get("fields", {})
        for asset in manifest.get("assets", []):
            if isinstance(asset, dict) and asset.get("id") == asset_id and isinstance(fields, dict):
                asset.update(fields)
                manifest_changed = True

    for patch in expected.get("remove_manifest_overlay_fields", []):
        if not isinstance(patch, dict):
            fail(errors, "V1_FIXTURE_MUTATION", "remove_manifest_overlay_fields entries must be objects")
            continue
        overlay_id = patch.get("id")
        fields = patch.get("fields", [])
        for overlay in manifest.get("overlays", []):
            if isinstance(overlay, dict) and overlay.get("id") == overlay_id:
                for field in fields:
                    overlay.pop(str(field), None)
                manifest_changed = True

    settings = expected.get("manifest_settings")
    if isinstance(settings, dict):
        manifest.setdefault("settings", {}).update(settings)
        manifest_changed = True

    if manifest_changed:
        write_json(manifest_path, manifest)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root to validate")
    parser.add_argument("--strict", action="store_true", help="require all target lessons under the selected root to be complete")
    parser.add_argument("--skip-fixtures", action="store_true", help="validate only the selected root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    errors = validate_root(root, strict=args.strict)
    if not args.skip_fixtures and root == Path.cwd().resolve():
        errors.extend(run_fixture_cases(root))

    if errors:
        print("V1 lesson completion validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("V1 lesson completion validation passed: completion contract checks satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
