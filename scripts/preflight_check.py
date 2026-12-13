#!/usr/bin/env python3
"""Preflight checker for AuraRetail Skill Ville labs."""

import argparse
import os
import shutil
import sys
from pathlib import Path

REQUIRED_TOOLS = ["git", "python", "gcloud", "bq"]
PLACEHOLDER_VALUES = {"your-project-id", "your-email@example.com", "user:name@domain.com", ""}


def check_tools() -> list[str]:
    missing = []
    for tool in REQUIRED_TOOLS:
        if shutil.which(tool) is None:
            missing.append(tool)
    return missing


def check_env_file(env_path: Path) -> list[str]:
    if not env_path.exists():
        return [f"Missing env file: {env_path}"]
    issues = []
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        val = val.strip().strip('"').strip("'")
        if val in PLACEHOLDER_VALUES:
            issues.append(f"{key.strip()} has placeholder/empty value")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="AuraRetail lab preflight check")
    parser.add_argument("--env-file", default=".env", help="Path to .env file")
    args = parser.parse_args()

    missing_tools = check_tools()
    env_issues = check_env_file(Path(args.env_file))

    print("=== AuraRetail Preflight Report ===")
    print(f"Missing CLIs: {missing_tools if missing_tools else 'None'}")
    print(f"Env issues ({args.env_file}): {env_issues if env_issues else 'None'}")

    return 1 if (missing_tools or env_issues) else 0


if __name__ == "__main__":
    sys.exit(main())
