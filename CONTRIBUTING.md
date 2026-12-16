# Contributing

Thanks for looking. This pack stays useful by staying small and verifiable.

## Adding or changing a skill

1. One skill, one job. If it needs the word "and" twice, split it.
2. Copy the shape of an existing `skills/<name>/SKILL.md`: frontmatter with a
   `Use when` trigger, then When to use, Inputs, Workflow, Verification,
   Output, Guardrails.
3. Keep it between 300 and 900 words. Long skills get skimmed, skimmed skills
   get ignored.
4. Every workflow ends in a check the agent can actually run or observe.
   "Make it good" is not a verification step.
5. Add eval cases in `evals/cases.json`: at least one prompt that should
   trigger the skill and one nearby prompt that should not.
6. Regenerate the catalog and validate before opening a pull request:

```bash
python3 scripts/build_catalog.py
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

## Rules that do not bend

- Original writing only. Do not paste text from another skill pack, blog, or
  documentation page. Ideas are fair game, sentences are not.
- No skill may instruct an agent to send data to a third party, read
  credentials, or run unreviewed remote code.
- Security skills stay review and detection focused. Proof concepts stay
  minimal, and testing stays inside systems the user is authorised to test.
- Scripts must be standard-library only unless the dependency is the point
  of the skill, and they must work offline.
