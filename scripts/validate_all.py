#!/usr/bin/env python3
"""Run the full OpenPhotoCoach bootstrap validation set."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

COMMANDS = [
    ("repository health", [sys.executable, "scripts/validate_repo_health.py"]),
    ("repository health fixtures", [sys.executable, "scripts/check_repo_health_fixtures.py"]),
    ("lesson schema and curriculum", [sys.executable, "scripts/validate_lessons.py"]),
    ("V1 learner lesson completion", [sys.executable, "scripts/check_v1_lessons.py"]),
    ("foundation extension lesson completion", [sys.executable, "scripts/check_foundation_extensions.py"]),
    ("seed lessons", [sys.executable, "scripts/check_seed_lessons.py"]),
    ("asset manifest", [sys.executable, "scripts/check_asset_manifest.py"]),
    ("alt text", [sys.executable, "scripts/check_alt_text.py"]),
    ("generated image sizes", [sys.executable, "scripts/optimize_images.py", "--check"]),
]


def main() -> int:
    failures: list[tuple[str, int]] = []

    for label, command in COMMANDS:
        print(f"== {label} ==", flush=True)
        result = subprocess.run(command, cwd=ROOT, text=True)
        if result.returncode != 0:
            failures.append((label, result.returncode))

    if failures:
        print("Full validation failed:")
        for label, code in failures:
            print(f"- {label}: exit {code}")
        return 1

    print("Full validation passed: OpenPhotoCoach bootstrap checks satisfied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
