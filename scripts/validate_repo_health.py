#!/usr/bin/env python3
"""Validate OpenPhotoCoach M1 repository health."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "VISION.md",
    "LICENSE",
    "CONTENT_LICENSE.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    ".github/ISSUE_TEMPLATE/lesson-request.yml",
    ".github/ISSUE_TEMPLATE/image-quality-issue.yml",
    ".github/ISSUE_TEMPLATE/bug-report.yml",
]

FORBIDDEN_PATH_PARTS = (
    "app",
    "apps",
    "backend",
    "server",
    "upload",
    "uploads",
    "critique",
    "face-analysis",
    "real-phone-samples",
)

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"OPENAI_API_KEY\s*=\s*['\"]?[A-Za-z0-9_-]{20,}"),
]

MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]+\]\(([^)]+)\)")


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def fail(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def contains(text: str, needle: str) -> bool:
    return needle.lower() in text.lower()


def iter_repo_files(ignored_roots: set[str] | None = None) -> list[Path]:
    ignored_roots = (ignored_roots or {".git", ".agents"}) | {"__pycache__"}
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if any(part in ignored_roots for part in path.relative_to(ROOT).parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def validate_required_files(errors: list[str]) -> None:
    for path in REQUIRED_FILES:
        if not (ROOT / path).is_file():
            fail(errors, "MISSING_FILE", f"{path} is required")


def validate_readme(errors: list[str]) -> None:
    path = ROOT / "README.md"
    if not path.is_file():
        return
    text = read("README.md")
    required_markers = [
        "OpenPhotoCoach",
        "phone-first",
        "documentation-only",
        "no user photo uploads",
        "generated teaching images",
        "Apache-2.0",
        "CC BY 4.0",
    ]
    for marker in required_markers:
        if not contains(text, marker):
            fail(errors, "README_SCOPE", f"README.md must mention {marker!r}")
    if contains(text, "GitHub Repository Template"):
        fail(errors, "README_TEMPLATE", "README.md still contains template identity")


def validate_licenses(errors: list[str]) -> None:
    if (ROOT / "LICENSE").is_file() and "Apache License" not in read("LICENSE"):
        fail(errors, "CODE_LICENSE", "LICENSE must contain Apache-2.0 text")
    if (ROOT / "CONTENT_LICENSE.md").is_file():
        content_license = read("CONTENT_LICENSE.md")
        for marker in ("CC BY 4.0", "Creative Commons Attribution 4.0"):
            if marker in content_license:
                break
        else:
            fail(
                errors,
                "CONTENT_LICENSE",
                "CONTENT_LICENSE.md must identify CC BY 4.0",
            )


def validate_contributing(errors: list[str]) -> None:
    if not (ROOT / "CONTRIBUTING.md").is_file():
        return
    text = read("CONTRIBUTING.md")
    required_markers = [
        "normal GitHub review",
        "teaching-content pull requests",
        "generated teaching images",
        "documentation-only",
    ]
    for marker in required_markers:
        if not contains(text, marker):
            fail(errors, "CONTRIBUTING_SCOPE", f"CONTRIBUTING.md must mention {marker!r}")


def validate_issue_templates(errors: list[str]) -> None:
    for path in REQUIRED_FILES:
        if not path.startswith(".github/ISSUE_TEMPLATE/") or not (ROOT / path).is_file():
            continue
        text = read(path)
        if "OpenPhotoCoach" not in text:
            fail(errors, "ISSUE_TEMPLATE", f"{path} must mention OpenPhotoCoach")


def validate_forbidden_surfaces(errors: list[str]) -> None:
    for path in iter_repo_files(ignored_roots={".git", ".agents", "tests"}):
        rel = path.relative_to(ROOT)
        parts = set(rel.parts)
        if rel.parts[:2] == ("docs", "proposals"):
            continue
        if rel.parts[:2] == ("docs", "architecture"):
            continue
        if rel.parts[:2] == ("docs", "plans"):
            continue
        if rel.parts[:2] == ("docs", "changes"):
            continue
        forbidden = sorted(parts.intersection(FORBIDDEN_PATH_PARTS))
        if forbidden:
            fail(errors, "FORBIDDEN_SURFACE", f"{rel} contains forbidden first-release path part(s): {', '.join(forbidden)}")


def validate_no_obvious_secrets(errors: list[str]) -> None:
    for path in iter_repo_files():
        rel = path.relative_to(ROOT)
        if path.stat().st_size > 512_000:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                fail(errors, "SECRET_PATTERN", f"{rel} contains a possible committed API key")


def validate_markdown_links(errors: list[str]) -> None:
    for path in iter_repo_files():
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        for match in MARKDOWN_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = target.split("#", 1)[0]
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            target_path = (path.parent / target).resolve()
            try:
                target_path.relative_to(ROOT)
            except ValueError:
                fail(errors, "BROKEN_LINK", f"{rel} links outside repository: {target}")
                continue
            if not target_path.exists():
                fail(errors, "BROKEN_LINK", f"{rel} links to missing path: {target}")


def main() -> int:
    errors: list[str] = []
    validate_required_files(errors)
    validate_readme(errors)
    validate_licenses(errors)
    validate_contributing(errors)
    validate_issue_templates(errors)
    validate_forbidden_surfaces(errors)
    validate_no_obvious_secrets(errors)
    validate_markdown_links(errors)

    if errors:
        print("Repository health validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Repository health validation passed: M1 checks discovered and satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
