---
name: fix-motion-performance
description: "Diagnose and fix janky animation, layout thrash, and heavy motion in a web interface. Use when scrolling stutters, transitions drop frames, or animations make a device hot or slow."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: quality
---
# Fix Motion Performance

## When to use

Use this when animation stutters, scroll feels sticky, a hero effect drains battery, or a transition looks fine on a fast laptop and rough on a mid range phone. It covers CSS transitions and keyframes, JavaScript driven animation, scroll linked effects, parallax, blur and shadow costs, and layout thrash. The goal is motion that stays smooth and still respects people who prefer less of it.

## Inputs

Find the routes and interactions that feel slow, how to run the app, target devices if known, and any performance budgets the project already uses. Note which effects are brand defining and which are decoration, because decoration goes first when budget is tight. If you cannot profile on a real device, throttle CPU and network in browser tools and say that is what you did.

## Workflow

1. Reproduce the jank. Record a performance trace while doing the exact interaction: scroll, open, drag, hover, or page load. Note long tasks, dropped frames, layout shifts, and paint cost. Do not optimise from vibes.
2. Rank causes by measured cost. Blocker: main thread blocked during interaction. Serious: repeated layout or paint on large areas every frame. Moderate: oversized images or effects on a few elements. Minor: small inefficiencies nobody can feel. Fix in that order.
3. Move animation to compositor friendly properties where possible. Prefer transform and opacity. Avoid animating width, height, top, left, margin, and other properties that force layout on every frame.
4. Hunt layout thrash in JavaScript. Reading geometry after writing styles in a loop forces synchronous layout. Batch reads, then writes. Cache measurements that do not change during the interaction.
5. Cut paint cost. Large blurs, backdrop filters, huge shadows, and full screen gradients are expensive, especially stacked. Shrink the painted area, reduce blur radius, or swap the effect for a cheaper one that looks close.
6. Fix scroll handlers. Use passive listeners, throttle work with requestAnimationFrame, and prefer intersection observers over scroll position maths for reveal effects. Never do heavy work on every scroll event.
7. Reduce the amount of motion. Shorten long transitions, remove animation from elements nobody watches, pause offscreen and background tab animation, and stop infinite loops that serve no purpose.
8. Check images and media inside animated areas. Oversized or undecoded images cause hitches. Set dimensions, decode sensibly, and avoid animating huge layers.
9. Honour prefers-reduced-motion with a calmer variant: fade instead of slide, no parallax, no auto playing movement. This is a correctness fix, not a nice extra.
10. Re-trace the same interaction and compare. Keep the trace settings identical so the comparison means something.

## Verification

Show before and after traces for the same interaction, frame rate or long task counts, and a throttled run that stands in for a slower device. Confirm the visual result still matches the intent at normal speed and in reduced motion mode. Check that no layout shift was introduced while fixing animation.

## Output

Report each cause found, its measured cost, the change made, and the measured improvement. List effects you removed or softened and why. Name anything still slow, with the next step you would take and what it would cost visually.

## Guardrails

Do not add will-change everywhere. It costs memory and can make things worse. Do not hide jank by slowing animation down without saying so. Do not remove reduced motion support to save time. Do not claim a device result you only simulated. If the design itself is too heavy for the target devices, say that plainly and offer a lighter variant.
