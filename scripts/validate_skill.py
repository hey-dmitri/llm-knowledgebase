#!/usr/bin/env python3
"""Validate the repository's skill metadata and required resources."""

from __future__ import annotations

from pathlib import Path


REPO_DIR = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_DIR / "llm-knowledge-base"


def main() -> int:
    skill_file = SKILL_DIR / "SKILL.md"
    text = skill_file.read_text(encoding="utf-8")
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0] != "":
        raise SystemExit("SKILL.md must start with YAML frontmatter")

    metadata: dict[str, str] = {}
    for line in parts[1].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise SystemExit(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip()

    if set(metadata) != {"name", "description"}:
        raise SystemExit("frontmatter must contain only name and description")
    if metadata["name"] != SKILL_DIR.name:
        raise SystemExit("skill name must match its directory name")
    if not metadata["description"]:
        raise SystemExit("skill description must not be empty")

    required_files = [
        SKILL_DIR / "assets" / "agent-guidelines-template.md",
        SKILL_DIR / "agents" / "openai.yaml",
    ]
    for path in required_files:
        if not path.is_file():
            raise SystemExit(f"missing required file: {path.relative_to(REPO_DIR)}")

    openai_yaml = required_files[1].read_text(encoding="utf-8")
    if "$llm-knowledge-base" not in openai_yaml:
        raise SystemExit("default_prompt must mention $llm-knowledge-base")

    print("Skill source is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
