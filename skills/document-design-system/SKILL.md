---
name: document-design-system
description: "Turn scattered tokens and components into a documented design system people can actually use. Use when a product has UI patterns but no shared reference for building consistently."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: design
---
# Document Design System

## When to use
Use this when a team keeps rebuilding the same button, card, and form in slightly different ways, or when a prototype is about to become a real product. The output is documentation grounded in what exists, plus clear proposals for what should change. It is not a branding exercise and it is not a component library build, though it can prepare for both.

## Inputs
Gather the codebase or design files, current tokens or CSS variables, screenshots of the main surfaces, brand assets the user owns, and any accessibility or platform requirements. Ask who will read the system: designers, frontend developers, or both. Note the framework and styling approach so examples match how the team actually ships.

## Workflow
1. Audit before writing. Inventory colors, type styles, spacing values, radii, shadows, and components as they appear in the product today. Count duplicates. Three near identical grays are a finding, not three tokens.
2. Consolidate into roles. Name tokens by purpose, such as `text-primary`, `surface-raised`, and `border-strong`, not by appearance alone. Keep a mapping from old values to new tokens so migration is mechanical.
3. Document foundations first: color roles with contrast pairings, type scale with line heights, spacing scale, layout grid, elevation, radius, icon rules, and motion timing. Each foundation gets usage rules and one do and do not example.
4. Document components one by one: purpose, anatomy, variants, states (default, hover, focus, active, disabled, loading, error), sizes, content rules, and accessibility notes. Show the component with real content lengths, not only perfect labels.
5. Add patterns for repeated jobs: forms, empty states, error handling, navigation, tables, and notifications. Patterns explain how components combine, which is where inconsistency usually hides.
6. Write a contribution and versioning note: how a new token or variant gets proposed, reviewed, and released, and how breaking changes are announced.

## Verification
Check every documented token against the audit so nothing invented is presented as existing. Mark proposals clearly as proposed. Test color pairings for contrast, confirm focus states are visible, and render component examples at narrow widths. Ask a developer to build one screen using only the docs; every question they have to ask is a documentation gap to fix.

## Output
Deliver a structured document or site section covering foundations, tokens with values and mappings, components with states, patterns, and governance. Include a cleanup list ranked by impact: duplicate tokens to merge, components to retire, and missing states to design. Keep examples copyable where code is involved.

## Guardrails
Do not document aspirations as facts. Do not rename everything for elegance if it breaks the team's existing code without a migration path. Do not include third party brand assets or icon sets without a licence check. If the audit shows the product has no consistent system yet, say so and document the smallest useful core instead of pretending maturity.
