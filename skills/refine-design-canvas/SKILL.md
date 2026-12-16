---
name: refine-design-canvas
description: "Iterate a design canvas in versioned passes with a decisions log instead of endless tweaking. Use when a screen, mockup, or prototype needs structured refinement before handoff or build."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: design
---
# Refine Design Canvas

## When to use
Use this when a design exists but is not settled: a landing hero that feels off, a dashboard that reads as cluttered, a mobile flow that works but does not convince. This skill is for deliberate iteration, not for starting from a blank page and not for final code polish. It works on Figma frames, HTML prototypes, screenshots with markup, or a live staging page.

## Inputs
Ask for the current version, the audience and primary action, known constraints such as brand tokens or engineering limits, and what feedback already exists. Capture the viewport sizes that matter. If feedback is vague, such as "make it pop," translate it into a testable problem before touching the canvas: low contrast, weak hierarchy, unclear action, or crowded spacing.

## Workflow
1. Freeze version zero. Save or screenshot the starting point exactly as received. Name it `v0` with the date. Never edit the only copy of the baseline.
2. Write a short diagnosis. Rank the top three problems by impact on the primary action. Separate layout problems from type, color, and content problems so one pass does not chase all of them.
3. Plan one pass at a time. Each version changes one theme: hierarchy, spacing, color roles, or component treatment. State the hypothesis before the change, for example "larger heading and fewer competing buttons will make the main action obvious in five seconds."
4. Produce the version, keep it beside the previous one, and compare at identical size and content. Do not quietly change copy, data, and layout in the same pass unless the log says so.
5. Keep a decisions log for every version: what changed, why, what evidence supported it, what was rejected, and what stays open. Record who decided when a stakeholder call overrides a design preference.
6. Stop when the top problems are resolved or two passes in a row produce no measurable improvement. More versions are not more progress.

## Verification
For each version, check the primary action is findable without hunting, text contrast passes at real sizes, alignment holds at mobile and desktop widths, and nothing depends on placeholder content that will not exist in production. Show versions side by side to the user with the log entry, not just the newest frame. If user testing or analytics exist, tie the decision to that evidence and say so plainly.

## Output
Deliver the version set (`v0` through the chosen final), the decisions log, a one paragraph summary of what changed and why, and a short list of open questions that need a human call. Name files so a developer or stakeholder can find the final version without guessing which export is current.

## Guardrails
Do not overwrite earlier versions. Do not present a preference as evidence. Do not keep iterating because a stakeholder has not replied; park the work with the open question written down. If a requested change harms readability, accessibility, or honesty of the content, say so in the log and propose the closest safe alternative. Keep the log factual and brief, not a diary.
