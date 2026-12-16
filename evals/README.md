# Evals

`cases.json` holds two prompts per skill: one that should trigger it and one
nearby prompt that should not. A skill that fires on everything is noise, and
a skill that never fires is dead weight, so both directions matter.

Run the prompts in your agent harness, record whether the right skill
activated, and treat a miss as a description problem first. The trigger
wording in the frontmatter is what the agent routes on.
