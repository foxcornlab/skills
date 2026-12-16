---
name: verify-in-browser
description: "Verify a web change in a real rendered browser across widths, states, and console and network checks. Use when a fix or feature must be proven working, not just compiling."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: quality
---
# Verify In Browser

## When to use

Use this after building or fixing anything visual or interactive, before calling it done. Code that compiles can still render broken, overflow on mobile, log errors, or fail on real data. This skill is the proof step: open the thing, use it like a person, and capture evidence. It applies to new pages, bug fixes, refactors with visual risk, and release checks.

## Inputs

You need the URL or how to run the app, the change being verified, the routes and states affected, test accounts or seed data if login is required, and target widths or devices. If you cannot run the app or reach the environment, say so early and verify what you can from source, labelled as unverified.

## Workflow

1. Start from a clean state. Load the page fresh, note the build or commit if visible, and clear stale cache or storage when the change touches either. Record the starting state so before and after mean something.
2. Capture before evidence when fixing a bug: screenshot, console errors, and the steps that reproduce it. If you cannot reproduce the original problem, stop and report that instead of declaring victory.
3. Exercise the happy path end to end with real clicks and typing, not just page loads. Submit forms, open dialogs, follow the flow to its end, and check the result persisted after a reload where it should.
4. Check the unhappy paths that the change touches: empty states, invalid input, slow or failed requests, missing permissions, and long content. Break it on purpose in the ways users will.
5. Test at multiple widths. At minimum a narrow phone width, a tablet or small laptop width, and a wide desktop width. Look for overflow, overlap, clipped text, unreachable controls, and horizontal scrolling. Resize slowly through breakpoints, not just at the three stops.
6. Watch the console the whole time. New errors and warnings count as findings. Note failed requests, slow requests, and unexpected payloads in the network panel, especially after interactions.
7. Check keyboard use on the changed flow: tab order, visible focus, Escape to dismiss, Enter to confirm. Zoom to 200 percent on one key screen.
8. Capture after evidence matching the before shots: same route, same width, same state. Screenshots should show the claim, not decorate the report.
9. Re-run any automated tests or checks the project provides for the touched area, and note results honestly, including pre-existing failures.

## Verification

Verification is the product here. Every claim in your report needs an observation behind it: a screenshot, a console state, a network result, or a step you performed and its outcome. Separate what you saw from what you inferred. If a state could not be reached, such as a payment success or an admin role you lack, list it as not verified with the reason.

## Output

Report a short verdict first: works, works with issues, or does not work. Then the evidence: routes and widths checked, steps performed, before and after screenshots, console and network findings, and test results. List defects found by severity, with exact reproduction steps. End with what remains unverified.

## Guardrails

Do not verify only at desktop width. Do not call a fix done because tests pass while the page visibly breaks. Do not use production data or real accounts unless explicitly authorised, and never submit real payments or messages as a test. Do not hide console errors because the screen looks fine. If the environment differs from production, name the difference.
