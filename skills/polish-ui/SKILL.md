---
name: polish-ui
description: "Polish an existing interface for hierarchy, spacing, typography, and interaction detail without redesigning it. Use when a screen works but feels rough, uneven, or unfinished."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: design
---
# Polish UI

## When to use
Use this in the last mile: the feature works, the layout is agreed, but the screen still feels amateur. Typical signs are uneven spacing, competing font weights, misaligned icons, harsh shadows, cramped tap targets, and states nobody designed. Polish is not a redesign. If the structure itself is wrong, say so and hand the work back to a refinement pass instead of decorating a broken layout.

## Inputs
Get the live screen or build, the design tokens in use, target viewports, and any brand rules. Ask what the user notices first and what must not change. Capture before screenshots at mobile and desktop sizes so improvements can be shown, not just claimed.

## Workflow
1. Fix hierarchy first. One primary action per view, headings that outrank body text clearly, and secondary actions that look secondary. Remove or demote anything competing with the main job.
2. Normalize spacing. Snap gaps and padding to the spacing scale, align edges to a shared grid, and give related items tighter spacing than unrelated ones. Most roughness is spacing drift.
3. Tune typography. Limit weights, set line height for readability, cap line length for body copy, and use tabular numbers where figures align in columns. Check truncation and wrapping with long real words.
4. Calm the surface treatment. Use borders or shadows with intent, not both everywhere. Check corner radii are consistent within a component family and nested radii look deliberate.
5. Design the missing states: hover, focus visible, active, disabled, loading, empty, and error. A polished screen never shows a raw browser default by accident.
6. Add motion only where it explains change: a panel opening, an item being added, feedback after a tap. Keep durations short, respect reduced motion settings, and never animate layout in a way that shifts content under the reader.

## Verification
Compare before and after at the same viewport and content. Tab through the screen with a keyboard and confirm focus is always visible. Check contrast for text and essential icons, tap target sizes on touch layouts, and rendering at 200 percent zoom. Test with long names, missing images, and slow loading so polish survives real data.

## Output
Deliver the polished screen or a precise change list with values, before and after screenshots, and a note of anything deliberately left alone. Group changes by hierarchy, spacing, type, surface, states, and motion so a developer can apply them in order.

## Guardrails
Do not change product behavior, copy meaning, or information architecture under the cover of polish. Do not introduce new colors, fonts, or components without flagging them as additions. Do not chase pixel perfection on one viewport while breaking another. If a polish request would hide an error state or weaken an accessibility affordance, refuse that part and explain why.
