#!/usr/bin/env python3
"""Validate the static structure and safety of the PitchPilot skill repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_FILES = (
    "SKILL.md",
    "README.md",
    "LICENSE",
    "references/intake.md",
    "references/pitch-structures.md",
    "references/quality-rubric.md",
    "references/examples.md",
    "scripts/validate_skill.py",
    "tests/test-cases.md",
)

SCANNED_TEXT_FILES = (
    "SKILL.md",
    "README.md",
    "references/intake.md",
    "references/pitch-structures.md",
    "references/quality-rubric.md",
    "references/examples.md",
    "tests/test-cases.md",
)

PLACEHOLDER_TERMS = ("T" + "BD", "TO" + "DO", "FIX" + "ME", "CHANGE" + "ME")
PLACEHOLDER_PATTERN = re.compile(
    rf"\b(?:{'|'.join(PLACEHOLDER_TERMS)})\b", re.IGNORECASE
)
SECRET_PATTERNS = (
    re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
)
MARKDOWN_LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="replace")


def _parse_front_matter(skill_text: str) -> dict[str, str] | None:
    lines = skill_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    metadata: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return metadata
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip('"\'')
    return None


def _markdown_targets(path: Path, root: Path) -> list[tuple[str, Path]]:
    targets: list[tuple[str, Path]] = []
    for raw_target in MARKDOWN_LINK_PATTERN.findall(_read_text(path)):
        target = raw_target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "/")):
            continue
        targets.append((raw_target, (path.parent / target).resolve()))
    return targets


def validate_repository(root: Path) -> list[str]:
    """Return human-readable validation errors for a PitchPilot repository."""
    root = root.resolve()
    errors: list[str] = []

    for relative_path in REQUIRED_FILES:
        if not (root / relative_path).is_file():
            errors.append(f"Missing required file: {relative_path}")

    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        metadata = _parse_front_matter(_read_text(skill_path))
        if metadata is None:
            errors.append("SKILL.md must begin with YAML front matter enclosed by --- lines.")
        else:
            for field in ("name", "description"):
                if not metadata.get(field, "").strip():
                    errors.append(f"SKILL.md metadata field '{field}' must be non-empty.")

    for relative_path in SCANNED_TEXT_FILES:
        path = root / relative_path
        if not path.is_file():
            continue
        text = _read_text(path)
        match = PLACEHOLDER_PATTERN.search(text)
        if match:
            errors.append(
                f"Unfinished placeholder '{match.group(0)}' found in {relative_path}."
            )
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"Possible secret found in {relative_path}.")
                break

        if path.suffix.lower() == ".md":
            for raw_target, resolved_target in _markdown_targets(path, root):
                try:
                    resolved_target.relative_to(root)
                except ValueError:
                    errors.append(
                        f"Markdown reference escapes repository in {relative_path}: {raw_target}"
                    )
                    continue
                if not resolved_target.exists():
                    errors.append(
                        f"Broken Markdown reference in {relative_path}: {raw_target}"
                    )

    return errors


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]) if args else Path.cwd()
    errors = validate_repository(root)
    if errors:
        print("PitchPilot validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PitchPilot validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
