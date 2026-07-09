#!/usr/bin/env python3
"""Validate the V1.1 foundation-extension lesson contract."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any


CORE_LESSONS = [
    ("001-clean-lens-focus-exposure", "Clean Lens, Focus, and Exposure"),
    ("002-rule-of-thirds", "Rule of Thirds"),
    ("003-center-composition-symmetry", "Center Composition and Symmetry"),
    ("004-leading-lines", "Leading Lines"),
    ("005-foreground-depth", "Foreground Depth"),
    ("006-framing-within-a-frame", "Framing Within a Frame"),
    ("007-negative-space", "Negative Space"),
    ("008-light-direction", "Light Direction"),
    ("009-golden-hour-harsh-light", "Golden Hour vs. Harsh Light"),
    ("010-background-cleanup-lens-choice", "Background Cleanup and Lens Choice"),
]

EXTENSION_LESSONS = [
    ("011-perspective-camera-position", "Perspective and Camera Position"),
    ("012-shot-sizes-storytelling", "Shot Sizes and Visual Storytelling"),
    ("013-subject-selection-visual-hierarchy", "Subject Selection and Visual Hierarchy"),
    ("014-timing-gesture-moment", "Timing, Gesture, and the Moment"),
    ("015-motion-freeze-blur-burst-pan", "Motion: Freeze, Blur, Burst, and Pan"),
    ("016-editing-basics-phone-photos", "Editing Basics for Phone Photos"),
    ("017-color-contrast-texture-pattern", "Color, Contrast, Texture, and Pattern"),
]

EXPECTED_GENERATED_LESSONS = {
    "011-perspective-camera-position",
    "012-shot-sizes-storytelling",
    "013-subject-selection-visual-hierarchy",
    "017-color-contrast-texture-pattern",
}

OPTIONAL_CAVEATED_GENERATED_LESSONS = {
    "014-timing-gesture-moment",
    "015-motion-freeze-blur-burst-pan",
    "016-editing-basics-phone-photos",
}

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
    "## Visual Explanation",
    "## Phone Action",
    "## Practice Drill",
    "## Self-Check Rubric",
    "## Diagnostic Questions",
    "## Reshoot Guidance",
    "## Common Mistakes",
    "## Related Lessons",
    "## When to Break the Rule",
]

PROMPT_MARKERS = [
    "lesson id",
    "purpose",
    "asset target",
    "prompt text",
    "negative constraints",
    "status",
    "review notes",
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
    "use-case-guides",
    "use-cases",
    "translations",
}

REAL_CAPTURE_PHRASES = (
    "real smartphone capture",
    "real phone capture",
    "shot on iphone",
    "shot on android",
    "phone photo sample",
    "real sample",
    "camera-physics proof",
)

DEVICE_BEHAVIOR_TERMS = (
    "shutter speed",
    "stabilization",
    "rolling shutter",
    "sensor noise",
    "night mode",
    "night-mode",
    "hdr processing",
    "sharpening",
    "color science",
    "app processing",
)

DEVICE_CAVEAT_PHRASES = (
    "conceptual coaching aid",
    "not proof of exact phone",
    "not evidence of exact phone",
    "not exact phone behavior",
    "real phones vary",
    "defer exact device behavior",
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


def contains_any(text: str, markers: tuple[str, ...] | list[str]) -> bool:
    lowered = text.lower()
    return any(marker.lower() in lowered for marker in markers)


def prompt_missing_markers(path: Path) -> list[str]:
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
            fail(errors, "EXT_BROKEN_LINK", f"{rel(root, markdown_path)} links outside repository: {target}")
            continue
        if not target_path.exists():
            fail(errors, "EXT_BROKEN_LINK", f"{rel(root, markdown_path)} links to missing path: {target}")


def load_manifest(errors: list[str], root: Path) -> dict[str, Any]:
    manifest_path = root / "assets/manifests/assets.yaml"
    if not manifest_path.is_file():
        fail(errors, "EXT_MANIFEST", "assets/manifests/assets.yaml is required")
        return {}
    try:
        manifest = load_json_yaml(manifest_path)
    except ValueError as exc:
        fail(errors, "EXT_MANIFEST", str(exc))
        return {}
    if not isinstance(manifest, dict):
        fail(errors, "EXT_MANIFEST", "assets/manifests/assets.yaml must be an object")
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


def record_approved(record: dict[str, Any]) -> bool:
    return str(record.get("review_status", "")).lower() in {"approved", "approved_for_instructional_use"}


def completed_candidate(root: Path, lesson_id: str, manifest: dict[str, Any]) -> bool:
    return (
        (root / "learn" / f"{lesson_id}.md").is_file()
        or (root / "content/lessons" / lesson_id).is_dir()
        or bool(manifest_assets_for(manifest, lesson_id))
        or bool(manifest_overlays_for(manifest, lesson_id))
    )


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
            fail(errors, "EXT_FORBIDDEN_SURFACE", f"{rel_path} contains forbidden foundation-extension path part(s): {', '.join(forbidden)}")


def validate_navigation(errors: list[str], root: Path) -> None:
    readme = root / "learn/README.md"
    if not readme.is_file():
        fail(errors, "EXT_NAV_README", "learn/README.md is required")
        return
    text = read_text(readme)
    lowered = text.lower()
    for heading in ("core foundations", "foundation extensions"):
        if heading not in lowered:
            fail(errors, "EXT_NAV_SECTION", f"learn/README.md must include {heading!r}")
    for lesson_id, title in CORE_LESSONS:
        if lesson_id[:3] not in text or title not in text:
            fail(errors, "EXT_NAV_CORE", f"learn/README.md must list core lesson {lesson_id} {title}")
    for lesson_id, title in EXTENSION_LESSONS:
        if lesson_id[:3] not in text or title not in text:
            fail(errors, "EXT_NAV_EXTENSION", f"learn/README.md must list foundation extension {lesson_id} {title}")
    validate_markdown_links(errors, root, readme)


def validate_curriculum_layer(errors: list[str], root: Path) -> None:
    path = root / "content/curriculum.yaml"
    if not path.is_file():
        fail(errors, "EXT_CURRICULUM", "content/curriculum.yaml is required")
        return
    try:
        data = load_json_yaml(path)
    except ValueError as exc:
        fail(errors, "EXT_CURRICULUM", str(exc))
        return
    if not isinstance(data, dict):
        fail(errors, "EXT_CURRICULUM", "content/curriculum.yaml must be an object")
        return
    entries = data.get("v1_1_foundation_extensions")
    if not isinstance(entries, list) or not entries:
        fail(errors, "EXT_CURRICULUM_LAYER", "content/curriculum.yaml must define v1_1_foundation_extensions")
        return
    entry_by_id = {
        entry.get("lesson_id"): entry
        for entry in entries
        if isinstance(entry, dict)
    }
    for lesson_id, title in EXTENSION_LESSONS:
        entry = entry_by_id.get(lesson_id)
        if not entry:
            fail(errors, "EXT_CURRICULUM_ENTRY", f"v1_1_foundation_extensions missing {lesson_id}")
            continue
        if entry.get("title") != title:
            fail(errors, "EXT_CURRICULUM_TITLE", f"{lesson_id} title must be {title!r}")
        if entry.get("curriculum_layer") != "foundation-extension":
            fail(errors, "EXT_CURRICULUM_LAYER", f"{lesson_id} must use curriculum_layer foundation-extension")


def validate_lesson_structure(errors: list[str], root: Path, lesson_id: str) -> dict[str, Any] | None:
    lesson_dir = root / "content/lessons" / lesson_id
    if not lesson_dir.is_dir():
        fail(errors, "EXT_LESSON_DIR", f"content/lessons/{lesson_id} is required for completed foundation extensions")
        return None
    for filename in REQUIRED_CONTENT_FILES:
        path = lesson_dir / filename
        if not path.is_file():
            fail(errors, "EXT_CONTENT_FILE", f"{rel(root, path)} is required")

    lesson_yaml = lesson_dir / "lesson.yaml"
    if not lesson_yaml.is_file():
        return None
    try:
        lesson = load_json_yaml(lesson_yaml)
    except ValueError as exc:
        fail(errors, "EXT_LESSON_YAML", str(exc))
        return None
    if not isinstance(lesson, dict):
        fail(errors, "EXT_LESSON_YAML", f"{rel(root, lesson_yaml)} must be an object")
        return None
    if lesson.get("id") != lesson_id:
        fail(errors, "EXT_LESSON_ID", f"{rel(root, lesson_yaml)} must use id {lesson_id}")
    return lesson


def validate_generated_assets(errors: list[str], root: Path, lesson_id: str, manifest: dict[str, Any]) -> None:
    assets = manifest_assets_for(manifest, lesson_id)
    if lesson_id in EXPECTED_GENERATED_LESSONS:
        if len(assets) < 2:
            fail(errors, "EXT_GENERATED_PAIR", f"{lesson_id} needs weak and improved generated educational examples")
        if not any(is_weak_asset(asset) for asset in assets):
            fail(errors, "EXT_GENERATED_WEAK", f"{lesson_id} needs a weak/before generated example")
        if not any(is_improved_asset(asset) for asset in assets):
            fail(errors, "EXT_GENERATED_IMPROVED", f"{lesson_id} needs an improved/after generated example")

    for asset in assets:
        asset_id = str(asset.get("id", "<missing>"))
        for field in ("source_type", "file_path", "prompt_reference", "provenance_notes", "license_notes", "review_status", "alt_text", "label", "lesson_refs"):
            if asset.get(field) in (None, "", []):
                fail(errors, "EXT_ASSET_FIELD", f"asset {asset_id} missing {field}")
        if asset.get("source_type") != "generated":
            fail(errors, "EXT_ASSET_SOURCE", f"asset {asset_id} must use source_type generated")
        if "generated educational" not in str(asset.get("label", "")).lower():
            fail(errors, "EXT_ASSET_LABEL", f"asset {asset_id} must be labeled as a generated educational example")
        joined_text = " ".join(str(asset.get(field, "")) for field in ("label", "alt_text", "provenance_notes"))
        if contains_any(joined_text, REAL_CAPTURE_PHRASES):
            fail(errors, "EXT_REAL_CAPTURE_CLAIM", f"asset {asset_id} must not claim real phone capture or real sample status")
        prompt_path = root / str(asset.get("prompt_reference", ""))
        file_path = root / str(asset.get("file_path", ""))
        if not file_path.is_file():
            fail(errors, "EXT_ASSET_FILE", f"asset {asset_id} file is missing: {asset.get('file_path')}")
        if not prompt_path.is_file():
            fail(errors, "EXT_PROMPT_REFERENCE", f"asset {asset_id} prompt is missing: {asset.get('prompt_reference')}")
        else:
            missing = prompt_missing_markers(prompt_path)
            if missing:
                fail(errors, "EXT_PROMPT_FIELDS", f"{rel(root, prompt_path)} missing prompt field marker(s): {', '.join(missing)}")
        if record_approved(asset) and not has_dual_review(asset):
            fail(errors, "EXT_REVIEW_GATE", f"asset {asset_id} is approved without both review gates")


def validate_overlays(errors: list[str], root: Path, lesson_id: str, manifest: dict[str, Any]) -> None:
    overlays = manifest_overlays_for(manifest, lesson_id)
    for overlay in overlays:
        overlay_id = str(overlay.get("id", "<missing>"))
        for field in ("file_path", "lesson_refs", "alt_text", "text_equivalent", "review_status"):
            if overlay.get(field) in (None, "", []):
                fail(errors, "EXT_OVERLAY_FIELD", f"overlay {overlay_id} missing {field}")
        overlay_path = root / str(overlay.get("file_path", ""))
        if not overlay_path.is_file():
            fail(errors, "EXT_OVERLAY_FILE", f"overlay {overlay_id} file is missing: {overlay.get('file_path')}")
        if record_approved(overlay) and not has_dual_review(overlay):
            fail(errors, "EXT_REVIEW_GATE", f"overlay {overlay_id} is approved without both review gates")


def validate_completed_lesson(errors: list[str], root: Path, lesson_id: str, manifest: dict[str, Any]) -> None:
    lesson = validate_lesson_structure(errors, root, lesson_id)
    lesson_dir = root / "content/lessons" / lesson_id
    learn_page = root / "learn" / f"{lesson_id}.md"
    if not learn_page.is_file():
        fail(errors, "EXT_LEARN_PAGE", f"learn/{lesson_id}.md is required for completed foundation extensions")
        learn_text = ""
    else:
        learn_text = read_text(learn_page)
        if contains_any(learn_text, SHELL_MARKERS):
            fail(errors, "EXT_SHELL_COPY", f"{rel(root, learn_page)} still contains shell copy")
        for section in REQUIRED_LEARN_SECTIONS:
            if section not in learn_text:
                fail(errors, "EXT_LEARN_SECTION", f"{rel(root, learn_page)} missing {section}")
        validate_markdown_links(errors, root, learn_page)

    for filename in ("lesson.md", "exercises.md", "rubric.md"):
        path = lesson_dir / filename
        if path.is_file() and contains_any(read_text(path), SHELL_MARKERS):
            fail(errors, "EXT_SHELL_COPY", f"{rel(root, path)} still contains shell copy")

    if not lesson or not lesson.get("primary_teaching_decision"):
        fail(errors, "EXT_PRIMARY_DECISION", f"{lesson_id} needs primary_teaching_decision in lesson.yaml")

    validate_generated_assets(errors, root, lesson_id, manifest)
    validate_overlays(errors, root, lesson_id, manifest)

    combined_text = "\n".join(
        read_text(path)
        for path in (learn_page, lesson_dir / "lesson.md")
        if path.is_file()
    )
    if lesson_id in OPTIONAL_CAVEATED_GENERATED_LESSONS:
        has_assets = bool(manifest_assets_for(manifest, lesson_id))
        if has_assets and not contains_any(combined_text, DEVICE_CAVEAT_PHRASES):
            fail(errors, "EXT_DEVICE_CAVEAT", f"{lesson_id} needs a generated-example device-behavior caveat")
        if contains_any(combined_text, DEVICE_BEHAVIOR_TERMS) and not contains_any(combined_text, DEVICE_CAVEAT_PHRASES):
            fail(errors, "EXT_DEVICE_CLAIM", f"{lesson_id} contains device-behavior terms without caveat")


def validate_root(root: Path, *, strict: bool = False, target_lessons: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    manifest = load_manifest(errors, root)
    validate_forbidden_surfaces(errors, root)
    validate_navigation(errors, root)
    validate_curriculum_layer(errors, root)

    lesson_ids = target_lessons or [lesson_id for lesson_id, _ in EXTENSION_LESSONS]
    discovered = 0
    for lesson_id in lesson_ids:
        if strict or completed_candidate(root, lesson_id, manifest):
            discovered += 1
            validate_completed_lesson(errors, root, lesson_id, manifest)

    fixtures_root = root / "tests/fixtures/foundation-extensions"
    has_fixtures = fixtures_root.is_dir() and any(path.is_dir() for path in fixtures_root.iterdir())
    if discovered == 0 and not has_fixtures:
        fail(errors, "EXT_NO_TARGETS", "no lessons 011-017 or extension fixtures discovered after M1")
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
            fail(errors, "EXT_FIXTURE_MUTATION", "replace_text entries must be objects")
            continue
        path = root / str(item.get("path", ""))
        if not path.is_file():
            fail(errors, "EXT_FIXTURE_MUTATION", f"{rel(repo_root, path)} is missing for replace_text")
            continue
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace(str(item.get("old", "")), str(item.get("new", ""))), encoding="utf-8")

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
            fail(errors, "EXT_FIXTURE_MUTATION", "set_manifest_asset_fields entries must be objects")
            continue
        asset_id = patch.get("id")
        fields = patch.get("fields", {})
        for asset in manifest.get("assets", []):
            if isinstance(asset, dict) and asset.get("id") == asset_id and isinstance(fields, dict):
                asset.update(fields)
                manifest_changed = True

    for patch in expected.get("remove_manifest_overlay_fields", []):
        if not isinstance(patch, dict):
            fail(errors, "EXT_FIXTURE_MUTATION", "remove_manifest_overlay_fields entries must be objects")
            continue
        overlay_id = patch.get("id")
        fields = patch.get("fields", [])
        for overlay in manifest.get("overlays", []):
            if isinstance(overlay, dict) and overlay.get("id") == overlay_id:
                for field in fields:
                    overlay.pop(str(field), None)
                manifest_changed = True

    if manifest_changed:
        write_json(manifest_path, manifest)


def run_fixture_cases(repo_root: Path) -> list[str]:
    errors: list[str] = []
    cases_root = repo_root / "tests/fixtures/foundation-extensions"
    if not cases_root.is_dir():
        fail(errors, "EXT_FIXTURE_DIR", "tests/fixtures/foundation-extensions is required")
        return errors

    for case_dir in sorted(path for path in cases_root.iterdir() if path.is_dir()):
        expected_path = case_dir / "expected.json"
        if not expected_path.is_file():
            fail(errors, "EXT_FIXTURE_EXPECTED", f"{rel(repo_root, expected_path)} is required")
            continue
        try:
            expected = load_json_yaml(expected_path)
        except ValueError as exc:
            fail(errors, "EXT_FIXTURE_EXPECTED", str(exc))
            continue
        should_pass = bool(expected.get("should_pass"))
        expected_codes = set(expected.get("expected_codes", []))
        target_lessons = expected.get("target_lessons")
        if target_lessons is not None and not (
            isinstance(target_lessons, list)
            and all(isinstance(lesson_id, str) for lesson_id in target_lessons)
        ):
            fail(errors, "EXT_FIXTURE_EXPECTED", f"{rel(repo_root, expected_path)} target_lessons must be a list of strings")
            continue

        validation_root = case_dir
        temp_dir: tempfile.TemporaryDirectory[str] | None = None
        base_case = expected.get("base_case")
        if base_case:
            base_dir = cases_root / str(base_case)
            if not base_dir.is_dir():
                fail(errors, "EXT_FIXTURE_BASE", f"{rel(repo_root, expected_path)} references missing base_case {base_case}")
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
            fail(errors, "EXT_FIXTURE_UNEXPECTED_FAIL", f"{rel(repo_root, case_dir)} failed: {'; '.join(case_errors)}")
        if not should_pass and not case_errors:
            fail(errors, "EXT_FIXTURE_UNEXPECTED_PASS", f"{rel(repo_root, case_dir)} was expected to fail")
        if expected_codes and not expected_codes.issubset(case_codes):
            missing = ", ".join(sorted(expected_codes - case_codes))
            fail(errors, "EXT_FIXTURE_CODE", f"{rel(repo_root, case_dir)} missing expected code(s): {missing}")
    return errors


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
        print("Foundation extension validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Foundation extension validation passed: V1.1 contract and navigation checks satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
