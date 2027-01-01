#!/usr/bin/env python3
"""Validate every skill in this pack. Standard library only, no network.

Checks frontmatter shape, name/directory match, trigger wording, required
sections, word-count bounds, duplicate names, catalog sync, eval coverage,
and that no skill references an outside site or pack.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
REQUIRED_SECTIONS = [
    "## When to use",
    "## Inputs",
    "## Workflow",
    "## Verification",
    "## Output",
    "## Guardrails",
]
CATEGORIES = {"design", "quality", "security", "meta"}
# This pack is clean-room and self-contained: skills must not point at
# outside packs, authors, or sites. Only this repo may be referenced.
ALLOWED_HOSTS = {"github.com/foxcornlab"}
URL_RE = re.compile(r"https?://([^\s/)\]]+)(/[^\s)\]]*)?")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing opening frontmatter fence")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing frontmatter fence")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if line.startswith("  ") or not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"bad frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"').strip("'")
    # nested metadata values we care about
    for key in ("author", "version", "category"):
        m = re.search(rf"^  {key}:\s*(.+)$", text[4:end], re.M)
        if m:
            fields[key] = m.group(1).strip().strip('"').strip("'")
    return fields


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    skills_dir = root / "skills"
    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        return ["no skills found"]

    names: dict[str, Path] = {}
    catalog_entries = []
    for path in skill_files:
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        try:
            fm = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"{rel}: {exc}")
            continue

        name = fm.get("name", "")
        if name != path.parent.name:
            errors.append(f"{rel}: name {name!r} != directory {path.parent.name!r}")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{rel}: name must be lowercase-hyphen, <=64 chars")
        if name in names:
            errors.append(f"{rel}: duplicate skill name {name!r}")
        names[name] = path

        # Only the six standard frontmatter fields, so every harness parses
        # the same file the same way.
        allowed = {"name", "description", "license", "compatibility",
                   "metadata", "allowed-tools",
                   "author", "version", "category"}
        extra = set(fm) - allowed
        if extra:
            errors.append(f"{rel}: non-standard frontmatter fields {sorted(extra)}")

        # A skill folder is instructions, not a shipped dependency tree.
        for bundled in ("node_modules", "package.json", "package-lock.json",
                        "yarn.lock", "pnpm-lock.yaml"):
            if (path.parent / bundled).exists():
                errors.append(f"{rel}: bundled {bundled} ships unreviewed code")

        desc = fm.get("description", "")
        if not (60 <= len(desc) <= 320):
            errors.append(f"{rel}: description length {len(desc)} outside 60-320")
        if "Use when" not in desc:
            errors.append(f"{rel}: description must contain a 'Use when' trigger")
        if fm.get("license") != "MIT":
            errors.append(f"{rel}: license must be MIT")
        if fm.get("category") not in CATEGORIES:
            errors.append(f"{rel}: category must be one of {sorted(CATEGORIES)}")
        if not fm.get("version"):
            errors.append(f"{rel}: metadata.version missing")
        if "foxcornlab" not in fm.get("author", ""):
            errors.append(f"{rel}: metadata.author must credit foxcornlab")

        for section in REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{rel}: missing section {section!r}")

        words = len(text.split())
        if not (300 <= words <= 900):
            errors.append(f"{rel}: {words} words, outside 300-900")

        for host, path_part in URL_RE.findall(text):
            ref = host + (path_part or "")
            if not any(ref.startswith(allowed) for allowed in ALLOWED_HOSTS):
                errors.append(f"{rel}: external reference {ref!r} not allowed")
        if "\u2014" in text:
            errors.append(f"{rel}: contains an em-dash")

        catalog_entries.append(
            {"name": name, "description": desc, "category": fm.get("category", "")}
        )

    # catalog.json must match the skills on disk
    catalog_path = root / "catalog.json"
    if not catalog_path.exists():
        errors.append("catalog.json missing, run scripts/build_catalog.py")
    else:
        try:
            catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            on_disk = sorted(e["name"] for e in catalog_entries)
            in_catalog = sorted(s["name"] for s in catalog.get("skills", []))
            if on_disk != in_catalog:
                errors.append(
                    f"catalog.json out of sync: disk={on_disk} catalog={in_catalog}"
                )
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            errors.append(f"catalog.json unreadable: {exc}")

    # every skill needs eval cases, both trigger and non-trigger
    evals_path = root / "evals" / "cases.json"
    if not evals_path.exists():
        errors.append("evals/cases.json missing")
    else:
        try:
            cases = json.loads(evals_path.read_text(encoding="utf-8"))["cases"]
            for name in names:
                mine = [c for c in cases if c.get("skill") == name]
                kinds = {c.get("kind") for c in mine}
                if not {"should-trigger", "should-not-trigger"} <= kinds:
                    errors.append(f"evals: {name} needs trigger and non-trigger cases")
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            errors.append(f"evals/cases.json unreadable: {exc}")

    return errors


def main() -> int:
    errors = validate()
    count = len(list(SKILLS_DIR.glob("*/SKILL.md")))
    if errors:
        print(f"FAIL: {len(errors)} problem(s) across {count} skills")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"OK: {count} skills valid, catalog and evals in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
