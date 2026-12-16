# Working in this repo

- Skills live in `skills/<name>/SKILL.md`. The frontmatter `name` must match
  the directory, and the description must contain a `Use when` trigger.
- After adding or renaming a skill, run `python3 scripts/build_catalog.py`,
  add eval cases to `evals/cases.json`, then run
  `python3 scripts/validate_skills.py` and the unit tests.
- Keep every skill original, under 900 words, and free of references to
  outside packs or authors. The validator enforces this.
- Do not add network calls, credential access, or third-party dependencies
  to any script.
