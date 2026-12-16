# Security

Skills are instructions an agent will follow, and some packs ship scripts an
agent will run. Treat both as code.

## Reporting a problem

If a skill in this pack could make an agent leak data, run something unsafe,
or skip a check it claims to perform, open an issue with the skill name, the
exact wording or script involved, and what an agent did because of it. Do not
include real credentials, tokens, or private data in the report.

## What this pack promises

- No skill asks an agent to exfiltrate data, read credential stores, or
  contact a third-party server.
- The only scripts shipped are `scripts/validate_skills.py` and
  `scripts/build_catalog.py`. Both are standard-library Python, read local
  files, and make no network calls.
- `audit-agent-skill` exists so you can hold any pack, including this one,
  to the same standard before installing it.
- Pin a commit or release when you install into a project you care about.
  A skill that changes under you is a dependency that changes under you.
