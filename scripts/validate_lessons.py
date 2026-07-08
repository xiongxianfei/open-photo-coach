#!/usr/bin/env python3
"""Validate OpenPhotoCoach lesson and curriculum metadata."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
LESSONS = CONTENT / "lessons"

REQUIRED_LESSON_FIELDS = [
    "id",
    "title",
    "level",
    "category",
    "technique",
    "learning_goal",
    "phone_action",
    "practice_drill",
    "self_check_rubric",
    "common_mistakes",
    "review_status",
    "device_behavior_dependency",
]

REQUIRED_V1_TECHNIQUES = [
    "clean-lens-focus-exposure",
    "rule-of-thirds",
    "center-composition-symmetry",
    "leading-lines",
    "foreground-depth",
    "framing-within-a-frame",
    "negative-space",
    "light-direction",
    "golden-hour-harsh-light",
    "background-cleanup-lens-choice",
]

ALLOWED_LEVELS = {"beginner", "intermediate", "advanced"}
ALLOWED_REVIEW_STATUSES = {"draft", "needs-review", "approved", "deferred"}


def load_json_yaml(path: Path) -> Any:
    """Load JSON-compatible YAML without external dependencies."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: expected JSON-compatible YAML: {exc}") from exc


def fail(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def require_file(errors: list[str], path: Path) -> bool:
    if not path.is_file():
        fail(errors, "MISSING_FILE", f"{path.relative_to(ROOT)} is required")
        return False
    return True


def validate_curriculum(errors: list[str]) -> dict[str, Any] | None:
    path = CONTENT / "curriculum.yaml"
    if not require_file(errors, path):
        return None
    try:
        data = load_json_yaml(path)
    except ValueError as exc:
        fail(errors, "INVALID_JSON_YAML", str(exc))
        return None

    lessons = data.get("v1_curriculum") if isinstance(data, dict) else None
    if not isinstance(lessons, list) or not lessons:
        fail(errors, "CURRICULUM_EMPTY", "content/curriculum.yaml must define non-empty v1_curriculum")
        return data if isinstance(data, dict) else None

    seen_ids: set[str] = set()
    techniques = []
    for entry in lessons:
        if not isinstance(entry, dict):
            fail(errors, "CURRICULUM_ENTRY", "each curriculum entry must be an object")
            continue
        lesson_id = entry.get("lesson_id")
        technique = entry.get("technique")
        if not lesson_id:
            fail(errors, "CURRICULUM_ID", "each curriculum entry needs lesson_id")
        elif lesson_id in seen_ids:
            fail(errors, "DUPLICATE_LESSON_ID", f"duplicate curriculum lesson_id {lesson_id}")
        else:
            seen_ids.add(lesson_id)
        if technique:
            techniques.append(technique)

    for technique in REQUIRED_V1_TECHNIQUES:
        if technique not in techniques:
            fail(errors, "V1_SCOPE", f"v1_curriculum missing technique {technique}")

    return data if isinstance(data, dict) else None


def validate_techniques(errors: list[str]) -> set[str]:
    path = CONTENT / "techniques.yaml"
    if not require_file(errors, path):
        return set()
    try:
        data = load_json_yaml(path)
    except ValueError as exc:
        fail(errors, "INVALID_JSON_YAML", str(exc))
        return set()

    techniques = data.get("techniques") if isinstance(data, dict) else None
    if not isinstance(techniques, list) or not techniques:
        fail(errors, "TECHNIQUES_EMPTY", "content/techniques.yaml must define techniques")
        return set()

    ids: set[str] = set()
    for technique in techniques:
        if not isinstance(technique, dict) or not technique.get("id"):
            fail(errors, "TECHNIQUE_ID", "each technique must have id")
            continue
        ids.add(technique["id"])
        if not technique.get("concept"):
            fail(errors, "TECHNIQUE_CONCEPT", f"technique {technique['id']} needs concept")
    return ids


def validate_device_profiles(errors: list[str]) -> set[str]:
    path = CONTENT / "device-profiles.yaml"
    if not require_file(errors, path):
        return set()
    try:
        data = load_json_yaml(path)
    except ValueError as exc:
        fail(errors, "INVALID_JSON_YAML", str(exc))
        return set()

    profiles = data.get("device_profiles") if isinstance(data, dict) else None
    if not isinstance(profiles, list) or not profiles:
        fail(errors, "DEVICE_PROFILES_EMPTY", "content/device-profiles.yaml must define device_profiles")
        return set()

    ids: set[str] = set()
    for profile in profiles:
        if not isinstance(profile, dict) or not profile.get("id"):
            fail(errors, "DEVICE_PROFILE_ID", "each device profile must have id")
            continue
        ids.add(profile["id"])
        controls = profile.get("controls")
        if not isinstance(controls, list) or not controls:
            fail(errors, "DEVICE_PROFILE_CONTROLS", f"device profile {profile['id']} needs controls")
    if "phone" not in ids:
        fail(errors, "PHONE_PROFILE", "device_profiles must include phone")
    return ids


def validate_lesson(
    errors: list[str],
    lesson_dir: Path,
    known_techniques: set[str],
    known_profiles: set[str],
) -> str | None:
    lesson_yaml = lesson_dir / "lesson.yaml"
    for filename in ("lesson.md", "lesson.yaml", "exercises.md", "rubric.md", "annotations.yaml"):
        require_file(errors, lesson_dir / filename)
    if not lesson_yaml.is_file():
        return None

    try:
        lesson = load_json_yaml(lesson_yaml)
    except ValueError as exc:
        fail(errors, "INVALID_JSON_YAML", str(exc))
        return None
    if not isinstance(lesson, dict):
        fail(errors, "LESSON_SHAPE", f"{lesson_yaml.relative_to(ROOT)} must be an object")
        return None

    lesson_id = lesson.get("id")
    for field in REQUIRED_LESSON_FIELDS:
        value = lesson.get(field)
        if value in (None, "", []):
            fail(errors, "LESSON_FIELD", f"{lesson_yaml.relative_to(ROOT)} missing {field}")

    if lesson.get("level") not in ALLOWED_LEVELS:
        fail(errors, "LESSON_LEVEL", f"{lesson_yaml.relative_to(ROOT)} has invalid level")
    if lesson.get("review_status") not in ALLOWED_REVIEW_STATUSES:
        fail(errors, "LESSON_REVIEW_STATUS", f"{lesson_yaml.relative_to(ROOT)} has invalid review_status")
    if known_techniques and lesson.get("technique") not in known_techniques:
        fail(errors, "LESSON_TECHNIQUE", f"{lesson_yaml.relative_to(ROOT)} references unknown technique")
    if lesson.get("device_behavior_dependency") is True and lesson.get("review_status") != "deferred":
        fail(errors, "DEVICE_BEHAVIOR_DEFERRAL", f"{lesson_yaml.relative_to(ROOT)} must be deferred until a real-sample policy exists")

    device_notes = lesson.get("device_notes")
    if not isinstance(device_notes, list) or not device_notes:
        fail(errors, "DEVICE_NOTES", f"{lesson_yaml.relative_to(ROOT)} must separate device_notes from concept fields")
    else:
        for note in device_notes:
            if not isinstance(note, dict) or note.get("device_profile") not in known_profiles:
                fail(errors, "DEVICE_NOTE_PROFILE", f"{lesson_yaml.relative_to(ROOT)} has invalid device note profile")

    translation = lesson.get("translation")
    if not isinstance(translation, dict):
        fail(errors, "TRANSLATION_READY", f"{lesson_yaml.relative_to(ROOT)} needs translation metadata")
    else:
        if "source_locale" not in translation or "translation_ready" not in translation:
            fail(errors, "TRANSLATION_READY", f"{lesson_yaml.relative_to(ROOT)} translation metadata is incomplete")
        if translation.get("published_translations"):
            fail(errors, "TRANSLATION_OPERATIONAL", f"{lesson_yaml.relative_to(ROOT)} must not publish translations in M2")

    return lesson_id if isinstance(lesson_id, str) else None


def validate_lessons(errors: list[str], known_techniques: set[str], known_profiles: set[str]) -> set[str]:
    if not LESSONS.is_dir():
        fail(errors, "LESSONS_DIR", "content/lessons is required")
        return set()

    lesson_ids: set[str] = set()
    for lesson_dir in sorted(path for path in LESSONS.iterdir() if path.is_dir()):
        lesson_id = validate_lesson(errors, lesson_dir, known_techniques, known_profiles)
        if not lesson_id:
            continue
        if lesson_id in lesson_ids:
            fail(errors, "DUPLICATE_LESSON_ID", f"duplicate lesson id {lesson_id}")
        lesson_ids.add(lesson_id)

    if not lesson_ids:
        fail(errors, "NO_LESSONS", "no lesson fixtures or lessons discovered after M2")
    return lesson_ids


def validate_curriculum_lesson_refs(
    errors: list[str],
    curriculum: dict[str, Any] | None,
    lesson_ids: set[str],
) -> None:
    if not curriculum or not lesson_ids:
        return
    for entry in curriculum.get("v1_curriculum", []):
        lesson_id = entry.get("lesson_id") if isinstance(entry, dict) else None
        if lesson_id and lesson_id not in lesson_ids:
            fail(errors, "CURRICULUM_LESSON_REF", f"curriculum references missing lesson {lesson_id}")


def main() -> int:
    errors: list[str] = []
    curriculum = validate_curriculum(errors)
    known_techniques = validate_techniques(errors)
    known_profiles = validate_device_profiles(errors)
    lesson_ids = validate_lessons(errors, known_techniques, known_profiles)
    validate_curriculum_lesson_refs(errors, curriculum, lesson_ids)

    if errors:
        print("Lesson validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Lesson validation passed: M2 content model and curriculum checks satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
