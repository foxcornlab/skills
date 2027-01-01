![skills](assets/cover.webp)

# skills

`design` + `quality` + `security` skills for coding agents.

Most skill packs do one lane well. A design pack makes things pretty and
never asks whether the pretty thing leaks data. A security pack finds holes
and never asks whether anyone can use the page. This pack runs all three
lanes together, routes the smallest useful set for the task, and makes every
skill prove its work before it calls anything done.

23 skills. No scripts that phone home, no bulk-loading the whole pack into
context, no vibes without a verification step.

## Install

Any agent, one command:

```bash
npx skills add foxcornlab/skills          # install the pack
npx skills add foxcornlab/skills --list   # browse first
npx skills add foxcornlab/skills --skill polish-ui
```

With the GitHub CLI, preview first and pin the release you audited:

```bash
gh skill preview foxcornlab/skills skills/polish-ui/SKILL.md@v1.2.0
gh skill install foxcornlab/skills skills/polish-ui/SKILL.md --pin v1.2.0
```

Or install the whole pack as a plugin through the marketplace manifest
this repo ships, which plugin-aware harnesses read directly:

```bash
# Claude Code
/plugin marketplace add foxcornlab/skills
/plugin install skills@foxcornlab

# Codex
codex plugin marketplace add foxcornlab/skills
codex plugin add skills
```

Claude Code, as a plugin:

```text
/plugin marketplace add foxcornlab/skills
/plugin install skills@foxcornlab
```

Manual install, by copying `skills/` into your agent's skills directory:

