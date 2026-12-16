---
name: write-a-skill
description: "Authors a new agent skill with a sharp trigger description, lean instructions, and test cases that prove it fires at the right time. Use when creating a skill from scratch or turning a repeated workflow into a reusable skill."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: meta
---
# Write a Skill

## When to use

Use this when a workflow keeps coming up and should be captured once instead of re-explained every session. Also use it when a draft never triggers, triggers for everything, or reads like a textbook.

Skip one-off tasks. If it will not run a few times, a good prompt is cheaper.

## Inputs

- The workflow, ideally done at least twice, mistakes included.
- Two or three real requests that should trigger it, in user wording.
- Two or three near misses that should not trigger it.
- Any hard constraints: tools allowed, files it may touch, things it must never do.

## Workflow

1. Name the skill with a short verb phrase in kebab-case, like `fix-accessibility`. The name should say what happens, not what topic it is about.
2. Write the description first, because it does the triggering: what it does, then "Use when" plus concrete situations. "Helps with design" triggers on everything. "Extracts colours, type, and spacing from a screenshot into design tokens. Use when rebuilding a UI from a reference image" is specific enough to act on.
3. Keep the body lean: workflow, checks, guardrails. Move long reference material and examples into separate files loaded only when needed. That is progressive disclosure: detail costs context only on runs that need it.
4. Write steps an agent can actually follow. Each step should be checkable: what to read, what to decide, what to produce. Replace vague advice like "ensure quality" with the test that proves it.
5. Add scripts only for deterministic steps: parsing, validating, converting, counting. Judgement calls belong in prose. A script the agent must babysit is worse than clear instructions.
6. Include verification: how the agent confirms the work is correct before reporting back, and what to do when a check fails.
7. Write eval cases. At least three should-trigger prompts and three should-not-trigger prompts, including the awkward near misses. If you cannot think of a near miss, the trigger is probably too broad.
8. Run the evals. For each case, check whether the skill would be picked, and whether following it would produce a good result. Fix the description first when triggering is wrong. Most skill bugs are description bugs.

## Verification

- Frontmatter parses, the name matches the directory, and the description follows the what plus use when shape.
- A fresh reader can say, from the description alone, when this skill should and should not fire.
- Every eval case behaves as labelled, including the near misses.
- The main file stays short enough to load without crowding out the task. Detail lives in referenced files.
- Any bundled script runs clean on a sample input and fails loudly on bad input.
- No step depends on a tool, file, or permission the skill does not mention up front.

## Output

- A skill directory with `SKILL.md`, plus only the reference files or scripts genuinely needed.
- Eval cases kept with the skill for future edits.
- A short summary: triggers, non-triggers, and how it was tested.

## Guardrails

- Write in your own words from your own workflow. Do not copy another skill's text and swap the nouns.
- Do not stuff the description with keywords to win triggers. Overtriggering steals work from better fitting skills.
- Keep one job per skill. If the workflow has two unrelated halves, that is two skills and a route between them.
- Never hide instructions in reference files or scripts that contradict the main file. What the user reads should be what runs.
- Version the skill when behaviour changes, and note what changed. Silent drift makes evals meaningless.
