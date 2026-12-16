#!/usr/bin/env python3
"""Regenerate catalog.json from skills/*/SKILL.md frontmatter."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_skills import ROOT, parse_frontmatter  # noqa: E402


def build(root: Path = ROOT) -> dict:
    skills = []
    for path in sorted((root / "skills").glob("*/SKILL.md")):
        fm = parse_frontmatter(path.read_text(encoding="utf-8"))
        skills.append(
            {
                "name": fm["name"],
                "description": fm["description"],
                "category": fm.get("category", ""),
                "version": fm.get("version", ""),
                "path": f"skills/{fm['name']}/SKILL.md",
            }
        )
    skills.sort(key=lambda s: (s["category"], s["name"]))
    return {
        "name": "foxcorn-skills",
        "version": "1.0.0",
        "author": "Vineeth Kumar (foxcornlab)",
        "license": "MIT",
        "count": len(skills),
        "skills": skills,
    }


def main() -> int:
    catalog = build()
    out = ROOT / "catalog.json"
    out.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {out} with {catalog['count']} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
