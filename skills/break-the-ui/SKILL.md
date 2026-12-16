---
name: break-the-ui
description: "Stress test an interface with worst case data and edge states to find layout and usability failures. Use when a screen was only designed with perfect sample data, before launch or after a redesign."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: design
---
# Break the UI

## When to use
Use this when a screen looks finished but has only ever held tidy demo content. Real products meet long names, empty accounts, huge numbers, broken images, slow networks, and users who paste a paragraph into a one line field. This skill hunts those failures on purpose, while they are still cheap to fix.

## Inputs
Get the screen or build, the data model behind it, supported viewports and languages, and any known limits such as maximum list size or file upload rules. Ask which states the team has never seen in production. Those unseen states are the test plan.

## Workflow
1. Attack the content. Try the longest plausible names, titles, and labels, single character values, empty strings, emoji and accented characters, right to left text if supported, and numbers at zero, negative, and very large values with currency and decimals.
2. Attack the volume. Render zero items, one item, and far more items than the design assumed. Check pagination, scrolling, sticky headers, and whether actions stay reachable in a list of hundreds.
3. Attack the states. Force loading, slow loading, partial failure, full error, offline, permission denied, expired session, and success with nothing to show. Every state needs a designed answer, not a spinner forever or a blank area.
4. Attack the layout. Test the narrowest and widest supported viewports, 200 percent zoom, large system font settings, missing or broken images, and content that arrives late and shifts the page.
5. Attack the interaction. Double submit forms, tap during loading, use only a keyboard, navigate with a screen reader where feasible, and interrupt flows halfway to see whether work is lost without warning.
6. Log every failure with a screenshot, the exact data or steps that caused it, severity, and a suggested fix. Rank by user harm, not by how ugly the screenshot is.

## Verification
Reproduce each finding once more before reporting it, so the list contains no ghosts. Confirm severity against real usage: a layout break with a 200 character surname matters if such names exist in the user base. After fixes, rerun the same worst case data set and attach the passing evidence. Keep the data set as a reusable fixture.

## Output
Deliver a findings list ranked by severity, evidence screenshots, the worst case data set used, and recommended fixes with owners where known. Separate release blockers from polish items clearly so the team can decide what ships.

## Guardrails
Test only systems and data you are authorized to test, with fictional data, never real customer records. Do not submit destructive actions in production to prove a point; use staging or a safe account. Do not report a theoretical edge case as a confirmed bug without reproduction. If a failure exposes private data or a security issue, stop, preserve minimal evidence, and escalate through the proper channel instead of exploring further.
