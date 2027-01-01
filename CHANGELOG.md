# Changelog

## 1.2.0 - 2027-01-02

Weekly market update. Two new skills, 23 total:

- `review-the-diff` (security): security-review only what a change
  changed, its blast radius, and what it quietly weakened.
- `audit-agent-experience` (quality): audit how a website reads to AI
  agents, from crawl gates to machine-readable discovery files.

Also: provenance hardening after a wave of manufactured skill rankings.
`audit-agent-skill` now checks bundle shape and ignores rankings, the
validator rejects bundled dependency code in skill folders, the README
gains a provenance section and plugin marketplace install commands, and
eval cases grow to 46.

## 1.1.0 - 2026-12-29

Weekly market update. Two new skills, 21 total:

- `audit-mcp-server` (security): audit an MCP server, its tools, and any
  skills it delivers before connecting it, with pinned versions, scope
  reduction, and a tested approval path.
- `guard-agent-run` (quality): preflight long, expensive, or unattended
  agent runs with a written scope fence, budget ceiling, stop
  conditions, and checkpoints.

Also: pinned `gh skill install` instructions, Kiro and Antigravity
install paths, router catalog updated, eval cases for the new skills
(42 total), and the validator now rejects non-standard frontmatter
fields so every harness parses the same file the same way.

## 1.0.0 - 2026-12-16

First release. 19 skills across four lanes:

- Design: extract-design-language, refine-design-canvas,
  document-design-system, polish-ui, component-lab, product-showcase,
  break-the-ui
- Quality: fix-accessibility, fix-metadata, fix-motion-performance,
  react-performance, verify-in-browser, improve-ui-plan
- Security: secure-ui-review, secure-code-review, threat-model
- Meta: route-skills, write-a-skill, audit-agent-skill

Plus a machine-readable `catalog.json`, a standard-library validator with
tests, eval cases for every skill, and install paths for Claude Code,
Codex, Cursor, OpenCode, and Copilot.
