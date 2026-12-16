---
name: fix-accessibility
description: "Audit and fix accessibility defects in a web interface with evidence for each change. Use when a page, component, or flow needs keyboard, screen reader, contrast, or focus fixes."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: quality
---
# Fix Accessibility

## When to use

Use this when someone reports that a flow is hard to use with a keyboard or screen reader, when an automated scan flags issues, or before shipping a public page. It covers semantics, names and roles, focus order and visibility, contrast, target size, motion sensitivity, and form errors. It does not replace testing with disabled users. Say so plainly if that testing has not happened.

## Inputs

Ask for, or find in the project: the routes or components in scope, how to run the app locally, the target standard if one is set (WCAG 2.2 AA is a sensible default), supported browsers, and any known complaints. If you cannot run the app, work from source and label every finding as unverified in the browser.

## Workflow

1. Run the app and walk the main flow with the keyboard only. Tab through everything, use Shift+Tab backwards, activate with Enter and Space, dismiss with Escape. Write down where focus disappears, jumps, gets trapped, or lands on something invisible.
2. Check the accessibility tree or a screen reader pass on headings, landmarks, links, buttons, images, and form fields. Every interactive element needs a clear accessible name. Every input needs a real label, not placeholder text alone.
3. Run an automated checker if the project has one, or add a temporary run without committing tooling the team did not ask for. Treat results as leads, not truth. Confirm each flag by hand before fixing it.
4. Rank findings by impact. Blocker: a task cannot be completed. Serious: a task is painful or misleading. Moderate: friction with a workaround. Minor: polish. Fix blockers and serious items first, and say what you are leaving.
5. Fix at the source. Prefer native elements over recreated widgets. Use real buttons, links, lists, and headings. Add ARIA only when native semantics cannot express the pattern, and then implement the full keyboard behaviour that the pattern promises.
6. Repair focus handling for dialogs, menus, and route changes: focus moves in on open, stays contained where appropriate, returns to the trigger on close, and is always visible with a clear indicator.
7. Fix contrast in tokens where possible. Check text, icons that carry meaning, focus indicators, and states such as hover, disabled, and error. Do not rely on colour alone to show errors or required fields.
8. Make errors usable: tie messages to fields with describedby, move focus or announce a summary on submit, keep entered values, and write messages that say how to recover.
9. Respect reduced motion settings and make sure targets are large enough to tap without precision.

## Verification

Repeat the keyboard walk and confirm every step works without a mouse. Re-run the automated check and compare counts before and after. Check zoom at 200 percent and a narrow viewport for reflow and clipped content. Where possible, do one screen reader pass over the changed flow. A fix is not done because the code looks right. It is done when you have seen it work.

## Output

Report findings grouped by severity, each with location, user impact, the change made, and how you verified it. List anything left unfixed and why. Include before and after scan counts if you ran a scan.

## Guardrails

Do not add ARIA to paper over broken semantics. Do not remove focus outlines for looks. Do not claim full WCAG conformance from a partial pass. Do not change visual design beyond what the fix needs without flagging it. If a third party widget blocks a fix, name the limitation and the workaround instead of hiding it.
