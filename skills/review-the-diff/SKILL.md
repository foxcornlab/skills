---
name: review-the-diff
description: "Security-review only what a change actually changed: the diff, its blast radius, and what it quietly weakened. Use when reviewing a pull request, commit, or patch for security regressions."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.2.0"
  category: security
---
# Review The Diff

## When to use

Use this on a pull request, commit, or patch, when the question is not
"is this codebase secure" but "did this change make it less secure".
Whole-repo review drowns in old findings nobody will fix today. A diff
review is small, current, and actionable: every finding belongs to a
line somebody just touched, or to a protection that line quietly
removed.

## Inputs

- The diff itself, with the base and head revisions named
- What the change claims to do, in the author's own words
- The security-sensitive surfaces nearby: auth, sessions, input
  handling, queries, file paths, uploads, secrets, permissions
- Tests added or changed, and CI results for the head revision

## Workflow

1. **Read the claim, then the code.** Note what the change says it does.
   Anything in the diff that does not serve that claim gets extra
   attention: drive-by refactors of auth checks, new dependencies,
   changed defaults, widened permissions.
2. **Map the blast radius.** For each changed file, name what it can
   now reach that it could not before, and who can reach it. A helper
   that gains a network call, a route that loses a guard, a query that
   loses a tenant filter: the radius is the finding.
3. **Hunt removals, not just additions.** Deleted validation, loosened
   comparisons, broader CORS, longer token lifetimes, disabled
   verification, swallowed errors. Regressions usually arrive as
   something missing, and diffs make missing things easy to skim past.
4. **Follow the data one hop.** Trace new inputs to their sinks and new
   outputs to their audiences. Check encoding at the boundary it
   crosses, not the one the author mentioned.
5. **Check the tests prove the negative.** A fix without a test that
   fails on the old code is a claim. Ask for the failing-first test on
   every security-relevant change, and run the suite yourself.
6. **Rank and hand back.** Findings tied to exact lines, ranked by
   exploitability and reach, each with the smallest fix that closes it.
   Say plainly when the diff is clean; a review that always finds
   something teaches people to ignore it.

## Verification

- Every changed security surface was read in context, not just in diff
- Removals and default changes were checked as carefully as additions
- New dependencies were named, pinned, and justified
- Tests cover the negative case and pass on the head revision
- Findings cite lines and revisions, not vibes

## Output

A short review: verdict, blast-radius summary, findings ranked with
line references and minimal fixes, test evidence, and anything
deliberately left for a full audit instead. No whole-repo laundry list.

## Guardrails

- Review only systems and code you are authorised to review
- Do not merge, approve, or push fixes unless that is your assigned job
- A green CI badge is evidence about tests, not about security
- Never paste secrets from the diff into the review; name the location
- If the diff is too large to review honestly, say so and split it
