---
name: route-skills
description: "Picks the smallest useful set of skills from this pack for a task and puts them in a sensible order. Use when a request is broad, spans design, quality, security, or meta work, or when you are unsure which skill should run first."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: meta
---
# Route Skills

## When to use

Use this when a request could plausibly need several skills, or picking the wrong first skill would waste effort. "Make this page better" is the classic case: it might mean polish, accessibility, performance, or all three.

Skip it when one skill is already named or obvious. Routing a one line fix is overhead.

## Inputs

- The task as the user stated it, plus any files, screenshots, URLs, or constraints they gave.
- The pack catalog in `catalog.json`, read from disk. This skill works offline. Never fetch a remote catalog, and never guess at skills that are not listed.
- Known project context: stack, stage, deadline, prior attempts.

The catalog for this pack is fixed. Design: `extract-design-language`, `refine-design-canvas`, `document-design-system`, `polish-ui`, `component-lab`, `product-showcase`, `break-the-ui`. Quality: `fix-accessibility`, `fix-metadata`, `fix-motion-performance`, `react-performance`, `verify-in-browser`, `improve-ui-plan`, `guard-agent-run`, `audit-agent-experience`. Security: `secure-ui-review`, `secure-code-review`, `threat-model`, `audit-mcp-server`, `review-the-diff`. Meta: `write-a-skill`, `audit-agent-skill`. This router is the entry point, so it does not route to itself.

## Workflow

1. Restate the goal in one sentence, as an outcome, not a tool list. If you cannot, ask one short question first.
2. Read `catalog.json` and note each skill's trigger description. Match against the goal and the inputs you actually have. A skill that needs a running app is out if there is no app yet.
3. Shortlist, then cut hard. Keep a skill only if removing it leaves a real gap. One to three is normal. Four or more usually means split the task into phases instead of loading everything.
4. Sequence by dependency. Understand before changing, plan before building, build before polishing, verify last with `verify-in-browser`. Security review belongs before code hardens around a design, not after launch.
5. Name the handoffs. For each step, state what it produces and what the next step consumes, so the chain does not silently restart from scratch each time.
6. State what you deliberately left out and why. "Skipped `react-performance` because there is no profiling data yet" is useful. Silence about the rest of the catalog is not.
7. Present the route, then run it if already authorised. If it changes scope or cost materially, show it and wait for a yes.

## Verification

- Every named skill exists in `catalog.json` with that exact name. No invented skills, no renamed ones.
- Each kept skill earns its place against the one sentence goal.
- The order respects dependencies: nothing verifies work that has not happened, nothing polishes a layout that is about to be rebuilt.
- The left out list covers the tempting near misses, not just random omissions.
- Total context stays sane. You loaded the catalog and the chosen skills, not the whole pack.

## Output

A short route the user can approve or adjust:

- Goal, in one sentence.
- Ordered steps: skill name, why it is in, what it hands to the next step.
- Deliberately left out: skill name and the reason, for each near miss.
- Open questions, if any, kept to the ones that would change the route.

## Guardrails

- Never bulk-load every skill "just in case". That burns context and makes each instruction weaker. Load a skill when its step starts.
- Do not route to skills outside this pack, and do not invent capabilities the catalog does not claim.
- Prefer the narrow skill over the broad one. `fix-metadata` beats a general polish pass for a metadata problem.
- If two skills overlap heavily, pick one and note the other as left out.
- Routing is advice, not a contract. If step one reveals the task is something else, stop and re-route instead of pushing through a stale plan.
