#!/usr/bin/env python3
"""Run repository-health regression fixtures."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def copy_repo(target: Path) -> None:
    shutil.copytree(
        ROOT,
        target,
        ignore=shutil.ignore_patterns(".git", ".agents", "__pycache__", "*.pyc"),
    )


def run_repo_health(repo: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "scripts/validate_repo_health.py"],
        cwd=repo,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def main() -> int:
    failures: list[str] = []

    with tempfile.TemporaryDirectory() as td:
        repo = Path(td) / "repo"
        copy_repo(repo)
        result = run_repo_health(repo)
        if result.returncode != 0:
            failures.append(
                "forbidden-path fixtures under tests should not fail repository health:\n"
                + result.stdout
            )

    with tempfile.TemporaryDirectory() as td:
        repo = Path(td) / "repo"
        copy_repo(repo)
        secret_path = repo / "tests/fixtures/m3/repo-health/secret-under-tests.txt"
        secret_path.parent.mkdir(parents=True, exist_ok=True)
        secret_name = "OPENAI" + "_API_KEY"
        secret_value = "sk-" + "abcdefghijklmnopqrstuvwxyz123456"
        secret_path.write_text(
            f"{secret_name}={secret_value}\n",
            encoding="utf-8",
        )
        result = run_repo_health(repo)
        if result.returncode == 0 or "SECRET_PATTERN" not in result.stdout:
            failures.append(
                "secret-like values under tests must fail repository health:\n"
                + result.stdout
            )

    with tempfile.TemporaryDirectory() as td:
        repo = Path(td) / "repo"
        copy_repo(repo)
        broken_link_path = repo / "docs/broken-link-fixture.md"
        broken_link_path.write_text(
            "# Broken link fixture\n\nSee [missing](missing-target.md).\n",
            encoding="utf-8",
        )
        result = run_repo_health(repo)
        if result.returncode == 0 or "BROKEN_LINK" not in result.stdout:
            failures.append(
                "broken local Markdown links must fail repository health:\n"
                + result.stdout
            )

    if failures:
        print("Repository-health fixture validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Repository-health fixture validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