| Agent | Project path | Global path |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |
| Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Kiro | `.kiro/skills/` or `.agents/skills/` | `~/.kiro/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

Pin a release or commit when you install into a project you care about. A
skill that changes under you is a dependency that changes under you.

## Skills

### Design

| Skill | What it does |
| --- | --- |
| [`break-the-ui`](skills/break-the-ui/SKILL.md) | Stress test an interface with worst case data and edge states to find layout and usability failures. |
| [`component-lab`](skills/component-lab/SKILL.md) | Prototype and compare UI component variants in isolation before committing to one. |
| [`document-design-system`](skills/document-design-system/SKILL.md) | Turn scattered tokens and components into a documented design system people can actually use. |
| [`extract-design-language`](skills/extract-design-language/SKILL.md) | Extract reusable design principles and tokens from reference screens without copying the source. |
| [`polish-ui`](skills/polish-ui/SKILL.md) | Polish an existing interface for hierarchy, spacing, typography, and interaction detail without redesigning it. |
| [`product-showcase`](skills/product-showcase/SKILL.md) | Present a product with device framing, screenshots, and short film that represent it honestly. |
| [`refine-design-canvas`](skills/refine-design-canvas/SKILL.md) | Iterate a design canvas in versioned passes with a decisions log instead of endless tweaking. |

### Quality

| Skill | What it does |
| --- | --- |
| [`fix-accessibility`](skills/fix-accessibility/SKILL.md) | Audit and fix accessibility defects in a web interface with evidence for each change. |
| [`fix-metadata`](skills/fix-metadata/SKILL.md) | Audit and repair page titles, descriptions, social cards, canonicals, and structured data. |
| [`fix-motion-performance`](skills/fix-motion-performance/SKILL.md) | Diagnose and fix janky animation, layout thrash, and heavy motion in a web interface. |
| [`improve-ui-plan`](skills/improve-ui-plan/SKILL.md) | Audit an interface and turn verified findings into self-contained improvement plans another agent can execute. |
| [`react-performance`](skills/react-performance/SKILL.md) | Profile and fix slow rendering, oversized bundles, and wasteful data fetching in a React app. |
| [`verify-in-browser`](skills/verify-in-browser/SKILL.md) | Verify a web change in a real rendered browser across widths, states, and console and network checks. |
| [`guard-agent-run`](skills/guard-agent-run/SKILL.md) | Preflight a long, expensive, or autonomous agent run: scope, budget, permissions, and stop conditions before it starts. |
| [`audit-agent-experience`](skills/audit-agent-experience/SKILL.md) | Audit how a website reads to AI agents: crawl access, machine-readable content, and discovery files. |

### Security

| Skill | What it does |
| --- | --- |
| [`audit-mcp-server`](skills/audit-mcp-server/SKILL.md) | Audit an MCP server, its tools, and any skills it delivers before connecting it to an agent. |
| [`review-the-diff`](skills/review-the-diff/SKILL.md) | Security-review only what a change actually changed: the diff, its blast radius, and what it quietly weakened. |
| [`secure-code-review`](skills/secure-code-review/SKILL.md) | Review source code for security defects with severity ranking and minimal, safe proof. |
| [`secure-ui-review`](skills/secure-ui-review/SKILL.md) | Review a user interface for security weaknesses that show up in the browser, forms, and client side behaviour. |
| [`threat-model`](skills/threat-model/SKILL.md) | Build a practical threat model for a feature or system: assets, boundaries, attackers, abuse cases, and mitigations. |

### Meta

| Skill | What it does |
| --- | --- |
| [`audit-agent-skill`](skills/audit-agent-skill/SKILL.md) | Reviews a third-party agent skill for prompt injection, hidden instructions, risky scripts, and credential access before it is installed. |
| [`route-skills`](skills/route-skills/SKILL.md) | Picks the smallest useful set of skills from this pack for a task and puts them in a sensible order. |
| [`write-a-skill`](skills/write-a-skill/SKILL.md) | Authors a new agent skill with a sharp trigger description, lean instructions, and test cases that prove it fires at the right time. |

## How they work together

Skills are meant to chain. Three chains that cover most real work:

**Build a landing page with a reference in mind**

`route-skills` picks the set, then `extract-design-language` captures the
reference as tokens and rules, `refine-design-canvas` iterates until it
holds together, `polish-ui` and `fix-accessibility` clean the result,
`verify-in-browser` proves it at real widths, and `product-showcase` frames
it for launch.

**Audit a dashboard you inherited**

`improve-ui-plan` finds verified problems and writes plans another agent
can execute. `break-the-ui` attacks it with worst-case data.
`secure-ui-review` checks what the interface leaks. `document-design-system`
writes down the system that actually exists, so the next agent stops
guessing.

**Ship a feature without shipping a hole**

`threat-model` before building, `secure-code-review` before merging,
`react-performance` and `fix-motion-performance` when it feels slow, and
`verify-in-browser` as the last gate. If a third-party skill enters the
project at any point, `audit-agent-skill` reads it before it runs, and
`audit-mcp-server` does the same for any MCP server or server-delivered
skill. Before anything runs long, expensive, or unattended,
`guard-agent-run` sets the budget, scope, and stop conditions.

## What makes this pack different

- **Routing, not bulk.** `route-skills` selects the smallest useful set from
  a local `catalog.json`, sequences it, and names what it deliberately left
  out. Works offline.
- **Verification gates.** Every skill ends in a check the agent can run or
  observe: rendered widths, keyboard paths, contrast numbers, console
  errors, before and after evidence. "Looks good" is not a gate.
- **Security is a lane, not an afterthought.** UI review, code review,
  threat modelling, MCP server audits, and an audit skill for
  third-party skills themselves,
  because a skill pack is code your agent will follow.
- **Evals and a validator.** Every skill ships should-trigger and
  should-not-trigger cases in `evals/cases.json`. A standard-library
  validator checks frontmatter, triggers, sections, word bounds, catalog
  sync, and eval coverage in CI.
- **Small on purpose.** Each skill is one job, under 900 words. Long skills
  get skimmed, and skimmed skills get ignored.

## Validate it yourself

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

Both run offline with the Python standard library only. The validator also
fails if any skill references an outside pack or author. This pack is
original writing, end to end.

## Layout

```text
skills/<name>/SKILL.md   one folder per skill
catalog.json             machine-readable index for routers and tooling
evals/cases.json         trigger and non-trigger cases per skill
examples/                filled-in DESIGN.md and threat model shapes
scripts/                 validator and catalog builder, stdlib only
tests/                   validator tests
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: one skill, one job,
original writing, a verification step, and eval cases, or it does not merge.

## Security

See [SECURITY.md](SECURITY.md). Short version: no skill here asks an agent
to exfiltrate data, read credentials, or contact a third-party server, and
the only shipped scripts read local files offline.

## Provenance

A ranking is not provenance. Install counts and leaderboard places can
be manufactured, and delisting a bad skill does not remove copies
already on disk. Treat every skill, including this pack, like a
dependency: pin the source and revision you reviewed, record an
integrity hash and the review date, and re-audit on update. The
`audit-agent-skill` skill walks through exactly that, and this repo's
validator rejects bundled dependency code inside skill folders, because
a skill should be instructions you can read, not code you cannot.

## License

[MIT](LICENSE)

Built by `Vineeth Kumar` (`foxcornlab`) · Foxcorn Lab
