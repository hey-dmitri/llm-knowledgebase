#!/usr/bin/env python3
"""Build a deterministic .skill ZIP archive from a skill directory."""

from __future__ import annotations

import stat
import sys
import zipfile
from pathlib import Path


FIXED_TIMESTAMP = (1980, 1, 1, 0, 0, 0)


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: package_skill.py SKILL_DIR OUTPUT", file=sys.stderr)
        return 2

    skill_dir = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve()

    if not (skill_dir / "SKILL.md").is_file():
        print(f"missing {skill_dir / 'SKILL.md'}", file=sys.stderr)
        return 1

    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(p for p in skill_dir.rglob("*") if p.is_file()):
            relative = path.relative_to(skill_dir.parent).as_posix()
            info = zipfile.ZipInfo(relative, FIXED_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(info, path.read_bytes())

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
