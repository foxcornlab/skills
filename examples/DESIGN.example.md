# Design system example

A filled-in shape for what `document-design-system` should produce. Values
here are invented for illustration.

## Character

Dense, technical, calm. Dark ground, one accent, motion you barely notice.
The product should feel like an instrument, not a brochure.

## Tokens

| Role | Value | Notes |
| --- | --- | --- |
| ground | #0b0c0e | page background, never pure black |
| panel | #14161a | cards and sidebars |
| ink | #eceef1 | primary text |
| ink-soft | #9aa1ab | secondary text, still passes contrast on panel |
| line | #23262c | hairlines and dividers |
| accent | #e8ff47 | one job: the primary action and live states |
| radius | 10px | cards; 6px for inputs and buttons |
| font-sans | Inter, system-ui | UI text |
| font-mono | ui-monospace | numbers, ids, code |

## Type scale

12 / 13 / 15 / 18 / 24 / 32. Body is 15px at 1.55 line height. Headings
tighten tracking as size grows. Numbers that update use tabular figures.

## Rules

- One accent element per view. If everything glows, nothing does.
- Spacing follows a 4px grid; section gaps are 32px or 48px, nothing between.
- Borders are hairlines. Shadows only under floating layers.
- Every interactive element has a visible focus state in the accent colour.
- Empty, loading, and error states are designed, not defaulted.

## Do not

- No gradients behind text.
- No rounded-square icon tile above every heading.
- No grey text on coloured backgrounds.
