---
name: improve-ui-plan
description: "Audit an interface and turn verified findings into self-contained improvement plans another agent can execute. Use when UI work needs scoping and sequencing before anyone writes code."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: quality
---
# Improve UI Plan

## When to use

Use this when an interface feels off but nobody can say exactly what to fix, when several improvements compete for time, or when work will be handed to another person or agent to implement. The output is a set of plans, not code. Audit first, verify every finding, then write plans precise enough that the executor does not need to redo your investigation or guess your intent.

## Inputs

Gather the routes or screens in scope, how to run or view the product, who the users are and what they mainly do, brand or design system constraints, and any deadline or capacity limit. Ask what outcome matters most: conversion, clarity, speed, trust, or consistency.

## Workflow

1. Audit before planning. Walk the main flows as a user would, at phone and desktop widths. Note layout, hierarchy, spacing, type, colour, states, empty and error handling, and moments of hesitation or confusion.
2. Verify each candidate finding. Reproduce it, screenshot it, and check whether it is a bug, a design choice, or your own taste. Drop anything you cannot point to on screen. Taste alone does not become a plan item unless you label it as optional polish.
3. Group findings into themes, such as navigation clarity, form friction, visual consistency, or performance feel. Themes become plans. One plan should be one coherent change an executor can finish and verify in a sitting.
4. Rank plans by user impact against effort. Blocker: users cannot finish a core task. Serious: users stumble, misread, or distrust. Moderate: friction or inconsistency. Minor: polish. Sequence blockers first and note dependencies between plans.
5. Write each plan self-contained. Include: the problem with evidence, the exact screens and components involved, the intended outcome, concrete steps, what not to change, design tokens or patterns to reuse, edge cases and states to handle, and acceptance checks.
6. Make acceptance checks observable. Name the widths, states, and interactions to verify, and what good looks like in each. An executor should be able to prove the plan is done without asking you.
7. Flag open questions inside the plan they block, with your recommended default. Do not bury decisions in chat history the executor will never see.
8. Estimate effort honestly in ranges, and mark confidence. A plan that needs new backend work or content should say so up front.
9. Stop at plans. Do not change code unless the user explicitly asks you to implement as well. If they do, implement plan by plan in the ranked order and verify each before moving on.

## Verification

Re-read each plan as if you were the executor with no other context. Could you start immediately, know when you are done, and avoid breaking adjacent behaviour? Check every claim against your audit evidence and remove anything unverified or duplicated across plans. Confirm the set covers the audit findings or explicitly defers them with reasons.

## Output

Deliver a short audit summary first: scope, method, and the headline findings by severity. Then the ranked plans, each self-contained under its own heading. End with deferred items, open questions needing a decision, and a suggested order of execution. Keep evidence attached to the finding it supports.

## Guardrails

No code changes unless asked. No invented metrics, user complaints, or research you did not do. Do not plan a redesign when targeted fixes solve the problem. Do not write vague plans like make it modern or improve spacing without locations, values, or checks. Respect existing design system patterns unless the audit shows the pattern itself is the problem, and then say so explicitly.
