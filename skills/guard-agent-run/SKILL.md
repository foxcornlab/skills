---
name: guard-agent-run
description: "Preflight a long, expensive, or autonomous agent run: scope, budget, permissions, and stop conditions before it starts. Use when a run will spend real money, touch production, or work unattended."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.1.0"
  category: quality
---
# Guard Agent Run

## When to use

Use this before handing an agent a job that can spend, delete, publish,
or run for hours without a human watching. Most runaway runs are not
model failures, they are missing fences: no budget, no scope boundary,
no stop condition, and nobody able to say afterwards what actually
happened. Five minutes of preflight beats an expensive surprise.

## Inputs

- The task in one sentence, and what done looks like
- Time, token, and money budget, with the unit you will actually check
- Files, repos, services, and accounts the run may touch
- Actions that need human approval, and actions that are simply banned
- How progress will be logged, and who reads the log

## Workflow

1. **Write the fence.** Allowed paths, allowed services, allowed
   actions. Everything outside the fence needs approval or does not
   happen. Name the banned list explicitly: production writes, sends
   to other people, purchases, deletions, credential changes.
2. **Price the run before it runs.** Estimate cost in the unit that
   will be billed: tokens, minutes, API calls, GPU hours, seats. Set a
   hard ceiling and a warning line below it. If nobody can estimate it,
   shrink the first run until somebody can.
3. **Set stop conditions.** Budget hit, time hit, same error three
   times, scope creep, missing credentials, or a result that cannot be
   verified. A run that knows when to stop is a tool; one that does not
   is a liability with a progress bar.
4. **Checkpoint the work.** Long runs save state as they go, in a place
   that survives a crash, with enough detail to resume without redoing
   finished steps or repeating an action that already took effect.
5. **Prove the brakes work.** Before the real run, confirm the budget
   check, approval prompt, and kill switch actually fire. An untested
   guardrail is a hope, not a guardrail.
6. **Close the loop.** When the run ends, compare actual spend, time,
   and changes against the fence. Report overruns plainly, including
   the ones that turned out fine.

## Verification

- Budget, scope, banned actions, and stop conditions are written down
- Cost estimate names its unit and its ceiling before the run starts
- Approval and kill paths were tested, not assumed
- Checkpoints exist and a resume would not repeat completed actions
- Final report compares planned versus actual spend and changes

## Output

A preflight note the run itself can read: task, fence, budget and
ceiling, approval list, stop conditions, checkpoint location, and the
closing comparison once it finishes. Short enough to reread mid-run.

## Guardrails

- No unattended run touches production, money, or other people without
  an explicit approval step a human actually sees
- Never widen scope mid-run to finish faster; stop and re-approve
- A cheaper model or bigger budget is a decision, not a default
- Silence from the run is not success; check the log, not the vibe
- If the brakes cannot be tested, the run does not start
